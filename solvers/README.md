# Automation and external solvers

If you're integrating a solver, could you also link an example of what comes back to Lean? E.g. does it suggest a proof, return a certificate we check or do we have to trust the answer?

## Inside Lean

| Resource | Team or maintainer | Useful for | Watch out for | Last update | Activity |
| --- | --- | --- | --- | --- | --- |
| [Aesop](https://github.com/leanprover-community/aesop) | Lean community | Building proof search with custom rules | A broad rule set can make search explode. Start with a small local set. | [2026-12-03](https://github.com/leanprover-community/aesop/commit/b6c08e4ab3d2e53692e6ff1d59c05756b30633a7) | Recent |
| [grind](https://lean-lang.org/doc/reference/latest/The--grind--tactic/) | Lean core (leanprover) | Built-in SMT-inspired tactic combining congruence closure, E-matching, constraint propagation, case analysis and solvers for linear integer arithmetic and commutative rings, producing ordinary Lean proof terms. | The manual says grind is not designed for combinatorially exploding goals (large pigeonhole, Sudoku encodings); use bv_decide for bit-level or Boolean problems. | — | Untracked |
| [omega](https://lean-lang.org/doc/reference/latest/Tactic-Proofs/Tactic-Reference/#omega) | Lean core (leanprover) | Decision procedure for linear arithmetic over Nat and Int, including divisibility by literals, / and % by literals and natural subtraction case splits. | The docstring says it is not yet a full decision procedure (no dark or grey shadows). | — | Untracked |
| [bv_decide](https://lean-lang.org/doc/reference/latest/Tactic-Proofs/Tactic-Reference/#bv_decide) | Lean core (leanprover) | Closes fixed-width BitVec and Bool goals by calling the CaDiCaL SAT solver and checking its certificate inside Lean. | Goals are limited to the Lean equivalent of QF_BV, and checking time grows with certificate size. | — | Untracked |
| [Canonical](https://github.com/chasenorman/CanonicalLean) | Chase Norman (chasenorman) | Lean tactic for Canonical, an exhaustive search procedure for terms in dependent type theory that proves theorems, synthesizes programs and constructs objects. | Added as a Lake dependency (lake update Canonical); it is an exhaustive term search, not a call to an external ATP. | [2026-12-08](https://github.com/chasenorman/CanonicalLean/commit/21a889e2d39b5f163880755f3007fd8f6d4c989b) | Recent |
| [LP (lp and maximize tactics)](https://github.com/leanprover/lp) | leanprover | lp and maximize tactics for linear-arithmetic goals, plus a verified LP solver that runs SoPlex as an untrusted oracle and checks its exact certificate in pure Lean. | The production FFI backend needs SoPlex; the zero-install backend is slow beyond toy LPs; pinned to Lean v4.33.1 with the last commit in August 2026. | [2026-08-26](https://github.com/leanprover/lp/commit/e87b229a42a0373e6750f5af17ec409787c42832) | Quiet |

## Hammers and external solvers

| Resource | Team or maintainer | Useful for | Watch out for | Last update | Activity |
| --- | --- | --- | --- | --- | --- |
| [LeanHammer](https://cmu-l3.github.io/lean-hammer/) | Thomas Zhu, Joshua Clune and collaborators | Combining premise selection, search and reconstruction | Premise selection can miss a key lemma. Try supplying it explicitly. | [2026-11-26](https://github.com/JOSHCLUNE/LeanHammer/commit/93ab54b694b29352ac4a5862cd218a314c4501bd) | Recent |
| [lean-auto](https://github.com/leanprover-community/lean-auto) | Lean community | Translating goals for automated theorem provers | Check the translation and reconstruction settings when changing backends. | [2026-11-24](https://github.com/leanprover-community/lean-auto/commit/1b07c5c089785e5811165f2c67d11ec3ffb3e58c) | Recent |
| [Duper](https://github.com/leanprover-community/duper) | Joshua Clune and collaborators | First-order theorem proving in Lean | Higher-order structure can require preprocessing before first-order search. | [2026-11-24](https://github.com/leanprover-community/duper/commit/0958200fe25740c5a171bb2bf67559d631165d59) | Recent |
| [lean-smt](https://github.com/ufmg-smite/lean-smt) | UFMG SMITE | Sending Lean goals to SMT solvers and exploring proof reconstruction | Proof reconstruction depends on the solver version and supported fragment. | [2026-11-24](https://github.com/ufmg-smite/lean-smt/commit/253c9233ae636fb2665b44f05f72909019eb8f7d) | Recent |
| [LeanLink (Wolfram)](https://github.com/WolframInstitute/LeanLink) | Wolfram Institute | Wolfram Language paclet that embeds the Lean runtime: load Lake projects and Mathlib, inspect constants as symbolic expressions, run tactics step by step, list axioms and replay modules through the kernel, and re-check Lean constants in Wolfram's TypeTheory kernel. | Needs Mathematica or the Wolfram Engine, is tied to the toolchain it was built against (v4.36.0 in the README), and the repository has no license file. | [2026-11-24](https://github.com/WolframInstitute/LeanLink/commit/a384168cd78e811f6405a29263c1d94cb4b1bf4a) | Recent |
| [SymLean](https://github.com/lean-dojo/SymLean) | LeanDojo / Caltech | Checking symbolic computations from computer algebra systems | Simplifications involving division still need domain checks. Try the singular case. | [2026-12-12](https://github.com/lean-dojo/SymLean/commit/a31cc8f58f0df9a4a158150fdac14e6b2fc9043b) | Recent |

## SAT and computation for open problems

| Resource | Team or maintainer | Useful for | Watch out for | Last update | Activity |
| --- | --- | --- | --- | --- | --- |
| [Trestle](https://github.com/FormalSAT/trestle) | Carnegie Mellon University · expMath | Lean library of SAT utilities (encodings, solver APIs, file-format printers and parsers) used for the end-to-end verification of Keller's conjecture. | README says the core library is not very stable yet; pinned to Lean v4.21.0. | [2025-07-17](https://github.com/FormalSAT/trestle/commit/21e589d76f411d9ee3a70926c860e5c67285db7c) | Quiet |
| [Doubly saturated Ramsey graphs checker](https://github.com/bprzybocki/doubly-saturated) | Carnegie Mellon University · expMath | Script that checks a conjecture on doubly saturated Ramsey graphs with SAT and clique tools. | Needs cliquer, kissat and satsuma on PATH plus PySAT; no license reported by the API. | [2026-07-01](https://github.com/bprzybocki/doubly-saturated/commit/389d344cce15b594710c03496eafb069a3646a1e) | Quiet |
| [HighSchoolAlgebraSAT](https://github.com/bsubercaseaux/HighSchoolAlgebraSAT) | Carnegie Mellon University · expMath | SAT encoding used to attack Tarski's high school algebra problem. | Needs PySAT; no license reported by the API. | [2026-08-08](https://github.com/bsubercaseaux/HighSchoolAlgebraSAT/commit/5c75164908f5648582b293dc851b79b097491654) | Quiet |
| [Queen coloring encodings](https://github.com/bsubercaseaux/QueenColoringEncodings) | Carnegie Mellon University · expMath | Many SAT encodings for the chromatic number of the queen's graph, with a benchmarking harness. | Needs PySAT and kissat on PATH; no license reported by the API. | [2026-09-17](https://github.com/bsubercaseaux/QueenColoringEncodings/commit/efba4d9a95467c92fd1919063b06a6793486354d) | Recent |
| [G449 unit-distance graph](https://github.com/bprzybocki/G449) | Carnegie Mellon University · expMath | Verification script showing the 449-vertex unit-distance graph G449 has no proper 4-coloring, checked with an LSR proof. | Builds CaDiCaL, dsr-trim and lsr-check from source; no license reported by the API. | [2026-11-20](https://github.com/bprzybocki/G449/commit/125bfda97ed1d336f84694de04dedcfb349c5164) | Recent |

Activity checked 2026-12-12. Recent means a commit within 90 days. Quiet projects may be stable. Archived is GitHub’s flag. Untracked means we have no repository signal.

[All topics](../README.md)
