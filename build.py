"""Build the static site in dist/ from the topic READMEs.

Python 3.10+, standard library only. The pages use no JavaScript: the toggles are CSS radio buttons and the
charts are inline SVG drawn here from the leaderboard tables.
"""
import csv
import html
import io
import json
import math
import random
import re
import shutil
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SITE = ROOT / 'site'
LINK = r'\[([^]]+)\]\(([^)]+)\)'
REPO = 'https://github.com/Robertboy18/ai-math-foundations'
STATUSES = ['Recent', 'Quiet', 'Archived', 'Hub', 'Untracked']
WEIGHTS = ['Open', 'Closed']
BOARD_COLUMNS = ['System', 'Weights', 'Score (%)', 'Solved', 'pass@k', 'Max tokens per attempt', 'Method',
                 'Checked', 'Source']
RESOURCE_HEADER = 'Resource'
# Topics shown on the Tools page, in this order. Libraries get their own page, teams go to Community.
TOOL_TOPICS = ['lean', 'agents', 'solvers', 'autoformalization', 'informalization', 'verification', 'evaluation',
               'models', 'datasets', 'itp']


# ----------------------------------------------------------------------------------------------- checks and parsing

def check(ok, message):
    if not ok:
        raise ValueError(message)


def external(url):
    parsed = urlsplit(url)
    check(parsed.scheme == 'https' and parsed.hostname and not re.search(r'[\s"<>\\]', url), url)
    return url


def link(cell):
    m = re.fullmatch(LINK, cell)
    check(m, cell)
    return m[1], external(m[2])


def day(raw):
    d = date.fromisoformat(raw)
    check(d <= date.today() and raw == d.isoformat(), raw)
    return raw


def table_rows(lines, width, header):
    """Yield (heading, cells) for each table row; heading is the latest '## ' heading above it."""
    heading = ''
    for line in lines:
        if line.startswith('## '):
            heading = line[3:].strip()
        if line.startswith('|'):
            check(line.endswith('|'), line)
            cells = [x.strip() for x in line.strip('|').split('|')]
            check(len(cells) == width and all(cells), line)
            if cells[0] not in (header, '---'):
                yield heading, cells


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


def tokens(raw):
    """'2M' -> 2000000, '50k' -> 50000, '32768' -> 32768, '—' -> None."""
    if raw == '—':
        return None
    m = re.fullmatch(r'(\d+(?:\.\d+)?)([kM]?)', raw)
    check(m, 'Bad token budget ' + raw)
    return int(float(m[1]) * {'': 1, 'k': 10**3, 'M': 10**6}[m[2]])


def resources_of(slug_, text):
    checked = day(re.search(r'Activity checked ([\d-]+)', text)[1])
    seen, out = set(), []
    for section, (resource, team, pro, con, commit, status) in table_rows(text.splitlines(), 6, RESOURCE_HEADER):
        name, url = link(resource)
        check(url not in seen and status in STATUSES, resource)
        seen.add(url)
        d, ref = ('', '') if commit == '—' else link(commit)
        if status == 'Hub':
            check(day(d) <= checked and url.startswith('https://huggingface.co/') and ref == url + '/commits/main', name)
        elif d:
            check(day(d) <= checked and re.fullmatch(r'https://github.com/[\w.-]+/[\w.-]+/commit/[0-9a-f]{40}', ref), ref)
            if status != 'Archived':
                recent = (date.fromisoformat(checked) - date.fromisoformat(d)).days <= 90
                check(status == ('Recent' if recent else 'Quiet'), name)
        check(bool(d) == (status != 'Untracked'), name)
        out.append(dict(name=name, url=url, team=team, pro=pro, con=con, date=d, ref=ref, status=status, topic=slug_,
                        section=section))
    check(out, slug_)
    return checked, out


def boards_of(text):
    """Parse leaderboard/README.md: '## Group', then '### Board' with a description paragraph and one table."""
    groups, boards, group, board = [], [], None, None
    for block in re.split(r'\n(?=#{2,3} )', text):
        head, _, body = block.partition('\n')
        if head.startswith('## '):
            group = dict(name=head[3:].strip(), id=slug(head[3:]), intro=body.strip().split('\n\n')[0].strip())
            groups.append(group)
            continue
        if not head.startswith('### '):
            continue
        check(group, 'Board before any group: ' + head)
        name = head[4:].strip()
        desc = body.strip().split('\n\n')[0].strip()
        check(desc and not desc.startswith('|'), 'Board needs a description: ' + name)
        board = dict(name=name, id=slug(name), group=group['id'], desc=desc, results=[])
        check(not any(b['id'] == board['id'] for b in boards), 'Duplicate board ' + name)
        for _, cells in table_rows(body.splitlines(), len(BOARD_COLUMNS), 'System'):
            system, weights, score, solved, k, tok, method, checked, source = cells
            check(weights in WEIGHTS + ['—'], system + ': weights ' + weights)
            s = float(score)
            check(0 <= s <= 100, system)
            sv = None
            if solved != '—':
                m = re.fullmatch(r'(\d+)/(\d+)', solved)
                check(m and int(m[1]) <= int(m[2]), system + ': solved ' + solved)
                sv = (int(m[1]), int(m[2]))
                check(abs(100 * sv[0] / sv[1] - s) < 0.6, system + ': score does not match solved count')
            kv = None if k == '—' else int(k)
            check(kv is None or kv >= 1, system)
            r = dict(system=system, weights=weights, score=s, score_text=score, solved=sv, k=kv, tokens=tokens(tok),
                     tokens_text=tok, method=method, checked=day(checked), source=link(source))
            key = (system, kv, r['tokens'], method)
            check(not any((x['system'], x['k'], x['tokens'], x['method']) == key for x in board['results']),
                  'Duplicate row ' + repr(key) + ' in ' + name)
            board['results'].append(r)
        check(board['results'], 'Empty board ' + name)
        boards.append(board)
    check(groups and boards, 'No leaderboard')
    return groups, boards


def load():
    data = dict(resources=[], topics={}, dates={}, groups=[], boards=[], intro={})
    readme = (ROOT / 'README.md').read_text()
    for title, s in re.findall(r'\| \[([^]]+)\]\(([\w-]+)/README.md\)', readme):
        text = (ROOT / s / 'README.md').read_text()
        paras = [p for p in text.split('\n\n')[1:] if p.strip() and not p.startswith(('|', '#', '['))]
        data['intro'][s] = paras[0].strip() if paras else ''
        if s == 'leaderboard':
            data['groups'], data['boards'] = boards_of(text)
            continue
        data['topics'][s] = title
        data['dates'][s], rows = resources_of(s, text)
        data['resources'] += rows
    for path in ROOT.glob('**/README.md'):
        if 'dist' in path.parts:
            continue
        for _, url in re.findall(LINK, path.read_text()):
            if url.startswith('https://'):
                external(url)
            else:
                target = (path.parent / url.split('#')[0])
                check(target.is_file() and target.resolve().is_relative_to(ROOT), url)
    check(all(data[k] for k in ('resources', 'boards')), 'Missing tables')
    for t in TOOL_TOPICS + ['libraries', 'teams', 'foundations', 'organizations']:
        if t not in data['topics']:
            print('note: topic %s has no table yet' % t)
    return data


# ------------------------------------------------------------------------------------------------------ HTML helpers

esc = html.escape


def md(text):
    """Inline markdown used in the READMEs: links, `code`, **bold**, *italics*."""
    out, pos = [], 0
    for m in re.finditer(LINK + r'|`([^`]+)`|\*\*([^*]+)\*\*', text):
        out.append(esc(text[pos:m.start()]))
        if m[1]:
            url = m[2]
            if not url.startswith('https://'):
                url = REPO + '/blob/main/' + url.replace('../', '')
            out.append('<a href="%s">%s</a>' % (esc(url), esc(m[1])))
        elif m[3]:
            out.append('<code>%s</code>' % esc(m[3]))
        else:
            out.append('<b>%s</b>' % esc(m[4]))
        pos = m.end()
    out.append(esc(text[pos:]))
    return ''.join(out)


def a(url, text, cls=''):
    return '<a%s href="%s">%s</a>' % (' class="%s"' % cls if cls else '', esc(url), esc(text))


def plural(n, word):
    if n == 1:
        return '1 ' + word
    return '%d %s' % (n, word[:-1] + 'ies' if word.endswith('y') and word[-2] not in 'aeiou' else word + 's')


NAV = [('index.html', 'Overview'), ('leaderboard.html', 'Leaderboard'), ('domains.html', 'Libraries'),
       ('tools.html', 'Tools'), ('foundations.html', 'Foundations'), ('community.html', 'Teams')]


def logo():
    rings = ''.join('<ellipse cx="22" cy="22" rx="19" ry="7.5" transform="rotate(%d 22 22)"/>' % (j * 30)
                    for j in range(6))
    return ('<svg class="logo" viewBox="0 0 44 44" fill="none" stroke="#285ac4" stroke-width="1.5" '
            'aria-hidden="true">%s</svg>' % rings)


def page(name, title, body, lead=''):
    nav = ''.join('<a href="%s"%s>%s</a>' % (href, ' class="on" aria-current="page"' if href == name else '', esc(t))
                  for href, t in NAV)
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · AI Math Foundations</title>
<meta name="description" content="Lean tools, libraries, models and reported results for the DARPA SIQ and expMath teams.">
<link rel="stylesheet" href="style.css"></head>
<body><header class="top"><div class="wrap bar"><a class="brand" href="index.html">{logo()}<span>AI Math Foundations</span></a>
<nav aria-label="Sections">{nav}<a href="{REPO}">GitHub</a></nav></div></header>
{lead}<main class="wrap">{body}</main>

</body></html>
'''


# ------------------------------------------------------------------------------------------------------------ charts

FONT = "'Site Plex', system-ui, -apple-system, Segoe UI, sans-serif"
INK, MUTED, GRID, AXIS, SURFACE = '#202124', '#666970', '#eceef1', '#a3a8b0', '#ffffff'
PALETTE = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647']
OTHER = '#8d97a5'
SHAPES = ['circle', 'square', 'triangle', 'diamond']
FAMILY_RULES = [
    ('Goedel', r'^Goedel'), ('DeepSeek', r'^DeepSeek'), ('Kimina', r'^Kimina'), ('ByteDance Seed', r'^(Seed|BFS)'),
    ('Mistral', r'^(Leanstral|Mistral|Magistral)'), ('Pythagoras', r'^Pythagoras'), ('Claude', r'^Claude'),
    ('OpenAI', r'^(GPT|o[1-9]|OpenAI|Codex)'), ('Gemini', r'^Gemini'), ('Qwen', r'^(Qwen|QwQ)'),
    ('Kimi', r'^Kimi'), ('InternLM', r'^Intern'), ('Hilbert', r'^Hilbert'), ('Aristotle', r'^Aristotle'),
    ('OProver', r'^OProver'), ('StepFun', r'^Step'), ('Leanabell', r'^Leanabell'), ('Grok', r'^Grok'),
]


def family(system):
    for name, rule in FAMILY_RULES:
        if re.match(rule, system):
            return name
    return system.split()[0].split('-')[0]


def family_colors(boards):
    count = {}
    for b in boards:
        for r in b['results']:
            f = family(r['system'])
            count[f] = count.get(f, 0) + 1
    ranked = sorted(count, key=lambda f: (-count[f], f))
    return {f: PALETTE[i] if i < len(PALETTE) else OTHER for i, f in enumerate(ranked)}


def marker(shape, x, y, color, r=4.2):
    ring = 'stroke="%s" stroke-width="1.6"' % SURFACE
    if shape == 'circle':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" %s/>' % (x, y, r, color, ring)
    if shape == 'square':
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="1" fill="%s" %s/>' % (
            x - r, y - r, 2 * r, 2 * r, color, ring)
    if shape == 'triangle':
        q = r * 1.25
        return '<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fZ" fill="%s" %s/>' % (
            x, y - q, x + q, y + q * .8, x - q, y + q * .8, color, ring)
    q = r * 1.3
    return '<path d="M%.1f %.1fL%.1f %.1fL%.1f %.1fL%.1f %.1fZ" fill="%s" %s/>' % (
        x, y - q, x + q, y, x, y + q, x - q, y, color, ring)


def human(n):
    if n >= 10**9:
        v, u = n / 10**9, 'B'
    elif n >= 10**6:
        v, u = n / 10**6, 'M'
    elif n >= 10**3:
        v, u = n / 10**3, 'k'
    else:
        return str(int(n))
    return ('%.1f' % v).rstrip('0').rstrip('.') + u


def spread(wanted, lo, hi, gap):
    """Move label positions apart by at least gap, keeping them inside [lo, hi]."""
    order = sorted(range(len(wanted)), key=lambda i: wanted[i])
    pos = [wanted[i] for i in order]
    for i in range(len(pos)):
        pos[i] = max(pos[i], lo if i == 0 else pos[i - 1] + gap)
    if pos and pos[-1] > hi:
        pos[-1] = hi
        for i in range(len(pos) - 2, -1, -1):
            pos[i] = min(pos[i], pos[i + 1] - gap)
    out = [0.0] * len(wanted)
    for i, p in zip(order, pos):
        out[i] = p
    return out


def y_range(values):
    lo, hi = min(values), max(values)
    lo = max(0, math.floor((lo - 4) / 10) * 10)
    hi = min(100, math.ceil((hi + 4) / 10) * 10)
    if hi - lo < 20:
        lo = max(0, hi - 20)
    return lo, hi


def svg_open(w, h, label):
    return ('<svg class="chart" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s" '
            'font-family="%s" font-size="12">' % (w, h, w, h, esc(label), FONT))


def line_chart(series, refs, xlabel, xfmt, base, label, ylab='Solved (%)'):
    """series: dicts(label, color, shape, points=[(x, y, tip)]); refs: horizontal lines (label, y, color, tip)."""
    W, L, R, T, B = 1000, 48, 330, 14, 46
    n = len(series) + len(refs)
    PH = max(240, 15 * n + 16)
    H = T + PH + B
    xs = [p[0] for s in series for p in s['points']]
    ys = [p[1] for s in series for p in s['points']] + [r[1] for r in refs]
    lx = [math.log(x, base) for x in xs]
    x0, x1 = math.floor(min(lx)), math.ceil(max(lx))
    if x1 - x0 < 2:
        x1 = x0 + 2
    pad = .25
    X = lambda v: L + (math.log(v, base) - x0 + pad) / (x1 - x0 + 2 * pad) * (W - L - R)
    y0, y1 = y_range(ys)
    Y = lambda v: T + (y1 - v) / (y1 - y0) * PH
    out = [svg_open(W, H, label)]
    step = 1 if x1 - x0 <= 8 else 2 if x1 - x0 <= 16 else 3
    for e in range(x0, x1 + 1, step):
        x = X(base ** e)
        out.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (x, T, x, T + PH, GRID))
        out.append('<text x="%.1f" y="%d" text-anchor="middle" fill="%s">%s</text>' % (
            x, T + PH + 17, MUTED, xfmt(base ** e)))
    for v in range(y0, y1 + 1, 10 if y1 - y0 > 30 else 5):
        y = Y(v)
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (L, y, W - R, y, GRID))
        out.append('<text x="%d" y="%.1f" text-anchor="end" fill="%s">%d</text>' % (L - 7, y + 4, MUTED, v))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (L, T + PH, W - R, T + PH, AXIS))
    out.append('<text x="%.1f" y="%d" text-anchor="middle" fill="%s">%s</text>' % (
        (L + W - R) / 2, H - 6, MUTED, esc(xlabel)))
    out.append('<text transform="translate(13 %.1f) rotate(-90)" text-anchor="middle" fill="%s">%s</text>' % (
        T + PH / 2, MUTED, esc(ylab)))
    ends, labels = [], []
    for s in series:
        pts = sorted(s['points'])
        ends.append((X(pts[-1][0]), Y(pts[-1][1])))
        labels.append(s['label'])
    for lab, yv, color, tip in refs:
        ends.append((W - R, Y(yv)))
        labels.append(lab)
    ly = spread([e[1] for e in ends], T + 4, T + PH, 14)
    for i, s in enumerate(series):
        pts = sorted(s['points'])
        g = ['<g class="s"><title>%s</title>' % esc(s['label'])]
        if len(pts) > 1:
            d = ' '.join('%s%.1f %.1f' % ('M' if j == 0 else 'L', X(x), Y(y)) for j, (x, y, _) in enumerate(pts))
            g.append('<path d="%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"/>' % (d, s['color']))
        for x, y, tip in pts:
            g.append('<g>%s<title>%s</title></g>' % (marker(s['shape'], X(x), Y(y), s['color']), esc(tip)))
        sx = W - R + 14
        g.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="2"/>' % (
            sx, ly[i], sx + 18, ly[i], s['color']))
        g.append(marker(s['shape'], sx + 9, ly[i], s['color'], 3.6))
        g.append('<text x="%d" y="%.1f" fill="%s">%s</text>' % (sx + 26, ly[i] + 4, INK, esc(s['label'])))
        out.append(''.join(g) + '</g>')
    for j, (lab, yv, color, tip) in enumerate(refs):
        i = len(series) + j
        sx = W - R + 14
        out.append('<g class="s"><title>%s</title><line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" '
                   'stroke-width="1.6" stroke-dasharray="5 4"/><line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" '
                   'stroke-width="2" stroke-dasharray="4 3"/>'
                   '<text x="%d" y="%.1f" fill="%s">%s</text></g>' % (
                       esc(tip), L, Y(yv), W - R, Y(yv), color, sx, ly[i], sx + 18, ly[i], color, sx + 26, ly[i] + 4,
                       INK, esc(lab)))
    out.append('</svg>')
    return ''.join(out)


def bar_chart(items, label, width=1000, name_w=300, note_w=330):
    """items: dicts(name, value, note, tip, color) or dict(divider=text)."""
    rows = len(items)
    H = 30 + 26 * rows
    L, R = name_w, note_w
    X = lambda v: L + v / 100 * (width - L - R)
    out = [svg_open(width, H, label)]
    for v in range(0, 101, 25):
        out.append('<line x1="%.1f" y1="18" x2="%.1f" y2="%d" stroke="%s"/>' % (X(v), X(v), H - 4, GRID))
        out.append('<text x="%.1f" y="12" text-anchor="middle" fill="%s">%d%%</text>' % (X(v), MUTED, v))
    y = 24
    for it in items:
        if 'divider' in it:
            out.append('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4"/>' % (
                y + 4, width, y + 4, INK))
            out.append('<text x="0" y="%d" fill="%s" font-weight="500" letter-spacing="1.2" font-size="11">%s</text>' % (
                y + 19, INK, esc(it['divider'].upper())))
            y += 26
            continue
        out.append('<g class="s"><title>%s</title>' % esc(it['tip']))
        out.append('<text x="%d" y="%d" text-anchor="end" fill="%s">%s</text>' % (L - 10, y + 15, INK, esc(it['name'])))
        w = max(2, X(it['value']) - L)
        out.append('<rect x="%d" y="%d" width="%.1f" height="16" rx="3" fill="%s"/>' % (L, y + 3, w, it.get('color', PALETTE[0])))
        out.append('<text x="%.1f" y="%d" fill="%s" font-weight="500">%s</text>' % (
            L + w + 6, y + 15, INK, esc(it['value_text'])))
        note = it['note'] if len(it['note']) <= 52 else it['note'][:50].rstrip() + '…'
        out.append('<text x="%.1f" y="%d" fill="%s">%s</text></g>' % (X(100) + 64, y + 15, MUTED, esc(note)))
        y += 26
    out.append('</svg>')
    return ''.join(out)


def kfmt(v):
    return human(v)


def make_series(rows, xof, style, tip, by_budget=True):
    """One series per (system, method), split by token budget only when one system has several; best first."""
    groups = {}
    budgets = {}
    for r in rows:
        budgets.setdefault((r['system'], r['method']), set()).add(r['tokens'])
    for r in rows:
        key = (r['system'], r['method'])
        lab = r['system']
        if r['method'] not in ('Whole proof',):
            lab += ' · ' + r['method'].replace('Whole proof + ', '').replace('Whole proof, ', '').lower()
        if by_budget and len(budgets[key]) > 1 and r['tokens']:
            lab += ' · %s tokens' % human(r['tokens'])
        groups.setdefault(lab, []).append(r)
    series = []
    for lab, rs in groups.items():
        pts, seen = [], set()
        for r in sorted(rs, key=lambda r: -r['score']):
            x = xof(r)
            if x not in seen:
                seen.add(x)
                pts.append((x, r['score'], tip(r)))
        color, shape = style(rs[0]['system'])
        series.append(dict(label=lab, color=color, shape=shape, points=pts, best=max(p[1] for p in pts)))
    return sorted(series, key=lambda x: -x['best'])


def board_charts(b, colors):
    """Return (attempts view, token view) HTML for one board."""
    res = b['results']
    ylab = 'Score (%)' if b['group'] == 'autoformalization' else 'Solved (%)'
    with_k = [r for r in res if r['k']]
    without_k = [r for r in res if not r['k']]
    ks = {r['k'] for r in with_k}

    def tip(r):
        bits = [r['system'], '%s%%' % r['score_text']]
        if r['solved']:
            bits.append('%d/%d' % r['solved'])
        bits.append('pass@%d' % r['k'] if r['k'] else r['method'])
        if r['tokens']:
            bits.append('%s tokens per attempt' % human(r['tokens']))
        if r['k'] and r['method'] not in ('Whole proof',):
            bits.append(r['method'])
        bits.append(r['source'][0])
        return ' · '.join(bits)

    shapes = {}

    def style(system):
        f = family(system)
        if system not in shapes:
            used = sum(1 for s in shapes if family(s) == f)
            shapes[system] = SHAPES[used % len(SHAPES)]
        return colors.get(f, OTHER), shapes[system]

    # Attempts view
    if len(ks) >= 2:
        series = make_series(with_k, lambda r: r['k'], style, tip)
        multi = sorted([x for x in series if len(x['points']) > 1],
                       key=lambda x: (-min(len(x['points']), 4), -x['best']))[:10]
        single = [x for x in series if len(x['points']) == 1][:4]
        shown = multi + single
        free = sorted(without_k, key=lambda r: -r['score'])
        seen_free, refs = set(), []
        for r in free:
            if r['system'] not in seen_free and len(refs) < 4:
                seen_free.add(r['system'])
                refs.append((r['system'] + ' (' + r['method'].lower() + ')', r['score'], style(r['system'])[0], tip(r)))
        view_k = line_chart(shown, refs, 'Attempts per problem, k (log scale)', kfmt, 2,
                            b['name'] + ': solved rate against attempts', ylab)
        cap_k = ('Share of problems solved against the number of attempts per problem (pass@k, log scale). Points of '
                 'the same system and method are joined; colour marks the model family and shape the model within it.')
        if refs:
            cap_k += ' Dashed lines are search or agent runs that the source reports without a fixed k.'
        hidden = len(series) - len(shown) + len({r['system'] for r in without_k}) - len(refs)
        if hidden > 0:
            cap_k += ' The figure shows the strongest curves; the table below has all %d systems.' % len(
                {r['system'] for r in res})
    else:
        same_k = len(ks) == 1 and not without_k
        items = [dict(name=r['system'], value=r['score'], value_text=r['score_text'] + '%',
                      note='' if same_k else ('pass@%d' % r['k']) if r['k'] else r['method'], tip=tip(r),
                      color=style(r['system'])[0])
                 for r in sorted(res, key=lambda r: -r['score'])]
        view_k = bar_chart(items, b['name'] + ': solved rate')
        cap_k = ('Share of problems solved. Every source here reports %s, so the bars are directly comparable on '
                 'attempts (not necessarily on tokens or tools).' % ('pass@%d' % min(ks) if ks else 'one search run'))
        if ks and without_k:
            cap_k = ('Share of problems solved. Rows marked with a method instead of pass@k are search or agent runs '
                     'with their own budget; the others are pass@%d.' % min(ks))
    # Token view
    budget = [r for r in with_k if r['tokens']]
    if len(budget) >= 2:
        series = make_series(budget, lambda r: r['k'] * r['tokens'], style, tip, by_budget=False)[:14]
        view_b = line_chart(series, [], 'Token budget per problem: k × max tokens per attempt (log scale)', human, 10,
                            b['name'] + ': solved rate against token budget', ylab)
        missing = sorted({r['system'] for r in res} - {r['system'] for r in budget})
        cap_b = ('Share of problems solved against the token budget per problem: k times the maximum tokens per '
                 'attempt that the source states. This is a cap, not the tokens actually used.')
        if missing:
            cap_b += ' %s on this benchmark have no stated token cap and are left out; they are in the table.' % (
                plural(len(missing), 'other system'))
    else:
        one = budget[0] if budget else None
        view_b = ('<div class="empty">%s Switch back to attempts above.</div>' % (
            'Only one row here states a token cap (%s, %s tokens per attempt), so there is no curve to draw.' % (
                esc(one['system']), human(one['tokens'])) if one else
            'None of the sources for this benchmark state a token cap per attempt, so there is nothing to place on a '
            'token axis yet.'))
        cap_b = 'No token view for this benchmark.'
    return view_k, view_b, cap_k, cap_b


def board_table(b):
    """One row per system and setting, one column per k, so each name appears once."""
    res = b['results']
    count = {}
    for r in res:
        if r['k']:
            count[r['k']] = count.get(r['k'], 0) + 1
    ks = sorted(sorted(count, key=lambda k: (-count[k], k))[:6])
    other = any(r['k'] and r['k'] not in ks for r in res)
    free = any(not r['k'] for r in res)
    rows = {}
    for r in res:
        bits = []
        if r['method'] != 'Whole proof':
            bits.append(r['method'])
        if r['tokens']:
            bits.append('max %s tokens per attempt' % human(r['tokens']))
        key = (r['system'], ' · '.join(bits), r['source'][1])
        rows.setdefault(key, []).append(r)
    by_system = {}
    for key, rs in rows.items():
        by_system.setdefault(key[0], []).append((key, rs))
    order = sorted(by_system, key=lambda s: -max(r['score'] for _, rs in by_system[s] for r in rs))
    one_setting = len({key[1] for key in rows}) == 1
    one_source = len({key[2] for key in rows}) == 1
    head = ('<tr><th>System</th>' + ('' if one_setting else '<th>Setting</th>') +
            ''.join('<th class="num">pass@%d</th>' % k for k in ks) +
            ('<th class="num">Other k</th>' if other else '') +
            ('<th class="num">No fixed k</th>' if free else '') + ('' if one_source else '<th>Source</th>') + '</tr>')
    body = []
    for sname in order:
        group = sorted(by_system[sname], key=lambda kr: -max(r['score'] for r in kr[1]))
        for i, (key, rs) in enumerate(group):
            cells = []
            if other:
                pass
            for k in ks + (['other'] if other else []) + ([None] if free else []):
                if k == 'other':
                    hit = sorted([r for r in rs if r['k'] and r['k'] not in ks], key=lambda r: r['k'])
                    cells.append('<td class="num">%s</td>' % (''.join(
                        '<span class="ok"><b>%s</b> @%s</span>' % (esc(r['score_text']), human(r['k'])) for r in hit)
                        if hit else '<span class="none">·</span>'))
                    continue
                hit = [r for r in rs if r['k'] == k]
                if hit:
                    r = max(hit, key=lambda r: r['score'])
                    cells.append('<td class="num"><b>%s</b>%s</td>' % (
                        esc(r['score_text']),
                        '<small>%d/%d</small>' % r['solved'] if r['solved'] and r['solved'][1] != 100 else ''))
                else:
                    cells.append('<td class="num none">·</td>')
            src = rs[0]['source']
            first = ('<td class="sysc" rowspan="%d">%s%s</td>' % (
                len(group), esc(sname), ' <span class="open">open</span>' if rs[0]['weights'] == 'Open' else '')
                if i == 0 else '')
            setting = '' if one_setting else '<td class="set">%s</td>' % (
                md(key[1]) if key[1] else '<span class="sub">Whole proof</span>')
            source = '' if one_source else '<td><a href="%s">%s</a></td>' % (esc(src[1]), esc(src[0]))
            body.append('<tr%s>%s%s%s%s</tr>' % (' class="first"' if i == 0 else '', first, setting, ''.join(cells), source))
    note = []
    if one_setting:
        note.append('Every row: %s.' % (md(next(iter(rows))[1]) if next(iter(rows))[1] else 'whole proof'))
    if one_source:
        r0 = res[0]['source']
        note.append('Source: <a href="%s">%s</a>.' % (esc(r0[1]), esc(r0[0])))
    lead = '<p class="sub">%s</p>' % ' '.join(note) if note else ''
    return lead + '<div class="scroll"><table class="rt"><thead>%s</thead><tbody>%s</tbody></table></div>' % (
        head, ''.join(body))


# -------------------------------------------------------------------------------------------------------------- pages

def stat(n, label):
    return '<div class="stat"><b>%s</b><span>%s</span></div>' % (n, esc(label))


def best(rows):
    return max(rows, key=lambda r: (r['score'], -(r['k'] or 0)))


def overview_figure(data, colors):
    items = []
    for g in data['groups']:
        boards = [b for b in data['boards'] if b['group'] == g['id']]
        if not boards:
            continue
        items.append(dict(divider=g['name']))
        pick = {}
        for b in boards:
            key = b['name'].split(' · ')[0]
            if key not in pick or len(b['results']) > len(pick[key]['results']):
                pick[key] = b
        for b in boards:
            if pick[b['name'].split(' · ')[0]] is not b:
                continue
            r = best(b['results'])
            items.append(dict(name=b['name'], value=r['score'], value_text=r['score_text'] + '%',
                              note=r['system'] + (' · pass@%d' % r['k'] if r['k'] else ''),
                              tip='%s: best reported %s%% by %s' % (b['name'], r['score_text'], r['system']),
                              color='#285ac4'))
    return bar_chart(items, 'Best reported result on each benchmark', width=1100, name_w=300, note_w=360)


def index_page(data, colors):
    lead = f'''<section class="hero"><div class="wrap heroin">{hero_svg()}
<h1>AI Math Foundations</h1>
<p class="lede">A shared collection of resources for formal verification, theory and quantifying what AI can do,
across mathematics, physics, computer science and the sciences.</p>
</div></section>'''
    body = '''<section class="intro"><p>Things are moving fast. Every few weeks there's a new prover, a new benchmark, a new library
or a new result about what models can and can't do, and it's surprisingly easy to spend a month building something
another group already released. This collects those resources in one place: formal verification in Lean and other
proof assistants, libraries for every field we could find, the theory behind AI, and ways to measure what it can do. The hope is that we all learn from each other and don't duplicate work.</p>
<p>Every entry links to someone's code, model, data or paper, with a line on what it's good for and, where it matters,
one thing to check first. If you've built or found something useful, please add it! Each page comes from a table in the
<a href="%s">repository</a>, so a pull request with one row is all it takes :)</p>
<p class="credit">Maintained by <a href="https://www.robertj1.com/">Robert Joseph George</a>.</p></section>''' % REPO
    return page('index.html', 'Overview', body, lead)


def hero_data(seed=7):
    """Geometry of the overview animation: a flow field whose particles settle into a proof tree."""
    rnd = random.Random(seed)
    W, H = 600, 300
    wells = [(150, 90, 70, 1.0), (300, 210, 80, 1.2), (470, 120, 75, 0.9), (420, 250, 60, 0.6)]

    def field(x, y):
        gx = gy = 0.0
        for cx, cy, sg, a_ in wells:
            e = a_ * math.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * sg * sg)) / (sg * sg)
            gx += e * (x - cx)
            gy += e * (y - cy)
        # descend the landscape and swirl around each basin
        return -gx * 900 - gy * 1400, -gy * 900 + gx * 1400

    def stream(x, y, steps, h=1.0):
        pts = [(x, y)]
        for _ in range(steps):
            vx, vy = field(x, y)
            n = math.hypot(vx, vy) or 1.0
            sp = min(n, 2.4)
            x += h * sp * vx / n
            y += h * sp * vy / n
            pts.append((x, y))
        return pts

    # proof tree: 16 leaves (lemmas) on the left, one theorem on the right
    levels = [16, 8, 4, 2, 1]
    xs = [170, 262, 350, 432, 512]
    nodes, edges = [], []
    for li, n in enumerate(levels):
        for k in range(n):
            y = 20 + (k + 0.5) * 260 / n
            nodes.append(dict(level=li, x=xs[li], y=y))
    start = [0]
    for li in range(1, len(levels)):
        start.append(start[-1] + levels[li - 1])
    for li in range(1, len(levels)):
        for k in range(levels[li]):
            parent = start[li] + k
            for c in (2 * k, 2 * k + 1):
                edges.append((start[li - 1] + c, parent))
    for child, parent in [(3, start[1] + 2), (9, start[1] + 3), (start[1] + 1, start[2] + 1), (start[2] + 2, start[3])]:
        edges.append((child, parent))                       # lemmas reused elsewhere: a DAG, not only a tree
    for nd in nodes:
        sx, sy = rnd.uniform(20, W - 20), rnd.uniform(20, H - 20)
        nd['flow'] = stream(sx, sy, 70)[::10]
    dust = []
    for _ in range(46):
        sx, sy = rnd.uniform(0, W), rnd.uniform(0, H)
        dust.append(dict(path=stream(sx, sy, 120)[::12], dur=rnd.uniform(9, 15), delay=-rnd.uniform(0, 15),
                         r=rnd.uniform(1.1, 2.0)))
    lines = []
    for _ in range(16):
        sx, sy = rnd.uniform(0, W), rnd.uniform(0, H)
        lines.append(stream(sx, sy, 160, 1.6))
    return dict(W=W, H=H, nodes=nodes, edges=edges, dust=dust, lines=lines)


def hero_svg():
    """Particles drift down a flow field (training dynamics), settle into a proof DAG, edges are checked from the
    lemmas to the theorem, and the whole thing dissolves back into the flow. CSS animation only; no script."""
    d = hero_data()
    T = 14
    css, out = [], []
    f = lambda v: '%.1f' % v
    for pts in d['lines']:
        out.append('<path d="M%s" class="hl"/>' % ' L'.join('%s %s' % (f(x), f(y)) for x, y in pts))
    for i, q in enumerate(d['dust']):
        n = len(q['path'])
        frames = []
        for j, (x, y) in enumerate(q['path']):
            pct = 100 * j / (n - 1)
            op = 0 if j in (0, n - 1) else .55
            frames.append('%.1f%%{transform:translate(%spx,%spx);opacity:%s}' % (pct, f(x), f(y), op))
        css.append('@keyframes d%d{%s}' % (i, ''.join(frames)))
        out.append('<circle r="%.1f" class="hd" style="animation:d%d %.1fs linear %.1fs infinite"/>' % (
            q['r'], i, q['dur'], q['delay']))
    for i, (c, p_) in enumerate(d['edges']):
        a_, b_ = d['nodes'][c], d['nodes'][p_]
        mx = (a_['x'] + b_['x']) / 2
        lv = a_['level']
        t0 = 52 + 6 * lv
        css.append('@keyframes e%d{0%%,%d%%{stroke-dashoffset:1;opacity:0}%d%%{opacity:1}%d%%{stroke-dashoffset:0;opacity:1}'
                   '90%%{stroke-dashoffset:0;opacity:1}97%%,100%%{stroke-dashoffset:0;opacity:0}}' % (i, t0, t0 + 1, t0 + 6))
        out.append('<path d="M%s %s C%s %s %s %s %s %s" pathLength="1" class="he" style="animation:e%d %ds linear infinite"/>' % (
            f(a_['x']), f(a_['y']), f(mx), f(a_['y']), f(mx), f(b_['y']), f(b_['x']), f(b_['y']), i, T))
    for i, nd in enumerate(d['nodes']):
        fl = nd['flow']
        frames = ['0%%{transform:translate(%spx,%spx);opacity:0}' % (f(fl[0][0]), f(fl[0][1]))]
        for j, (x, y) in enumerate(fl[1:], 1):
            pct = 4 + 30 * j / (len(fl) - 1)
            frames.append('%.1f%%{transform:translate(%spx,%spx);opacity:1}' % (pct, f(x), f(y)))
        ex, ey = fl[-1]
        for j in range(1, 7):
            u = j / 6
            e = u * u * (3 - 2 * u)
            frames.append('%.1f%%{transform:translate(%spx,%spx);opacity:1}' % (
                34 + 18 * u, f(ex + (nd['x'] - ex) * e), f(ey + (nd['y'] - ey) * e)))
        frames.append('90%%{transform:translate(%spx,%spx);opacity:1}' % (f(nd['x']), f(nd['y'])))
        frames.append('97%%{transform:translate(%spx,%spx);opacity:0}' % (f(nd['x']), f(nd['y'])))
        frames.append('100%%{transform:translate(%spx,%spx);opacity:0}' % (f(fl[0][0]), f(fl[0][1])))
        css.append('@keyframes n%d{%s}' % (i, ''.join(frames)))
        lv = nd['level']
        on = 57 + 6 * lv
        css.append('@keyframes c%d{0%%,%d%%{fill:#c7d5f3}%d%%,92%%{fill:%s}100%%{fill:#c7d5f3}}' % (
            i, on, on + 2, '#1d3f8f' if lv == 4 else '#285ac4'))
        r = 7 if lv == 4 else 4.6 - 0.5 * (3 - lv) if lv < 4 else 4
        out.append('<g transform="translate(%s %s)" style="animation:n%d %ds linear infinite"><circle r="%.1f" class="hn" '
                   'style="animation:c%d %ds linear infinite"/>%s</g>' % (
                       f(nd['x']), f(nd['y']), i, T, r, i, T,
                       '<circle r="7" class="hr" style="animation:ring %ds ease-out infinite"/>' % T if lv == 4 else ''))
    css.append('@keyframes ring{0%,82%{r:7px;opacity:0}83%{opacity:.8}92%{r:26px;opacity:0}100%{r:26px;opacity:0}}')
    style = ('<style>.hl{fill:none;stroke:#cfdaf3;stroke-width:1;opacity:.75}.hd{fill:#8fa9e3}'
             '.he{fill:none;stroke:#285ac4;stroke-width:1.3;stroke-dasharray:1;stroke-dashoffset:0;opacity:.9}'
             '.hn{fill:#285ac4;stroke:#fff;stroke-width:1.5}.hr{fill:none;stroke:#285ac4;stroke-width:1.5;opacity:0}'
             + ''.join(css) +
             '@media (prefers-reduced-motion: reduce){.hero-anim *{animation:none!important}.hd{display:none}}</style>')
    return ('<svg class="mesh hero-anim" viewBox="0 0 %d %d" aria-hidden="true">%s%s</svg>' % (
        d['W'], d['H'], style, ''.join(out)))


def leaderboard_page(data, colors):
    boards, groups = data['boards'], data['groups']
    scores = sum(len(b['results']) for b in boards)
    # Matrix: systems x benchmarks (boards with at least 3 systems), cells per k mode.
    cols = [b for b in boards if len({r['system'] for r in b['results']}) >= 6 and b['group'] != 'autoformalization']
    systems = {}
    for b in cols:
        for r in b['results']:
            systems.setdefault(r['system'], {}).setdefault(b['id'], []).append(r)
    modes = [('any', 'Best at any k', lambda r: True), ('k1', 'pass@1', lambda r: r['k'] == 1),
             ('k32', 'pass@32', lambda r: r['k'] == 32)]
    weights = {}
    for b in boards:
        for r in b['results']:
            if r['weights'] != '—':
                weights[r['system']] = r['weights']

    def cell(rs):
        parts = []
        for mid, _, ok in modes:
            pick = [r for r in rs if ok(r)]
            if pick:
                r = best(pick)
                kk = 'k=%d' % r['k'] if r['k'] else r['method'].lower()
                parts.append('<span class="m m-%s" title="%s"><b>%s</b><i>%s</i></span>' % (
                    mid, esc('%s · %s · %s' % (r['system'], kk, r['source'][0])), esc(r['score_text']), esc(kk)))
            else:
                parts.append('<span class="m m-%s none">·</span>' % mid)
        return ''.join(parts)

    leaders = {best(b['results'])['system'] for b in cols}
    keep = [s for s in systems if len(systems[s]) >= 3 or s in leaders]
    order = sorted(keep, key=lambda s: (-len(systems[s]), -max(r['score'] for v in systems[s].values() for r in v), s))
    head1, head2 = ['<th class="sys" rowspan="2">System</th>'], []
    for g in groups:
        gc = [b for b in cols if b['group'] == g['id']]
        if gc:
            head1.append('<th class="gs grp" colspan="%d">%s</th>' % (len(gc), esc(g['name'])))
            for i, b in enumerate(gc):
                head2.append('<th class="%s"><a href="#%s">%s</a></th>' % ('gs' if i == 0 else '', b['id'], esc(b['name'])))
    body_rows = []
    for s in order:
        tds = ['<th class="sys">%s%s</th>' % (esc(s), ' <span class="open">open</span>' if weights.get(s) == 'Open' else '')]
        for g in groups:
            gc = [b for b in cols if b['group'] == g['id']]
            for i, b in enumerate(gc):
                rs = systems[s].get(b['id'])
                tds.append('<td class="%s">%s</td>' % ('gs' if i == 0 else '', cell(rs) if rs else '<span class="none">·</span>'))
        body_rows.append('<tr>' + ''.join(tds) + '</tr>')
    matrix = ('<div class="matrix"><table><thead><tr>%s</tr><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
        ''.join(head1), ''.join(head2), ''.join(body_rows)))
    radios = ''.join('<input type="radio" name="m" id="m-%s" class="sr"%s>' % (mid, ' checked' if i == 0 else '')
                     for i, (mid, _, _) in enumerate(modes))
    radios += '<input type="radio" name="x" id="x-k" class="sr" checked><input type="radio" name="x" id="x-b" class="sr">'
    mode_labels = ''.join('<label for="m-%s">%s</label>' % (mid, esc(t)) for mid, t, _ in modes)
    # Per-group sections with board cards.
    secs, fig = [], 1
    nav = []
    for g in groups:
        gb = [b for b in boards if b['group'] == g['id']]
        if not gb:
            continue
        nav.append('<a href="#%s">%s</a>' % (g['id'], esc(g['name'])))
        cards = []
        for b in gb:
            fig += 1
            vk, vb, ck, cb = board_charts(b, colors)
            table = board_table(b)
            ksum = sorted({r['k'] for r in b['results'] if r['k']})
            cards.append(f'''<article class="board" id="{b['id']}"><div class="bh"><h3>{esc(b['name'])}</h3>
</div>
<p class="desc">{md(b['desc'])}</p>
<figure><div class="view view-k">{vk}</div><div class="view view-b">{vb}</div>
<figcaption><b>Figure {fig}.</b> {esc(b['name'])}. <span class="cap-k">{esc(ck)}</span>
<span class="cap-b">{esc(cb)}</span> Hover a mark for the exact row and its source.</figcaption></figure>
<details><summary>Exact numbers and sources</summary>{table}</details></article>''')
        secs.append(f'''<section class="group" id="{g['id']}"><div class="divider"><h2>{esc(g['name'])}</h2></div>
<p class="gintro">{md(g['intro'])}</p>{''.join(cards)}</section>''')
    body = f'''{radios}<div class="pagehead"><h1>Lean leaderboard</h1></div>
<div class="controls"><div class="seg" role="group" aria-label="Matrix cells"><span>Cells</span>{mode_labels}</div>
<div class="seg" role="group" aria-label="Chart x-axis"><span>Charts: x-axis</span><label for="x-k">Attempts (pass@k)</label><label for="x-b">Token budget</label></div>
<nav class="jump">{''.join(nav)}<a href="leaderboard.csv">CSV</a></nav></div>
<section class="fig"><h2 class="h2s">Where things stand</h2>
<figure>{overview_figure(data, colors)}
<figcaption><b>Figure 1.</b> Best reported result for each benchmark setting below, grouped by kind of task, with the
system and number of attempts on the right. Settings differ in attempts, tokens, tools and statement versions, so
compare within a benchmark rather than across this figure. Autoformalization scores use each paper's own judge.</figcaption></figure></section>
<section><h2 class="h2s">All systems at a glance</h2>
<p class="sub">The small text under a score is the k it was measured at. Pick a fixed k above to compare like with
like.</p>{matrix}</section>
{''.join(secs)}'''
    return page('leaderboard.html', 'Leaderboard', body)


def entry(r, topics=None):
    tag = '' if r['status'] == 'Untracked' else '<span class="tag %s">%s</span>' % (r['status'], r['status'])
    when = a(r['ref'], r['date'], 'date') if r['date'] else ''
    where = ' · ' + esc(topics[r['topic']]) if topics else ''
    watch = '' if r['con'] in ('—', '-') else '<p class="warn"><b>Watch out.</b> %s</p>' % md(r['con'])
    team = r['team']
    if team.startswith(r['name']):
        team = team[len(r['name']):].lstrip(' ·') or ''
    return (f'<div class="entry"><div class="who">{a(r["url"], r["name"], "name")}<span class="sub">{esc(team)}{where}</span></div>'
            f'<div class="what"><p>{md(r["pro"])}</p>{watch}</div>'
            f'<div class="when">{tag}{when}</div></div>')


def domains_page(data):
    libs = [r for r in data['resources'] if r['topic'] == 'libraries']
    sections = []
    for r in libs:
        if r['section'] not in sections:
            sections.append(r['section'])
    check(all(' · ' in x for x in sections), 'Library headings must read "Group · Domain"')
    groups = []
    for x in sections:
        g = x.split(' · ', 1)[0]
        if g not in groups:
            groups.append(g)
    tiles, blocks = [], []
    for g in groups:
        doms = [x for x in sections if x.startswith(g + ' · ')]
        n = sum(1 for r in libs if r['section'] in doms)
        t = []
        for x in doms:
            rs = [r for r in libs if r['section'] == x]
            t.append('<a class="tile" href="#%s"><b>%s</b><small>%s</small></a>' % (
                slug(x), esc(x.split(' · ', 1)[1]),
                esc(', '.join(r['name'] for r in rs[:3]) + (' …' if len(rs) > 3 else ''))))
        tiles.append('<div class="tgroup"><div class="tglabel">%s</div><div class="tiles">%s</div></div>' % (
            esc(g), ''.join(t)))
        body = []
        for x in doms:
            rs = [r for r in libs if r['section'] == x]
            body.append('<h3 class="sech" id="%s">%s</h3>%s' % (
                slug(x), esc(x.split(' · ', 1)[1]), ''.join(entry(r) for r in rs)))
        blocks.append('<section class="domain" id="%s"><div class="divider"><h2>%s</h2></div>%s</section>' % (
            slug(g), esc(g), ''.join(body)))
    body = f'''<div class="pagehead"><h1>Lean by domain</h1></div>
{''.join(tiles)}{''.join(blocks)}'''
    return page('domains.html', 'Lean by domain', body)


def sectioned(rows, topics=None):
    """Entries grouped under their README '## ' headings, in file order."""
    order = []
    for r in rows:
        if r['section'] not in order:
            order.append(r['section'])
    out = []
    for sec in order:
        rs = [r for r in rows if r['section'] == sec]
        if sec:
            out.append('<h3 class="sech">%s</h3>' % esc(sec))
        out.append(''.join(entry(r, topics) for r in rs))
    return ''.join(out)


def tools_page(data):
    res = data['resources']
    side, blocks = [], []
    for t in [t for t in TOOL_TOPICS if t in data['topics']]:
        rs = [r for r in res if r['topic'] == t]
        side.append('<a href="#%s">%s</a>' % (t, esc(data['topics'][t])))
        blocks.append('<section class="topic" id="%s"><div class="divider"><h2>%s</h2></div>%s</section>' % (
            t, esc(data['topics'][t]), sectioned(rs)))
    body = f'''<div class="pagehead"><h1>Tools, models and data</h1></div>
<div class="split"><aside class="side"><div class="label">Topics</div>{''.join(side)}
<div class="legend"><span class="tag Recent">Recent</span> commit within 90 days<br><span class="tag Quiet">Quiet</span> older,
may be finished<br><span class="tag Archived">Archived</span> GitHub’s flag<br><span class="tag Hub">Hub</span> Hugging Face
update date</div></aside>
<div>{''.join(blocks)}</div></div>'''
    return page('tools.html', 'Tools, models and data', body)


def community_page(data):
    teams = [r for r in data['resources'] if r['topic'] == 'teams']
    orgs = [r for r in data['resources'] if r['topic'] == 'organizations']
    body = f'''<div class="pagehead"><h1>Teams, companies and open projects</h1></div>
<section id="teams"><div class="divider"><h2>Program teams</h2></div>{sectioned(teams)}</section>
{'<section id="organizations"><div class="divider"><h2>Companies, foundations and open projects</h2></div>' + sectioned(orgs) + '</section>' if orgs else ''}
<section id="contribute"><div class="divider"><h2>Contributing</h2></div>
<p>Every page is built from the tables in the {a(REPO, 'repository')}: add a row to the README of the matching topic
and open a pull request. The {a(REPO + '/blob/main/CONTRIBUTING.md', 'contribution guide')} has the columns.</p></section>'''
    return page('community.html', 'Teams', body)


def foundations_page(data):
    rows = [r for r in data['resources'] if r['topic'] == 'foundations']
    body = f'''<div class="pagehead"><h1>Foundations of AI</h1><p>{md(data['intro'].get('foundations', ''))}</p></div>
{sectioned(rows) if rows else '<p class="sub">Coming soon.</p>'}'''
    return page('foundations.html', 'Foundations of AI', body)


def write_csv(data, dest):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(['Group', 'Benchmark setting', 'System', 'Weights', 'Score (%)', 'Solved', 'Total', 'k',
                'Max tokens per attempt', 'Method', 'Checked', 'Source', 'Source URL'])
    names = {g['id']: g['name'] for g in data['groups']}
    for b in data['boards']:
        for r in b['results']:
            w.writerow([names[b['group']], b['name'], r['system'], r['weights'], r['score_text'],
                        r['solved'][0] if r['solved'] else '', r['solved'][1] if r['solved'] else '', r['k'] or '',
                        r['tokens'] or '', re.sub(LINK, r'\1', r['method']), r['checked'], r['source'][0], r['source'][1]])
    (dest / 'leaderboard.csv').write_text(buf.getvalue())


def build():
    data = load()
    colors = family_colors(data['boards'])
    dest = ROOT / 'dist'
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir()
    shutil.copy(SITE / 'style.css', dest / 'style.css')
    shutil.copytree(SITE / 'fonts', dest / 'fonts')
    pages = dict(index=index_page(data, colors), leaderboard=leaderboard_page(data, colors),
                 domains=domains_page(data), tools=tools_page(data), community=community_page(data),
                 foundations=foundations_page(data))
    for name, text in pages.items():
        check('<script' not in text.lower(), 'Pages must not contain scripts')
        (dest / (name + '.html')).write_text(text)
    (dest / '.nojekyll').write_text('')
    write_csv(data, dest)
    (dest / 'leaderboard.json').write_text(json.dumps(
        [dict(group=b['group'], benchmark=b['name'], **{k: v for k, v in r.items() if k != 'score_text'})
         for b in data['boards'] for r in b['results']], ensure_ascii=False, indent=1))
    print(len({r['url'] for r in data['resources']}), 'unique links,', len(data['resources']), 'entries,',
          len(data['boards']), 'boards,', sum(len(b['results']) for b in data['boards']), 'scores')


if __name__ == '__main__':
    build()
