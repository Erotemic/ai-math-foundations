"""Refresh existing GitHub signals only. Abort before writing if any lookup fails.

Uses the GraphQL API in batches (about a dozen requests for the whole directory), so it stays well inside the
hourly limit of the Actions token.
"""
import json, os, re
from datetime import date, datetime, timezone
from urllib.request import Request, urlopen
from build import ROOT

today = datetime.now(timezone.utc).date()
ROW = re.compile(r'\[[\d-]+\]\(https://github.com/([\w.-]+/[\w.-]+)/commit/[a-f0-9]{40}\) \| (Recent|Quiet|Archived) \|')
BATCH = 50


def graphql(query):
    headers = {'User-Agent': 'ai-math-foundations-directory', 'Content-Type': 'application/json'}
    if token := os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = 'Bearer ' + token
    body = json.dumps({'query': query}).encode()
    with urlopen(Request('https://api.github.com/graphql', data=body, headers=headers), timeout=60) as response:
        out = json.load(response)
    if out.get('errors'):
        raise RuntimeError(out['errors'])
    return out['data']


def lookup(repos):
    found = {}
    for i in range(0, len(repos), BATCH):
        chunk = repos[i:i + BATCH]
        parts = []
        for j, repo in enumerate(chunk):
            owner, name = repo.split('/')
            parts.append('r%d: repository(owner: %s, name: %s) { isArchived defaultBranchRef { target { '
                         '... on Commit { oid committedDate } } } }' % (j, json.dumps(owner), json.dumps(name)))
        data = graphql('query {\n%s\n}' % '\n'.join(parts))
        for j, repo in enumerate(chunk):
            r = data['r%d' % j]
            if not r or not r['defaultBranchRef']:
                raise RuntimeError('lookup failed for ' + repo + ' (renamed or deleted?)')
            c = r['defaultBranchRef']['target']
            d = date.fromisoformat(c['committedDate'][:10])
            status = 'Archived' if r['isArchived'] else 'Recent' if (today - d).days <= 90 else 'Quiet'
            found[repo] = f"[{d}](https://github.com/{repo}/commit/{c['oid']}) | {status} |"
    return found


def refresh():
    pages = {p: p.read_text() for p in ROOT.glob('*/README.md') if 'Activity checked ' in p.read_text()}
    repos = sorted({m[1] for s in pages.values() for m in ROW.finditer(s)})
    found = lookup(repos)
    for p, s in pages.items():
        s = ROW.sub(lambda m: found[m[1]], s)
        p.write_text(re.sub(r'Activity checked [\d-]+', f'Activity checked {today}', s))
    print(len(repos), 'repositories refreshed')


if __name__ == '__main__':
    refresh()
