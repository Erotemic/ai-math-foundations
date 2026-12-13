# Lean results

When someone tells me they solved PutnamBench, my first questions are which version, how many attempts and how much compute per attempt? This page keeps those three things next to every number.

These are results from the linked papers, release posts and leaderboards. We haven’t rerun them. A pass@k attempt can involve many Lean calls, so equal k doesn’t imply equal compute; where a source states the maximum tokens per attempt, it’s in the table and on the token axis of the charts. The [Lean community leaderboard](https://lean-lang.org/eval/) also accepts checked submissions.

## Competition math

Olympiad, competition and textbook problems with fixed Lean statements: prove the theorem.

### miniF2F · test

244 olympiad and AMC/AIME-style problems, [Lean 4 port](https://github.com/yangky11/miniF2F-lean4). Rows are the systems’ own reports; frontier general models come from the paper that ran them. Sources fix a few statements differently (the DeepSeek-Prover-V1.5 port, the Kimina-corrected set, LongCat’s own fixes), so a point or two between systems is within that noise. The benchmark is close to saturated at high k.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Leanstral 1.5 | Open | 100 | — | — | — | Agent | 2026-12-12 | [Mistral AI blog](https://mistral.ai/news/leanstral-1-5) |
| Goedel-Architect (+ NL) (DeepSeek-V4-Flash; Gemini 3.1 Pro NL proofs) | Closed | 100 | 244/244 | — | — | Agent | 2026-12-12 | [Goedel-Architect](https://arxiv.org/abs/2606.06468) |
| Seed-Prover | Closed | 99.6 | — | — | — | Whole proof | 2026-12-12 | [Seed-Prover](https://arxiv.org/abs/2507.23726) |
| EasyProver (Fable-5) | Closed | 99.6 | — | 1 | — | Agent | 2026-12-12 | [Scaling Lean Theorem Proving for Real-Worl…](https://arxiv.org/abs/2610.38174) |
| Hilbert (Gemini 2.5 Pro) + Goedel-Prover-V2-32B | Closed | 99.2 | — | — | — | Informal + formal | 2026-12-12 | [Hilbert](https://arxiv.org/abs/2509.22819) |
| MechMath-Hard (Gemini 3.1 Pro) | Closed | 99.2 | 242/244 | — | — | Informal + formal | 2026-12-12 | [MechMath](https://arxiv.org/abs/2603.24465) |
| Goedel-Architect (DeepSeek-V4-Flash) | Open | 99.2 | 242/244 | 1 | — | Agent | 2026-12-12 | [Goedel-Architect](https://arxiv.org/abs/2606.06468) |
| Hilbert (Gemini 2.5 Pro) + DS Prover-V2-7B (non-CoT) | Closed | 98.4 | — | — | — | Informal + formal | 2026-12-12 | [Hilbert](https://arxiv.org/abs/2509.22819) |
| Qwen3.5-midtrain-9B (daVinci-Prover 9B) | Open | 97.1 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.5-midtrain-35B (daVinci-Prover 35B) | Closed | 97.1 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| DeepSeek-V4-Flash (tool-integrated reasoning) | Open | 97.1 | — | 32 | — | Agent | 2026-12-12 | [Goedel-Architect](https://arxiv.org/abs/2606.06468) |
| LongCat-Flash-Prover | Open | 97.1 | — | 72 | — | sketch + TIR + tree search | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Hilbert (Gemini 2.5 Flash) + DS Prover-V2-7B (non-CoT) | Closed | 96.7 | — | — | — | Informal + formal | 2026-12-12 | [Hilbert](https://arxiv.org/abs/2509.22819) |
| Delta Prover (Gemini 2.5 Pro 05-06) | Closed | 95.9 | — | — | — | Agent | 2026-12-12 | [Delta Prover](https://arxiv.org/abs/2507.15225) |
| DeepSeek-V4-Flash-0731 | Open | 95.9 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| LongCat-Flash-Prover | Open | 95.5 | — | 72 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| BFS-Prover-V2-32B w/ Planner (Gemini2.5-Pro) | Closed | 95.08 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) |
| Qwen3.5-35B-A3B-Midtrain + SFT (daVinci-Prover 35B) | Closed | 94.3 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| OProver-32B | Open | 93.3 | — | 32 | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Pythagoras-Prover-32B | Open | 93.03 | — | 2048 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover-4B model card](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) |
| Goedel-Prover-V2-32B | Open | 92.7 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Pythagoras-Prover-32B | Open | 92.62 | — | 1024 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover-4B model card](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) |
| Goedel-Prover-V2-32B | Open | 92.6 | — | 1024 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 92.4 | — | 512 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 92.3 | — | 256 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Kimina-Prover-72B w/ TTRL search | Open | 92.2 | — | — | — | Agent | 2026-12-12 | [Kimina-Prover release blog](https://huggingface.co/blog/AI-MO/kimina-prover) |
| Goedel-Prover-V2-32B | Open | 92.2 | — | 4096 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 92.2 | — | 8192 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 92 | — | 2048 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 91.9 | — | 128 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| OProver-8B | Open | 91.8 | — | 32 | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-32B | Open | 91.8 | — | 1024 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 91.6 | — | 512 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 91.4 | — | 64 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| DeepSeek-V4-Flash-0731 | Open | 91.3 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Goedel-Prover-V2-32B | Open | 91 | — | 256 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 90.5 | — | 128 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 90.4 | — | 32 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| LongCat-Flash-Prover | Open | 90.2 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Goedel-Prover-V2-8B | Open | 90.2 | — | 8192 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 89.8 | — | 64 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Pythagoras-Prover-32B | Open | 89.75 | — | 32 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover-4B model card](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) |
| Pythagoras-Prover-4B | Open | 89.75 | — | 2048 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover-4B model card](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) |
| Goedel-Prover-V2-8B | Open | 89.3 | — | 1024 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-8B | Open | 89.3 | — | 4096 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| DeepSeek-Prover-V2-671B | Open | 88.9 | 217/244 | 8192 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Goedel-Prover-V2-8B | Open | 88.5 | — | 512 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-8B | Open | 88.5 | — | 2048 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Pythagoras-Prover-4B | Open | 88.11 | — | 1024 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover-4B model card](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) |
| Goedel-Prover-V2-32B | Open | 88.1 | — | 32 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-8B | Open | 88 | — | 256 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| OProver-32B | Open | 87.9 | — | 32 | — | Whole proof | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-8B | Open | 87.9 | — | 1024 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B-RL | Open | 87.7 | — | 32 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Kimina-Prover-72B | Open | 87.7 | — | 1024 | — | Whole proof | 2026-12-12 | [Kimina-Prover release blog](https://huggingface.co/blog/AI-MO/kimina-prover) |
| OProver-32B | Open | 87.5 | — | — | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-8B | Open | 87.4 | — | 128 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-8B | Open | 87.4 | — | 512 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-8B | Open | 87 | — | 256 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| VERITAS (Claude Haiku 5.5) | Closed | 86.9 | 212/244 | — | — | Tree search | 2026-12-12 | [VERITAS](https://arxiv.org/abs/2606.19399) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + ensemble of Goedel-Prover-V2-8B and DeepSeek-Prover-V2-7B) | Open | 86.9 | — | — | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| Goedel-Prover-V2-8B | Open | 86.9 | — | 64 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-8B | Open | 86.7 | — | 32 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| DeepSeek-Prover-V2-671B | Open | 86.6 | — | 1024 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Goedel-Prover-V2-8B | Open | 86.5 | — | 128 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Prover Agent (Goedel-Prover-V2-8B) | Open | 86.2 | — | — | — | Agent | 2026-12-12 | [Reward-Oracle MCTS](https://arxiv.org/abs/2608.28639) |
| GDEPO-Prover-8B (Goedel-Prover-V2-8B trained with GDEPO) | Closed | 86.2 | — | — | — | Whole proof | 2026-12-12 | [GDEPO paper v4](https://arxiv.org/abs/2601.06795) |
| OProver-8B | Open | 86.2 | — | 32 | — | Whole proof | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| BFS-Prover-V2-32B | Open | 86.1 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) |
| Reward-Oracle MCTS agent (generator Goedel-Prover-V2-8B, decomposer Goedel-Prover-V2-8B, critic DeepSeek-Prover-V2-7B) | Open | 86.1 | — | — | 16384 | Tree search | 2026-12-12 | [Reward-Oracle MCTS](https://arxiv.org/abs/2608.28639) |
| Goedel-Prover-V2-8B | Open | 86.1 | — | 64 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Pythagoras-Prover-4B | Open | 86.07 | — | 32 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover-4B model card](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) |
| Claude Haiku 5.5 (COPRA-style, VERITAS re-implementation) | Closed | 85.7 | 209/244 | — | — | Tree search | 2026-12-12 | [VERITAS](https://arxiv.org/abs/2606.19399) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + Goedel-Prover-V2-8B) | Open | 85.7 | — | — | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + ensemble of Goedel-Prover-V2-8B and DeepSeek-Prover-V2-7B) | Open | 85.7 | — | 50 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| Goedel-Prover-V2-32B-SFT + 18K Lean agentic SFT | Closed | 85.25 | — | 32 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Goedel-Prover-V2-8B | Open | 84.6 | — | 32 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| LongCat-Flash-Prover | Open | 84.4 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + Goedel-Prover-V2-8B) | Open | 84.4 | — | 50 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| Goedel-Prover-V2-32B-RL | Open | 84.02 | — | 8 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Goedel-Prover-V2-32B-SFT | Closed | 84.02 | — | 32 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Goedel-Prover-V2-32B-RL + 18K Lean agentic SFT | Closed | 84.02 | — | 32 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Claude Haiku 5.5 (Reflexion-style, VERITAS re-implementation) | Closed | 84 | 205/244 | — | — | Whole proof + self-correction | 2026-12-12 | [VERITAS](https://arxiv.org/abs/2606.19399) |
| Kimina-Prover-72B | Open | 84 | — | 32 | — | Whole proof | 2026-12-12 | [Kimina-Prover release blog](https://huggingface.co/blog/AI-MO/kimina-prover) |
| Reward-Oracle MCTS agent (generator Goedel-Prover-V2-8B, decomposer DeepSeek-Prover-V2-7B, critic Goedel-Prover-V2-8B) | Open | 83.8 | — | — | 16384 | Tree search | 2026-12-12 | [Reward-Oracle MCTS](https://arxiv.org/abs/2608.28639) |
| VERITAS (GPT-6 Luna) | Closed | 82.8 | 202/244 | — | — | Tree search | 2026-12-12 | [VERITAS](https://arxiv.org/abs/2606.19399) |
| BFS+CG decomposition search (Goedel-Prover-V2-8B in all roles) | Open | 82.7 | — | — | 16384 | Informal + formal | 2026-12-12 | [Reward-Oracle MCTS](https://arxiv.org/abs/2608.28639) |
| BFS-Prover-V2-7B | Open | 82.4 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) |
| DeepSeek-Prover-V2-671B | Open | 82.4 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + DeepSeek-Prover-V2-7B) | Open | 82 | — | — | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| DeepSeek-Prover-V2-7B | Open | 82 | — | 8192 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Preview-72B | Closed | 80.74 | — | 8192 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| Goedel-Prover-V2-32B-SFT | Closed | 80.33 | — | 8 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| GAR on Goedel-Prover-V2-8B | Open | 80.33 | — | 32 | — | Whole proof | 2026-12-12 | [GAR](https://arxiv.org/abs/2510.11769) |
| Goedel-Prover-V2-32B-SFT + 18K Lean agentic SFT | Closed | 79.92 | — | 8 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Goedel-Prover-V2-32B-RL + 18K Lean agentic SFT | Closed | 79.92 | — | 8 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Reaper-1 (1.7B) | Open | 79.9 | 195/244 | 32 | — | Tree search | 2026-12-12 | [Reap](https://arxiv.org/abs/2611.02678) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + DeepSeek-Prover-V2-7B) | Open | 79.9 | — | 50 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| DeepSeek-Prover-V2-7B | Open | 79.9 | — | 1024 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-8B | Open | 78.3 | — | 32 | — | Whole proof | 2026-12-12 | [Kimina-Prover release blog](https://huggingface.co/blog/AI-MO/kimina-prover) |
| DeepSeek-Prover-V2-671B | Open | 78.3 | — | 8192 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Reaper-1 (1.7B) | Open | 78.28 | 191/244 | 8 | — | Tree search | 2026-12-12 | [Reap](https://arxiv.org/abs/2611.02678) |
| Leanabell-Prover-V2-DS | Open | 78.2 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| DeepSeek-V3.2 | Open | 77.9 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Kimina-Prover-Preview-72B | Closed | 77.87 | — | 1024 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| Kimina-Prover-Distill-8B | Open | 77.86 | — | 32 | — | Whole proof | 2026-12-12 | [Hugging Face model card project-numina/Kim…](https://huggingface.co/project-numina/Kimina-Prover-Distill-8B) |
| DeepSeek-Prover-V2-671B | Open | 76.7 | — | 1024 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-RL-1.7B | Open | 76.63 | — | 32 | — | Whole proof | 2026-12-12 | [Hugging Face model card project-numina/Kim…](https://huggingface.co/project-numina/Kimina-Prover-RL-1.7B) |
| Kimi-K2.5 | Open | 76.6 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| DeepSeek-Prover-V2-7B | Open | 75.6 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Distill-1.7B | Open | 75.41 | — | 32 | — | Whole proof | 2026-12-12 | [Kimina-Prover-RL blog](https://huggingface.co/blog/AI-MO/kimina-prover-rl) |
| Leanabell-Prover-V2-DS | Open | 75.4 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| DeepSeek-Prover-V2-7B | Open | 75 | — | 8192 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| GAR on DeepSeek-Prover-V2-7B | Open | 74.18 | — | 32 | — | Whole proof | 2026-12-12 | [GAR](https://arxiv.org/abs/2510.11769) |
| DeepSeek-Prover-V2-671B | Open | 73.8 | — | 32 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-7B | Open | 73.2 | — | 1024 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| BFS-Prover-V1-7B | Open | 72.95 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover](https://arxiv.org/abs/2502.03438) |
| Kimina-Prover-RL-0.6B | Open | 71.3 | — | 32 | — | Whole proof | 2026-12-12 | [Hugging Face model card project-numina/Kim…](https://huggingface.co/project-numina/Kimina-Prover-RL-0.6B) |
| BFS-Prover-V1-7B | Open | 70.83 | — | 2048 | — | Tree search | 2026-12-12 | [BFS-Prover](https://arxiv.org/abs/2502.03438) |
| Kimina-Prover-Preview-Distill-7B | Open | 70.8 | — | 1024 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| Leanabell-Prover-V2-KM | Open | 70.4 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| StepFun-Prover-Preview-32B | Open | 70 | — | 1 | 20480 | Agent | 2026-12-12 | [StepFun-Prover Preview](https://arxiv.org/abs/2507.20199) |
| StepFun-Prover-Preview-32B | Open | 69.9 | — | 1 | 16384 | Agent | 2026-12-12 | [StepFun-Prover Preview](https://arxiv.org/abs/2507.20199) |
| PhysProver (DeepSeek-Prover-V2-7B + GRPO on PhysLeanData) | Open | 69.7 | 170/244 | 16 | — | Whole proof | 2026-12-12 | [PhysProver](https://arxiv.org/abs/2601.15737) |
| StepFun-Prover-Preview-32B | Open | 68.9 | — | 1 | 12288 | Agent | 2026-12-12 | [StepFun-Prover Preview](https://arxiv.org/abs/2507.20199) |
| Kimina-Prover-Preview-72B | Closed | 68.85 | — | 32 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| Kimina-Prover-Distill-0.6B | Open | 68.85 | — | 32 | — | Whole proof | 2026-12-12 | [Hugging Face model card project-numina/Kim…](https://huggingface.co/project-numina/Kimina-Prover-Distill-0.6B) |
| HunyuanProver v16 (7B) | Closed | 68.4 | — | 600 | — | Tree search | 2026-12-12 | [HunyuanProver](https://arxiv.org/abs/2412.20735) |
| DeepSeek-Prover-V2-7B | Open | 68 | — | 32 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| STP (DeepSeek-Prover-V1.5-SFT base, 7B) | Open | 67.6 | — | 25600 | 1024 | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| StepFun-Prover-Preview-32B | Open | 66.5 | — | 1 | 8192 | Agent | 2026-12-12 | [StepFun-Prover Preview](https://arxiv.org/abs/2507.20199) |
| StepFun-Prover-Preview-7B | Open | 66 | — | 1 | 20480 | Agent | 2026-12-12 | [StepFun-Prover Preview](https://arxiv.org/abs/2507.20199) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 65.9 | — | 256 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (CG) | Open | 65.6 | — | 256 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| Kimina-Prover-Preview-72B | Closed | 65.16 | — | 8 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| STP (DeepSeek-Prover-V1.5-SFT base, 7B) | Open | 65 | — | 3200 | 1024 | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| BFS-Prover-V1-7B | Open | 64.98 | — | 64 | — | Tree search | 2026-12-12 | [BFS-Prover](https://arxiv.org/abs/2502.03438) |
| Leanabell-Prover-V2-KM | Open | 64.7 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Goedel-Prover-SFT | Open | 64.7 | — | 25600 | — | Whole proof | 2026-12-12 | [Goedel-Prover](https://arxiv.org/abs/2502.07640) |
| Goedel-Prover-DPO | Open | 64.6 | — | 3200 | — | Whole proof | 2026-12-12 | [Goedel-Prover](https://arxiv.org/abs/2502.07640) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + Goedel-Prover-V2-8B) | Open | 64.3 | — | 1 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + ensemble of Goedel-Prover-V2-8B and DeepSeek-Prover-V2-7B) | Open | 64.3 | — | 1 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| InternLM2.5-StepProver-7B (CG) | Open | 64.3 | — | 64 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| Kimina-Prover-72B | Open | 63.9 | — | 1 | — | Whole proof | 2026-12-12 | [Kimina-Prover release blog](https://huggingface.co/blog/AI-MO/kimina-prover) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 63.8 | — | 64 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| DeepSeek-Prover-V1.5-RL + RMaxTS | Open | 63.5 | — | 204800 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Pythagoras-Prover-Diffusion-4B | Open | 63.25 | — | 32 | — | Whole proof | 2026-12-12 | [Pythagoras-Prover](https://arxiv.org/abs/2606.12594) |
| Kimina-Prover-Preview-Distill-7B | Open | 63.1 | — | 32 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| Goedel-Prover-SFT | Open | 62.7 | — | 3200 | — | Whole proof | 2026-12-12 | [Goedel-Prover](https://arxiv.org/abs/2502.07640) |
| DeepSeek-Prover-V1.5-RL + RMaxTS | Open | 62.7 | — | 102400 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 62.5 | — | 16 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| DeepSeek-Prover-V2-671B | Open | 61.9 | — | 1 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Preview-Distill-1.5B | Open | 61.9 | — | 1024 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| InternLM2.5-StepProver-7B (CG) | Open | 61.7 | — | 16 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + DeepSeek-Prover-V2-7B) | Open | 61.5 | — | 1 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| STP (DeepSeek-Prover-V1.5-SFT base, 7B) | Open | 61.2 | — | 128 | 1024 | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| Kimina-Prover-8B | Open | 61.1 | — | 1 | — | Whole proof | 2026-12-12 | [Kimina-Prover release blog](https://huggingface.co/blog/AI-MO/kimina-prover) |
| Leanabell-Prover-GD-RL | Open | 61.1 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| Leanabell-Prover-GD-RL | Open | 60.7 | — | 64 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| Goedel-Prover-DPO | Open | 60.3 | — | 32 | — | Whole proof | 2026-12-12 | [Goedel-Prover](https://arxiv.org/abs/2502.07640) |
| DeepSeek-Prover-V1.5-RL | Open | 60.2 | — | 102400 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| DeepSeek-Prover-V1.5-SFT + RMaxTS | Open | 60.2 | — | 204800 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Leanabell-Prover-GD-RL | Open | 59.8 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| DeepSeek-Prover-V1.5-RL + RMaxTS | Open | 59.6 | — | 25600 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| InternLM2.5-StepProver | Open | 59.59 | — | 1 | — | Tree search | 2026-12-12 | [Segment-Level Learning](https://arxiv.org/abs/2605.11905) |
| DeepSeek-Prover-V2-671B | Open | 59.5 | — | 1 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Leanabell-Prover-GD-SFT | Open | 59.4 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| InternLM2.5-StepProver-7B (BF) | Open | 59.4 | — | 256 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF) | Open | 59.2 | — | 64 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| STP-Lean + Process-Verified RL (tactic-level reward GRPO) | Closed | 59.2 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Leanabell-Prover-GD-SFT | Open | 59 | — | 64 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| Leanabell-Prover-DS-RL | Open | 59 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| DeepSeek-Prover-V1.5-SFT + RMaxTS | Open | 59 | — | 102400 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| DeepSeek-Prover-V2-7B | Open | 58.6 | — | 1 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 58.5 | — | 4 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| DeepSeek-Prover-V1.5-RL | Open | 58.4 | — | 25600 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| StepFun-Prover-Preview-32B | Open | 58.3 | — | 1 | 4096 | Agent | 2026-12-12 | [StepFun-Prover Preview](https://arxiv.org/abs/2507.20199) |
| Leanabell-Prover-GD-SFT | Open | 58.2 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| DeepSeek-Prover-V1.5 + STP + Process-Verified RL (tactic-level reward GRPO) | Closed | 57.8 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Goedel-Prover-SFT | Open | 57.6 | — | 32 | — | Whole proof | 2026-12-12 | [Goedel-Prover](https://arxiv.org/abs/2502.07640) |
| TreeThink RF-MCTS (DeepSeek-Prover-V2-7B policy) | Open | 57.4 | — | 1 | — | Tree search | 2026-12-12 | [TreeThink](https://arxiv.org/abs/2607.11258) |
| Leanabell-Prover-DS-RL | Open | 57.4 | — | 64 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| InternLM2.5-StepProver-7B (BF) | Open | 57.3 | — | 16 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| STP-Lean + Process-Verified RL (tactic-level reward GRPO) | Closed | 57.1 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| STP-Lean | Open | 56.7 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Leanabell-Prover-DS-RL | Open | 56.6 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover](https://arxiv.org/abs/2504.06122) |
| DeepSeek-Prover-V1.5 + STP + Process-Verified RL (tactic-level reward GRPO) | Closed | 56.3 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| DeepSeek-Prover-V1.5-SFT + RMaxTS | Open | 56.3 | — | 25600 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Kimina-Prover-Preview-Distill-1.5B | Open | 56.2 | — | 32 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| InternLM2.5-StepProver-7B (CG) | Open | 56.1 | — | 4 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| STP-Lean | Open | 55.9 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| DeepSeek-Prover-V2-7B | Open | 55.5 | — | 1 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V1.5-RL + RMaxTS | Open | 55 | — | 3200 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| TreeThink BFTS (DeepSeek-Prover-V2-7B policy) | Open | 54.9 | — | 1 | — | Tree search | 2026-12-12 | [TreeThink](https://arxiv.org/abs/2607.11258) |
| DeepSeek-Prover-V1.5-RL | Open | 54.9 | — | 3200 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| DeepSeek-Prover-V1.5-SFT + RMaxTS | Open | 53.5 | — | 3200 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Kimina-Prover-Preview-72B | Closed | 52.94 | — | 1 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| InternLM2.5-StepProver-7B (BF) | Open | 52.6 | — | 4 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| Kimina-Prover-Preview-Distill-7B | Open | 52.5 | — | 1 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |
| DeepSeek-Prover-V1.5-RL | Open | 51.6 | — | 128 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| NanoProof (1B) | Closed | 50.8 | — | 16 | — | Tree search | 2026-12-12 | [NanoProof](https://arxiv.org/abs/2610.11605) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 50.7 | — | 2 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| DeepSeek-Prover-V1.5-RL | Open | 50.7 | — | 64 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| ViaLean (model-free symbolic search) | Closed | 50 | 122/244 | 1 | — | symbolic search (persistent proof-state graph, no language m | 2026-12-12 | [ViaLean](https://arxiv.org/abs/2610.04275) |
| DeepSeek-Prover-V1.5-RL | Open | 50 | — | 32 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Diffusion-Proof (dLLM-Prover-7B + dLLM-Corrector-7B) | Closed | 50 | — | 32 | — | Whole proof | 2026-12-12 | [Diffusion-Proof](https://arxiv.org/abs/2606.19315) |
| Gemini 2.5 Pro 05-06 | Closed | 49.1 | — | 16384 | — | Whole proof | 2026-12-12 | [Delta Prover](https://arxiv.org/abs/2507.15225) |
| Diffusion-Proof prover only (dLLM-Prover-7B, no corrector) | Closed | 48.36 | — | 32 | — | Whole proof | 2026-12-12 | [Diffusion-Proof](https://arxiv.org/abs/2606.19315) |
| InternLM2.5-StepProver-7B (BF) | Open | 47.3 | — | 1 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (CG) | Open | 43 | — | 1 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| Kimina-Prover-Preview-Distill-1.5B | Open | 42.6 | — | 1 | — | Whole proof | 2026-12-12 | [Kimina-Prover Preview](https://arxiv.org/abs/2504.11354) |

### miniF2F · valid

The 244-problem validation split of the same Lean 4 port. Fewer systems report it.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Leanstral 1.5 | Open | 100 | — | — | — | Agent | 2026-12-12 | [Mistral AI blog](https://mistral.ai/news/leanstral-1-5) |
| Seed-Prover (medium setting, heavy setting on the last problem) | Closed | 100 | — | — | — | Whole proof | 2026-12-12 | [Seed-Prover](https://arxiv.org/abs/2507.23726) |
| Seed-Prover | Closed | 99.6 | — | — | — | Whole proof | 2026-12-12 | [Seed-Prover](https://arxiv.org/abs/2507.23726) |
| BFS-Prover-V2-32B w/ Planner (Gemini2.5-Pro) | Closed | 95.49 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) |
| DeepSeek-Prover-V2-671B | Open | 90.6 | 221/244 | — | — | Whole proof + subgoal curriculum | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| BFS-Prover-V2-32B | Open | 85.5 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) |
| DeepSeek-Prover-V2-7B | Open | 79.4 | — | 32 | — | Whole proof | 2026-12-12 | [miniF2F-Lean Revisited](https://arxiv.org/abs/2511.03108) |
| Kimina-Prover-Preview-Distill-7B | Open | 73 | — | 32 | — | Whole proof | 2026-12-12 | [miniF2F-Lean Revisited](https://arxiv.org/abs/2511.03108) |
| Qwen3.5-4B LoRA prover + 2B value model, arm F16 (GRPO, progress-fraction reward) | Open | 71.31 | 174/244 | 1 | — | Tree search | 2026-12-12 | [Training a 4B Lean Prover](https://arxiv.org/abs/2612.08936) |
| Qwen3.5-4B LoRA prover + 2B value model, arm C16 (expert iteration) | Open | 70.49 | 172/244 | 1 | — | Tree search | 2026-12-12 | [Training a 4B Lean Prover](https://arxiv.org/abs/2612.08936) |
| Qwen3.5-4B LoRA prover + 2B value model, arm D16 (GRPO step + expert iteration) | Open | 70.49 | 172/244 | 1 | — | Tree search | 2026-12-12 | [Training a 4B Lean Prover](https://arxiv.org/abs/2612.08936) |
| Qwen3.5-4B LoRA prover + 2B value model, v35 (first RL run, final) | Open | 69.67 | 170/244 | 1 | — | Tree search | 2026-12-12 | [Training a 4B Lean Prover](https://arxiv.org/abs/2612.08936) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 69.6 | — | 256 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| Goedel-Prover-SFT | Open | 68.9 | — | 32 | — | Whole proof | 2026-12-12 | [miniF2F-Lean Revisited](https://arxiv.org/abs/2511.03108) |
| InternLM2.5-StepProver-7B (CG) | Open | 68.4 | — | 256 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 68 | — | 64 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (CG) | Open | 67.7 | — | 64 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 65.8 | — | 16 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF) | Open | 65.1 | — | 256 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF) | Open | 64.6 | — | 64 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (CG) | Open | 64.5 | — | 16 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| DeepSeek-Prover-V1.5-RL | Open | 63.9 | — | 32 | — | Whole proof | 2026-12-12 | [miniF2F-Lean Revisited](https://arxiv.org/abs/2511.03108) |
| InternLM2.5-StepProver-7B (BF) | Open | 63.7 | — | 16 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 61.4 | — | 4 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF) | Open | 61.3 | — | 4 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF+CG) | Open | 56 | — | 2 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (CG) | Open | 55.9 | — | 4 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (BF) | Open | 55.4 | — | 1 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |
| InternLM2.5-StepProver-7B (CG) | Open | 49.4 | — | 1 | — | Tree search | 2026-12-12 | [InternLM2.5-StepProver](https://arxiv.org/abs/2410.15700) |

### ProofNet · test

Undergraduate textbook statements (analysis, algebra, topology) from [ProofNet](https://github.com/zhangir-azerbayev/ProofNet), Lean 4 versions. Most rows use the 186-problem test split; check the source for the port.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V4-Flash-0731 | Open | 56.5 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.5-35B-A3B-Midtrain + SFT (daVinci-Prover 35B) | Closed | 53.8 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.5-9B-Midtrain + SFT (daVinci-Prover 9B) | Open | 52.7 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| LongCat-Flash-Prover | Open | 52.2 | — | 68 | — | sketch + TIR + tree search | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| LongCat-Flash-Prover | Open | 51.1 | — | 68 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| BFS-Prover-V2-32B | Open | 41.4 | — | — | — | Tree search | 2026-12-12 | [BFS-Prover-V2](https://arxiv.org/abs/2509.06493) |
| DeepSeek-Prover-V2-671B | Open | 37.1 | — | 1024 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| LongCat-Flash-Prover | Open | 36.1 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Claude-Opus-4.5 | Closed | 35 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Reaper-1 (1.7B) | Open | 33.9 | — | 32 | — | Tree search | 2026-12-12 | [Reap](https://arxiv.org/abs/2611.02678) |
| DeepSeek-Prover-V2-671B | Open | 33.6 | — | 128 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| OProver-32B | Open | 33.2 | — | 32 | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| OProver-8B | Open | 31.9 | — | 32 | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| DeepSeek-Prover-V2-671B | Open | 31.2 | — | 1024 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-671B | Open | 30.5 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-7B | Open | 29.6 | — | 1024 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Goedel-Prover-V2-32B-SFT + 18K Lean agentic SFT | Closed | 27.96 | — | 32 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| DeepSeek-Prover-V2-671B | Open | 27.2 | — | 128 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| STP (DeepSeek-Prover-V1.5-SFT base, 7B) | Open | 26.9 | — | 25600 | 1024 | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| Goedel-Prover-V2-32B-RL + 18K Lean agentic SFT | Closed | 26.88 | — | 32 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| GAR on DeepSeek-Prover-V2-7B | Open | 25.81 | — | 32 | — | Whole proof | 2026-12-12 | [GAR](https://arxiv.org/abs/2510.11769) |
| DeepSeek-Prover-V1.5-SFT + RMaxTS | Open | 25.8 | — | 25600 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| OProver-32B | Open | 25.6 | — | — | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| DeepSeek-Prover-V2-7B | Open | 25.4 | — | 128 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V1.5-RL + RMaxTS | Open | 25.3 | — | 25600 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Leanabell-Prover-V2-DS | Open | 25.2 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Goedel-Prover-V2-32B-SFT + 18K Lean agentic SFT | Closed | 24.73 | — | 8 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| OProver-32B | Open | 24.7 | — | 32 | — | Whole proof | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| DeepSeek-Prover-V2-7B | Open | 24.7 | — | 1024 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| STP (DeepSeek-Prover-V1.5-SFT base, 7B) | Open | 23.9 | — | 3200 | 1024 | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| DeepSeek-Prover-V2-671B | Open | 23.8 | — | 32 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Leanabell-Prover-V2-DS | Open | 23.7 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| DeepSeek-Prover-V1.5-SFT | Open | 23.7 | — | 25600 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| DeepSeek-Prover-V2-7B | Open | 23.1 | — | 128 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-7B | Open | 23 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Goedel-Prover-V2-32B-RL | Open | 22.58 | — | 32 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| OProver-8B | Open | 22.4 | — | 32 | — | Whole proof | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-32B | Open | 22 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Gemini-3 Pro | Closed | 22 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| DeepSeek-Prover-V2-7B | Open | 21.6 | — | 32 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V1.5-SFT + RMaxTS | Open | 21.6 | — | 3200 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Goedel-Prover-V2-32B-RL + 18K Lean agentic SFT | Closed | 21.51 | — | 8 | — | Agent | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| Goedel-Prover-V2-32B-SFT | Closed | 21.51 | — | 32 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| DeepSeek-Prover-V1.5-RL + RMaxTS | Open | 21.5 | — | 3200 | 2048 | Tree search | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| DeepSeek-Prover-V1.5-SFT | Open | 21 | — | 3200 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| LongCat-Flash-Prover | Open | 19.9 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| STP (DeepSeek-Prover-V1.5-SFT base, 7B) | Open | 19.5 | — | 128 | 1024 | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| STP-Lean | Open | 19.1 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| STP-Lean + Process-Verified RL (tactic-level reward GRPO) | Closed | 19 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| STP-Lean + Process-Verified RL (tactic-level reward GRPO) | Closed | 18.6 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| DeepSeek-Prover-V1.5 + STP + Process-Verified RL (tactic-level reward GRPO) | Closed | 18.5 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Leanabell-Prover-V2-KM | Open | 18.2 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Goedel-Prover-V2-32B-SFT | Closed | 17.74 | — | 8 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| DeepSeek-Prover-V1.5 + STP + Process-Verified RL (tactic-level reward GRPO) | Closed | 17.6 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| STP-Lean | Open | 17.2 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Goedel-Prover-SFT | Open | 16.7 | — | 64 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Goedel-Prover-V2-32B-RL | Open | 16.67 | — | 8 | — | Whole proof | 2026-12-12 | [Awakening the Sleeping Agent](https://arxiv.org/abs/2604.08388) |
| DeepSeek-Prover-V1.5-SFT | Open | 15.9 | — | 128 | 2048 | Whole proof | 2026-12-12 | [DeepSeek-Prover-V1.5](https://arxiv.org/abs/2408.08152) |
| Goedel-Prover-SFT | Open | 15.6 | — | 32 | 1024 | Whole proof | 2026-12-12 | [Process-Verified RL](https://arxiv.org/abs/2606.20068) |
| Leanabell-Prover-V2-KM | Open | 13.4 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Kimina-Prover-Preview-Distill-7B | Open | 11.8 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Kimina-Prover-Preview-Distill-7B | Open | 10.3 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Diffusion-Proof (dLLM-Prover-7B + dLLM-Corrector-7B) | Closed | 7.53 | — | 32 | — | Whole proof | 2026-12-12 | [Diffusion-Proof](https://arxiv.org/abs/2606.19315) |

### PutnamBench

Putnam competition problems, [Lean 4 track](https://github.com/trishullab/PutnamBench), with the answer given in the statement. The set grew from 640 to 672 problems over 2024–2026, so every row shows the total it was measured on, and the official leaderboard rows are kept next to the systems’ own reports.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Humanfia / Humanize (GPT-5.6 Sol, xhigh) | Closed | 100 | 672/672 | — | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Aleph Prover (final, escalating budgets) | Closed | 100 | 672/672 | — | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Ensemble Prover (Claude Code, Codex, APIs) | Closed | 100 | 672/672 | — | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| NEAR AI agent (DeepSeek V4 Flash + V4 Pro) | Open | 100 | 672/672 | — | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Forall-Lean-Agent (Claude Opus 5, xhigh) | Closed | 100 | 672/672 | — | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| h1 (GPT-5.5), + 8 attempts on the last two | Closed | 100 | 672/672 | — | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Eureka (DeepSeek-V4.1-Flash) | Open | 99.7 | 670/672 | — | — | Agent | 2026-12-12 | [Eureka: Lean Proofs as a Public Research S…](https://arxiv.org/abs/2611.41292) |
| h1 (GPT-5.5) | Closed | 99.7 | 670/672 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| h1 (Gemini 3.1 Pro) | Closed | 99.7 | — | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| EasyProver (Fable-5) | Closed | 99.6 | 669/672 | 1 | — | Agent | 2026-12-12 | [Scaling Lean Theorem Proving for Real-Worl…](https://arxiv.org/abs/2610.38174) |
| Maestro (Opus 5) | Closed | 99.55 | 669/672 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol) | Closed | 99.55 | 669/672 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Fable 5) | Closed | 99.4 | 668/672 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Aleph Prover ($1,400 limit, 3 runs) | Closed | 99.4 | 668/672 | 3 | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Claude Code (Opus 5, plain coding agent with Lean skills) | Closed | 99.26 | 667/672 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Goedel-Prover-V3 | Open | 98.96 | 665/672 | 4 | 2M | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Goedel-Prover-V3 (27B), first attempt only | Open | 98.51 | 662/672 | 1 | 2M | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Mistral Prover (DeepSeek V4 Pro + Leanstral) | Open | 97.92 | 658/672 | — | — | Informal + formal | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| DeepSeek-V4-Flash + NEAR AI | Open | 97.17 | 653/672 | 2 | — | Agent | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Goedel-Architect (Gemini 3.1 Pro Preview + DeepSeek V4 Pro) | Closed | 95.54 | 642/672 | — | — | Informal + formal | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| NEAR AI agent (DeepSeek V4 Flash 0731), first pass | Open | 95.09 | 639/672 | 1 | — | Agent | 2026-12-12 | [nearai/putnambench-deepseek README](https://github.com/nearai/putnambench-deepseek) |
| Aleph Prover ($400 limit, 2 runs) | Closed | 94.79 | 637/672 | 2 | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| DeepSeek-V4-Flash + h1 | Open | 88.99 | 598/672 | 1 | — | Agent | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Goedel-Architect (DeepSeek-V4-Flash, + NL guidance) | Open | 88.84 | 597/672 | 4 | — | Informal + formal | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| DeepSeek-V4-Flash + Goedel-Architect | Open | 88.84 | 597/672 | 4 | — | Informal + formal | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Seed-Prover 1.5 | Closed | 87.9 | 580/660 | — | — | Informal + formal | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| Leanstral 1.5 | Open | 87.5 | 588/672 | — | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Leanstral 1.5 | Open | 87.35 | 587/672 | 8 | — | Agent | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Leanstral 1.5 | Open | 87.35 | 587/672 | 8 | 4M | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| Leanstral 1.5 | Open | 85.27 | 573/672 | 8 | 2M | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| Aleph Prover ($100 per-problem limit) | Closed | 75.76 | 500/660 | 1 | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Goedel-Architect (DeepSeek-V4-Flash) | Open | 75.6 | 508/672 | 1 | — | formal (blueprint generation + refinement, no NL guidance) | 2026-12-12 | [Goedel-Architect](https://arxiv.org/abs/2606.06468) |
| Leanstral 1.5 | Open | 73.36 | 493/672 | 8 | 1M | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| Hilbert (Gemini 2.5 Pro + Goedel-Prover-V2-32B) | Closed | 70 | 462/660 | — | — | Informal + formal | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Leanstral 1.5 | Open | 58.93 | 396/672 | 8 | 500k | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| Hilbert (Gemini 2.5 Pro + Goedel-Prover-V2-32B) | Closed | 55.9 | — | 1 | — | Informal + formal | 2026-12-12 | [Hilbert](https://arxiv.org/abs/2509.22819) |
| AxProverBase (Claude Opus 4.5) | Closed | 54.7 | — | 1 | 4200k | Agent | 2026-12-12 | [A Minimal Agent for Automated Theorem Prov…](https://arxiv.org/abs/2602.24273) |
| Seed-Prover 1.5 (agentic prover only) | Closed | 54.39 | 359/660 | 8 | — | Agent | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| AxProverBase (Claude Opus 4.5) | Closed | 54.32 | 365/672 | 1 | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| LongCat-Flash-Prover (sketch-proof w/ TIR & tree search) | Open | 41.5 | — | 118 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Leanstral 1.5 | Open | 36.31 | 244/672 | 8 | 200k | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| LongCat-Flash-Prover (sketch-proof w/ TIR) | Open | 31.7 | — | 118 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Seed-Prover | Closed | 30.59 | 201/657 | — | — | Whole proof | 2026-12-12 | [Seed-Prover](https://arxiv.org/abs/2507.23726) |
| LongCat-Flash-Prover (sketch-proof w/ TIR) | Open | 28.9 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Leanstral 1.5 | Open | 18.75 | 126/672 | 8 | 100k | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| C2C-Goedel (Goedel-Expert, 32B) | Open | 16.67 | 110/660 | 256 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Ax-Prover (Claude Sonnet 4.5) | Closed | 14 | 92/660 | 1 | — | Agent | 2026-12-12 | [Ax-Prover paper v4](https://arxiv.org/abs/2510.12787v4) |
| Pythagoras-Prover-32B | Open | 13.84 | 93/672 | 2048 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover](https://arxiv.org/abs/2606.12594) |
| Hilbert (gpt-oss-120b + Goedel-Prover-V2-32B) | Open | 13.3 | 88/660 | — | — | Informal + formal | 2026-12-12 | [Hilbert](https://arxiv.org/abs/2509.22819) |
| Goedel-Prover-V2-32B | Open | 13.09 | 86/657 | 184 | 40k | Whole proof + self-correction | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| OProver-32B | Open | 11.3 | — | 32 | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| LongCat-Flash-Prover (whole-proof w/ TIR) | Open | 10.4 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| OProver-8B | Open | 9 | — | 32 | — | Agent | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-32B | Open | 8.85 | 57/644 | 32 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Pythagoras-Prover-32B | Open | 8.78 | 59/672 | 64 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover](https://arxiv.org/abs/2606.12594) |
| Spark-Prover-X1-7B | Closed | 8.36 | 55/658 | 512 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| Pythagoras-Prover-32B | Open | 7.14 | 48/672 | 32 | 30k | Whole proof | 2026-12-12 | [Pythagoras-Prover](https://arxiv.org/abs/2606.12594) |
| DeepSeek-Prover-V2-671B | Open | 7.14 | 47/658 | 1024 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Goedel-Prover-V2-32B | Open | 6.68 | 43/644 | 32 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Leanstral 1.5 | Open | 6.55 | 44/672 | 8 | 50k | Agent | 2026-12-12 | [Mistral AI](https://mistral.ai/news/leanstral-1-5/) |
| Spark-Prover-X1-7B | Closed | 6.08 | 40/658 | 256 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| DeepSeek-Prover-V2-671B | Open | 5.02 | 33/658 | 128 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| GPT-5 (ReAct, 10 turns) | Closed | 4.24 | 28/660 | 1 | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Spark-Prover-X1-7B | Closed | 4.1 | 27/658 | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| Bourbaki (7B) | Open | 3.95 | 26/658 | 512 | — | Tree search | 2026-12-12 | [Bourbaki](https://arxiv.org/abs/2507.02726) |
| DSP+ (ensemble of reasoning-model combinations) | Open | 3.88 | 25/644 | — | — | Informal + formal | 2026-12-12 | [DSP+](https://arxiv.org/abs/2506.11487) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + Goedel-Prover-V2-8B) | Open | 3.79 | 25/659 | 110 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| C2C-Kimina (Kimina-Expert, 8B) | Open | 3.79 | 25/660 | 256 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| DSP+ (QwQ-32B + DeepSeek-V3-0324 + BFS-Prover) | Open | 3.73 | 24/644 | 128 | — | Informal + formal | 2026-12-12 | [DSP+](https://arxiv.org/abs/2506.11487) |
| DeepSeek-Prover-V2-671B | Open | 3.34 | 22/658 | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Prover Agent (DeepSeek-R1-0528-Qwen3-8B + Goedel-Prover-V2-8B) | Open | 3.03 | 20/659 | 40 | — | Informal + formal | 2026-12-12 | [Prover Agent](https://arxiv.org/abs/2506.19923) |
| DeepSeek-Prover-V2-671B (non-CoT) | Open | 2.28 | 15/658 | 1024 | — | Whole proof, non-CoT | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-7B | Open | 1.67 | 11/658 | 1024 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Preview-Distill-7B | Open | 1.52 | 10/657 | 192 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| STP (Self-play Theorem Prover, 7B) | Open | 1.24 | 8/644 | 3200 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| STP (Self-play Theorem Prover, 7B) | Open | 1.09 | 7/644 | 128 | — | Whole proof | 2026-12-12 | [STP](https://arxiv.org/abs/2502.00212) |
| Goedel-Prover-SFT (7B) | Open | 1.09 | 7/644 | 512 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| ABEL (7B) | Closed | 1.09 | 7/640 | 596 | — | Tree search | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| InternLM2.5-StepProver (7B) | Open | 0.94 | 6/640 | — | — | Tree search | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| InternLM-Math 7B | Open | 0.62 | 4/640 | 4096 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Gemini 2.5 Pro (exp-03-25) | Closed | 0.47 | 3/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| o4-mini (high) | Closed | 0.31 | 2/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| COPRA (GPT-4o) | Closed | 0.16 | 1/640 | 1 | — | Agent | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| DeepSeek-R1 | Open | 0.16 | 1/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Gemini 2.0 Flash Thinking (1-21) | Closed | 0.16 | 1/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| GPT-4o | Closed | 0.16 | 1/640 | 10 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| ReProver w/ retrieval | Open | 0 | 0/640 | 1 | — | Tree search | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| o3-mini | Closed | 0 | 0/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Claude 3.7 Sonnet | Closed | 0 | 0/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| DeepSeek-V3-0324 | Open | 0 | 0/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |
| Grok-3-mini | Closed | 0 | 0/644 | 1 | — | Whole proof | 2026-12-12 | [PutnamBench leaderboard](https://trishullab.github.io/PutnamBench/leaderboard.html) |

### MathOlympiadBench

360 olympiad problems in Lean 4, first released with Goedel-Prover-V2.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-V4-Flash-0731 (daVinci-Prover harness) | Open | 52.2 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| LongCat-Flash-Prover (sketch-proof mode w/ TIR & Tree Search) | Open | 46.7 | — | 180 | — | Tree search | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| LongCat-Flash-Prover (sketch-proof mode w/ TIR) | Open | 42.5 | — | 180 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Qwen3.5-35B-Midtrain + SFT | Closed | 36.1 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.5-35B-Base + SFT | Closed | 35.8 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| LongCat-Flash-Prover (sketch-proof mode w/ TIR) | Open | 35.8 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Goedel Value (Goedel-Prover-V2-32B after compiler-feedback expert iteration, value-guided tree search) | Closed | 34.44 | — | 64 | — | Tree search | 2026-12-12 | [Compile to Compress](https://arxiv.org/abs/2604.18587) |
| Goedel Random (Goedel-Prover-V2-32B after compiler-feedback expert iteration, random tree search) | Closed | 30.28 | — | 64 | — | Tree search | 2026-12-12 | [Compile to Compress](https://arxiv.org/abs/2604.18587) |
| LongCat-Flash-Prover (whole-proof mode w/ TIR) | Open | 27.5 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| OProver-32B | Open | 22.8 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| OProver-8B | Open | 21.7 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-32B | Open | 20.28 | 73/360 | 32 | 40k | Whole proof + self-correction | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| GDEPO-Prover-8B (Goedel-Prover-V2-8B trained with GDEPO) | Closed | 18.06 | 65/360 | — | — | Whole proof | 2026-12-12 | [GDEPO](https://arxiv.org/abs/2601.06795) |
| LongCat-Flash-Prover (whole-proof mode) | Open | 16.9 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| Goedel-Prover-V2-32B | Open | 16.67 | 60/360 | 32 | 30k | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Goedel-Prover-V2-32B | Open | 16 | — | 32 | — | Whole proof | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| Goedel-Prover-V2-32B | Open | 14.72 | — | 64 | — | Whole proof | 2026-12-12 | [Compile to Compress](https://arxiv.org/abs/2604.18587) |
| DeepSeek-Prover-V2-671B | Open | 13.89 | 50/360 | 32 | — | Whole proof | 2026-12-12 | [Goedel-Prover-V2](https://arxiv.org/abs/2508.03613) |
| Spark-Prover-X1-7B | Closed | 11.1 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| Goedel-Prover-V2-8B | Open | 10.8 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| DeepSeek-Prover-V2-7B | Open | 8.9 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| Kimina-Prover-Distill-8B | Open | 8.1 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |

### FormalMATH · Lite

The 425-problem Lite subset of [FormalMATH](https://github.com/Sphere-AI-Lab/FormalMATH-Bench) (high school olympiad to undergraduate). Most rows are the FormalMATH authors’ own runs of each prover.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeepSeek-Prover-V2-671B | Open | 61.88 | — | 3200 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Spark-Prover-X1-7B | Closed | 59.8 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| EvolProver-7B | Closed | 57.41 | — | 3200 | — | Whole proof | 2026-12-12 | [FormalMATH-Bench GitHub README](https://github.com/Sphere-AI-Lab/FormalMATH-Bench) |
| DeepSeek-Prover-V2-671B | Open | 56 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Distill-8B | Open | 55.5 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| Goedel-Prover-V2-8B | Open | 55.3 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| DeepSeek-Prover-V2-7B | Open | 55.06 | — | 3200 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Ensemble of STP, Goedel-Prover, DeepSeek-V1.5-SFT, DeepSeek-V1.5-RL | Open | 54.11 | — | 12800 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| EvolProver-7B | Closed | 53.86 | — | 32 | — | Whole proof | 2026-12-12 | [EvolProver](https://arxiv.org/abs/2510.00732) |
| STP | Open | 53.17 | — | 3200 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| STP | Open | 52.6 | — | 2048 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| STP | Open | 52.03 | — | 1024 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V2-7B | Open | 51.76 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| STP | Open | 51.45 | — | 512 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| STP | Open | 50.35 | — | 128 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL | Open | 50.35 | — | 3200 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL | Open | 50.08 | — | 2048 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL | Open | 49.68 | — | 1024 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Goedel-Prover-SFT | Open | 49.41 | — | 3200 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL | Open | 49.27 | — | 512 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Goedel-Prover-SFT | Open | 49.2 | — | 2048 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Goedel-Prover-SFT | Open | 49.04 | — | 1024 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Kimina-Prover-Preview-Distill-7B | Open | 48.94 | — | 32 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL | Open | 48.75 | — | 128 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Goedel-Prover-SFT | Open | 48.68 | — | 512 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| STP | Open | 48.59 | — | 32 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Goedel-Prover-SFT | Open | 48.02 | — | 128 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL | Open | 47.98 | — | 32 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-SFT | Open | 46.82 | — | 3200 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| Goedel-Prover-SFT | Open | 46.7 | — | 32 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-SFT | Open | 46.12 | — | 2048 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| BFS-Prover-7B | Open | 45.88 | — | 32 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-SFT | Open | 45.08 | — | 1024 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| EvolProver-Base-7B | Closed | 44.71 | — | 32 | — | Whole proof | 2026-12-12 | [EvolProver](https://arxiv.org/abs/2510.00732) |
| DeepSeek-Prover-V1.5-SFT | Open | 44.17 | — | 512 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-SFT | Open | 42.11 | — | 128 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| BFS-Prover-7B | Open | 41.75 | — | 16 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-SFT | Open | 40.4 | — | 32 | — | Whole proof | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| BFS-Prover-7B | Open | 37.56 | — | 8 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| BFS-Prover-7B | Open | 34.04 | — | 4 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| BFS-Prover-7B | Open | 27.1 | — | 1 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| InternLM2.5-StepProver (best-first search) | Open | 25.65 | — | 32 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| InternLM2.5-StepProver (best-first search) | Open | 22.74 | — | 16 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| InternLM2.5-StepProver (best-first search) | Open | 20.02 | — | 8 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL (best-first search) | Open | 17.41 | — | 32 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| InternLM2.5-StepProver (best-first search) | Open | 15.79 | — | 4 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL (best-first search) | Open | 14.96 | — | 16 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL (best-first search) | Open | 12.16 | — | 8 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL (best-first search) | Open | 10.29 | — | 4 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| InternLM2.5-StepProver (best-first search) | Open | 7.87 | — | 1 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |
| DeepSeek-Prover-V1.5-RL (best-first search) | Open | 4.91 | — | 1 | — | Tree search | 2026-12-12 | [FormalMATH](https://arxiv.org/abs/2505.02735) |

### ProverBench

[DeepSeek’s 325 problems](https://huggingface.co/datasets/deepseek-ai/DeepSeek-ProverBench), including 15 from AIME 2024 and 2025.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LongCat-Flash-Prover (sketch-proof mode w/ TIR & Tree Search) | Open | 70.8 | — | 220 | — | Tree search | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| LongCat-Flash-Prover (sketch-proof mode w/ TIR) | Open | 69.5 | — | 220 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| DeepSeek-V4-Flash-0731 (daVinci-Prover harness) | Open | 68.9 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.5-35B-Midtrain + SFT | Closed | 67.1 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.5-35B-Base + SFT | Closed | 66.5 | — | 8 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| LongCat-Flash-Prover (sketch-proof mode w/ TIR) | Open | 66.5 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| OProver-32B | Open | 58.2 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| LongCat-Flash-Prover (whole-proof mode w/ TIR) | Open | 57.9 | — | 32 | — | Agent | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| OProver-8B | Open | 56 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [OProver](https://arxiv.org/abs/2605.17283) |
| DSP+ (ensemble) | Open | 55.69 | — | — | — | Informal + formal | 2026-12-12 | [DSP+](https://arxiv.org/abs/2506.11487) |
| Goedel-Prover-V2-32B | Open | 53.2 | — | 32 | — | Whole proof | 2026-12-12 | [LongCat-Flash-Prover](https://arxiv.org/abs/2603.21065) |
| DSP+ (QwQ-V3-BFS) | Open | 52.92 | — | 128 | — | Informal + formal | 2026-12-12 | [DSP+](https://arxiv.org/abs/2506.11487) |
| DeepSeek-Prover-V2-671B | Open | 52.3 | — | 512 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Goedel-Prover-V2-8B | Open | 52 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| DeepSeek-Prover-V2-671B | Open | 51.5 | — | 128 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-671B | Open | 49.5 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-7B | Open | 49.5 | — | 512 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| DeepSeek-Prover-V2-7B | Open | 48.8 | — | 128 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Leanabell-Prover-V2-DS | Open | 48.7 | — | 128 | — | Whole proof + self-correction | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Leanabell-Prover-V2-DS | Open | 47.8 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| DeepSeek-Prover-V2-7B | Open | 47.7 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Spark-Prover-X1-7B | Closed | 47.4 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| DSP+ (QwQ-V3-BFS) | Open | 46.77 | — | 32 | — | Informal + formal | 2026-12-12 | [DSP+](https://arxiv.org/abs/2506.11487) |
| Leanabell-Prover-V2-KM | Open | 42.9 | — | 128 | — | Whole proof + self-correction | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Leanabell-Prover-V2-KM | Open | 39.8 | — | 32 | — | Whole proof + self-correction | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| Kimina-Prover-Distill-8B | Open | 38.8 | — | 32 | — | Whole proof | 2026-12-12 | [Spark-Prover-X1](https://arxiv.org/abs/2511.13043) |
| STP | Open | 36.3 | — | 512 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Preview-Distill-7B | Open | 34.8 | — | 128 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| STP | Open | 31.4 | — | 128 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Preview-Distill-7B | Open | 30.2 | — | 32 | — | Whole proof | 2026-12-12 | [Leanabell-Prover-V2](https://arxiv.org/abs/2507.08649) |
| STP | Open | 27.5 | — | 32 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |

### CombiBench · with solution

100 combinatorics problems from [CombiBench](https://github.com/MoonshotAI/CombiBench), with the answer filled into the statement.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LEAP (Claude Opus 4.8) | Closed | 50 | — | — | — | Agent | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| ProofEvolve (Claude Opus 4.8) | Closed | 49 | — | — | — | Agent | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Hilbert (Claude Opus 4.8) | Closed | 49 | — | — | — | Informal + formal | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| AxProver (Claude Opus 4.8) | Closed | 47 | — | — | — | Agent | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Aristotle method reproduction (Claude Opus 4.8 base, not the Harmonic service) | Closed | 40 | — | — | — | Agent | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| ReAct (Claude Opus 4.8) | Closed | 27 | — | — | — | Agent | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| GPT-5.5 | Closed | 13 | — | 16 | — | Whole proof | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Gemini 3.1 Pro | Closed | 10 | — | 16 | — | Whole proof | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Claude Opus 4.8 | Closed | 10 | — | 16 | — | Whole proof | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Goedel-Prover-V2-32B | Open | 10 | 10/100 | 32 | — | Whole proof | 2026-12-12 | [Discover And Prove](https://arxiv.org/abs/2604.15839) |
| DeepSeek-Prover-V2-671B | Open | 8 | 8/100 | 16 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Kimina-Prover-Preview-72B | Closed | 8 | 8/100 | 32 | — | Whole proof | 2026-12-12 | [Discover And Prove](https://arxiv.org/abs/2604.15839) |
| Kimina-Prover-Preview-72B | Closed | 7 | 7/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude Sonnet 4.6 | Closed | 6.7 | — | 16 | — | Whole proof | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Kimina-Prover-Preview-72B | Closed | 6 | 6/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-Prover-V2-7B | Open | 6 | 6/100 | 16 | — | Whole proof | 2026-12-12 | [DeepSeek-Prover-V2](https://arxiv.org/abs/2504.21801) |
| Gemini-2.5-pro-preview | Closed | 4 | 4/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude Haiku 4.5 | Closed | 3.3 | — | 16 | — | Whole proof | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |
| Goedel-Prover-SFT | Open | 3 | 3/100 | 32 | — | Whole proof | 2026-12-12 | [Discover And Prove](https://arxiv.org/abs/2604.15839) |
| Kimina-Prover-Preview-72B | Closed | 2 | 2/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o1 | Closed | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| QwQ-32B | Open | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude-3.7-Sonnet-thinking | Closed | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-R1 | Open | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Gemini-2.5-pro-preview | Closed | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o1 | Closed | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| QwQ-32B | Open | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude-3.7-Sonnet-thinking | Closed | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-R1 | Open | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-Prover-V1.5 (variant not stated) | Open | 2 | 2/100 | 32 | — | Whole proof | 2026-12-12 | [Discover And Prove](https://arxiv.org/abs/2604.15839) |
| o3-mini | Closed | 1 | 1/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o3-mini | Closed | 1 | 1/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o1 | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o3-mini | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| QwQ-32B | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude-3.7-Sonnet-thinking | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-R1 | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Gemini-2.5-pro-preview | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-SFT | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| STP | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Leanabell-Prover-GD-RL | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-SFT | Open | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| STP | Open | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Leanabell-Prover-GD-RL | Open | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-SFT | Open | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| STP | Open | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Leanabell-Prover-GD-RL | Open | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-V2-32B | Open | 0 | — | 16 | — | Whole proof | 2026-12-12 | [ProofEvolve](https://arxiv.org/abs/2608.26334) |

### CombiBench · without solution

The same 100 problems where the prover also has to supply the answer.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DAP w/ Agent (GPT-OSS-120B + Goedel-Prover-V2-32B) | Open | 9 | 9/100 | 32 | — | Informal + formal | 2026-12-12 | [Discover And Prove](https://arxiv.org/abs/2604.15839) |
| Kimina-Prover-Preview-72B | Closed | 8 | 8/100 | 32 | — | Whole proof | 2026-12-12 | [Discover And Prove](https://arxiv.org/abs/2604.15839) |
| Kimina-Prover-Preview-72B | Closed | 7 | 7/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Kimina-Prover-Preview-72B | Closed | 4 | 4/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Gemini-2.5-pro-preview | Closed | 3 | 3/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o1 | Closed | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o3-mini | Closed | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| QwQ-32B | Open | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-R1 | Open | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Gemini-2.5-pro-preview | Closed | 2 | 2/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o1 | Closed | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o3-mini | Closed | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| QwQ-32B | Open | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-R1 | Open | 2 | 2/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| DeepSeek-R1 | Open | 1 | 1/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Kimina-Prover-Preview-72B | Closed | 1 | 1/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o1 | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| o3-mini | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| QwQ-32B | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude-3.7-Sonnet-thinking | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Gemini-2.5-pro-preview | Closed | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-SFT | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| STP | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Leanabell-Prover-GD-RL | Open | 0 | 0/100 | 1 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude-3.7-Sonnet-thinking | Closed | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-SFT | Open | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| STP | Open | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Leanabell-Prover-GD-RL | Open | 0 | 0/100 | 8 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Claude-3.7-Sonnet-thinking | Closed | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Goedel-Prover-SFT | Open | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| STP | Open | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |
| Leanabell-Prover-GD-RL | Open | 0 | 0/100 | 16 | — | Whole proof | 2026-12-12 | [CombiBench](https://arxiv.org/abs/2505.03171) |

### MA-ProofBench · Level I

Mathematical analysis proofs from [MA-ProofBench](https://github.com/OpenBMB/MA-ProofBench), the easier level. All rows are from the benchmark paper.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-5.5 (xhigh) | Closed | 16 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Gemini 3.1 Pro (High) | Closed | 13 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-671B | Open | 9 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-V3.2-Thinking | Open | 7 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-671B | Open | 6.86 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-5.5 (xhigh) | Closed | 6.5 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Claude Sonnet 4.6 (High) | Closed | 6 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-32B | Open | 6 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-7B | Open | 6 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-V3.2-Thinking | Open | 5.56 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-32B | Open | 5.05 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3.5-397B-A17B | Open | 5 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-8B | Open | 5 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Gemini 3.1 Pro (High) | Closed | 4.38 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Nemotron-3-Nano-30B-A3B | Open | 4 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Kimina-Prover-72B | Open | 4 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-8B | Open | 3.84 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Nemotron-3-Nano-30B-A3B | Open | 3.59 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Claude Sonnet 4.6 (High) | Closed | 3.5 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-7B | Open | 3.46 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-671B | Open | 3.22 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3.5-397B-A17B | Open | 3.14 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Kimina-Prover-72B | Open | 3.11 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-32B | Open | 2.84 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Nemotron-3-Nano-30B-A3B | Open | 2.12 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-V3.2-Thinking | Open | 2.09 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-OSS-120B (High) | Open | 2 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-8B | Open | 1.97 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Kimina-Prover-72B | Open | 1.12 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GLM-5.1 | Open | 1 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3-235B-Thinking-2507 | Open | 1 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-7B | Open | 0.94 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3.5-397B-A17B | Open | 0.87 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-OSS-120B (High) | Open | 0.5 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GLM-5.1 | Open | 0.44 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3-235B-Thinking-2507 | Open | 0.25 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GLM-5.1 | Open | 0.06 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-OSS-120B (High) | Open | 0.06 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3-235B-Thinking-2507 | Open | 0.03 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |

### MA-ProofBench · Level II

The harder level of MA-ProofBench.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-5.5 (xhigh) | Closed | 5 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Gemini 3.1 Pro (High) | Closed | 5 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Claude Sonnet 4.6 (High) | Closed | 3 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-V3.2-Thinking | Open | 2 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-V3.2-Thinking | Open | 1.85 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-5.5 (xhigh) | Closed | 1.75 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Gemini 3.1 Pro (High) | Closed | 1.63 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-671B | Open | 1 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-V3.2-Thinking | Open | 0.66 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Claude Sonnet 4.6 (High) | Closed | 0.5 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-671B | Open | 0.44 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-671B | Open | 0.06 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GLM-5.1 | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3.5-397B-A17B | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3-235B-Thinking-2507 | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Nemotron-3-Nano-30B-A3B | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-OSS-120B (High) | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Kimina-Prover-72B | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-32B | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-8B | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-7B | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GLM-5.1 | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3.5-397B-A17B | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3-235B-Thinking-2507 | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Nemotron-3-Nano-30B-A3B | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-OSS-120B (High) | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Kimina-Prover-72B | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-32B | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-8B | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-7B | Open | 0 | — | 8 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GLM-5.1 | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3.5-397B-A17B | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Qwen3-235B-Thinking-2507 | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Nemotron-3-Nano-30B-A3B | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| GPT-OSS-120B (High) | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Kimina-Prover-72B | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-32B | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| Goedel-Prover-V2-8B | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |
| DeepSeek-Prover-V2-7B | Open | 0 | — | 32 | — | Whole proof | 2026-12-12 | [MA-ProofBench](https://arxiv.org/abs/2606.13782) |

### IndiMathBench

312 problems from Indian olympiads, solved count at pass@1 from the benchmark paper.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-5 | Closed | 11.54 | 36/312 | 1 | — | Whole proof + self-correction | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| Goedel-Prover-V2-8B | Open | 11.54 | 36/312 | 1 | — | Whole proof + self-correction | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| DeepSeek-Prover-V2-7B | Open | 7.69 | 24/312 | 1 | — | Whole proof + self-correction | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| Gemini 2.5 Pro | Closed | 3.85 | 12/312 | 1 | — | Whole proof + self-correction | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| Goedel-Prover-V2-8B | Open | 2.24 | 7/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| Claude Sonnet 4 | Closed | 1.28 | 4/312 | 1 | — | Whole proof + self-correction | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| DeepSeek-Prover-V2-7B | Open | 0.96 | 3/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| o3 (medium) | Closed | 0.32 | 1/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| Claude Sonnet 4 | Closed | 0.32 | 1/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| GPT-5 | Closed | 0.32 | 1/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| GPT-4.1 | Closed | 0 | 0/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |
| Gemini 2.5 Pro | Closed | 0 | 0/312 | 1 | — | Whole proof | 2026-12-12 | [IndiMathBench](https://arxiv.org/abs/2512.00997) |

### IMO 2025 · Lean

Problems of IMO 2025 proved in Lean, as reported by each system’s authors. Budgets vary a lot (Seed-Prover 1.5 reports about 20 H20-days per problem).

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Seed-Prover (with Seed-Geometry), post-competition | Closed | 83.33 | 5/6 | — | — | Whole proof | 2026-12-12 | [Seed-Prover](https://arxiv.org/abs/2507.23726) |
| Seed-Prover 1.5 (with Seed-Geometry) | Closed | 83.33 | 5/6 | — | — | Informal + formal | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| Aristotle (Harmonic) | Closed | 83.33 | 5/6 | — | — | Informal + formal | 2026-12-12 | [Aristotle](https://arxiv.org/abs/2510.01346) |
| Eureka (DeepSeek-V4.1-Flash) | Open | 83.3 | 5/6 | — | — | Agent | 2026-12-12 | [Eureka](https://arxiv.org/abs/2611.41292) |
| Seed-Prover (with Seed-Geometry), during contest | Closed | 66.67 | 4/6 | — | — | Whole proof | 2026-12-12 | [Seed-Prover](https://arxiv.org/abs/2507.23726) |
| Goedel-Architect (DeepSeek-V4-Flash) + Gemini 3.1 Pro NL proofs | Closed | 66.67 | 4/6 | — | — | Informal + formal | 2026-12-12 | [Goedel-Architect](https://arxiv.org/abs/2606.06468) |

### IMO 2026 · Lean

Problems of IMO 2026 proved in Lean, as reported by each system’s authors.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AxiomProver (Axiom Math) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [AxiomMath/IMO2026 GitHub README](https://github.com/AxiomMath/IMO2026) |
| HOA (GPT-5.6 Sol) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [Humanize Olympiad Agents](https://arxiv.org/abs/2610.13632) |
| HOA (Kimi-K3) | Open | 100 | 6/6 | — | — | Agent | 2026-12-12 | [Humanize Olympiad Agents](https://arxiv.org/abs/2610.13632) |
| Humanfia (GPT-5.6 Sol) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Magenta (K2-Horizon-7B reasoner + Leanstral-1.5 prover) | Open | 100 | 6/6 | — | — | Informal + formal | 2026-12-12 | [Magenta](https://arxiv.org/abs/2609.11319) |
| Midas Prover 1.2 (Midas Intelligence) | Closed | 100 | 6/6 | — | — | not stated | 2026-12-12 | [midas-intelligence/IMO2026 GitHub README](https://github.com/midas-intelligence/IMO2026) |
| EonMath (MechMath agent team) | Closed | 100 | 6/6 | — | — | Informal + formal | 2026-12-12 | [MechMath/IMO2026 GitHub README](https://github.com/MechMath/IMO2026) |
| Pramaana Labs Hardy prover + Panini autoformalizer (own statements) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [pramaana-labs/imo2026-lean GitHub README](https://github.com/pramaana-labs/imo2026-lean) |
| Pramaana Labs Hardy prover (Axiom Math statements) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [pramaana-labs/imo2026-lean GitHub README](https://github.com/pramaana-labs/imo2026-lean) |
| Dirac (Boundless Intuition) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [Boundless-Intuition/IMO2026 GitHub README](https://github.com/Boundless-Intuition/IMO2026) |
| GPT-5.6 Sol (Ultracode mode, independent run) | Closed | 100 | 6/6 | — | — | Agent | 2026-12-12 | [junaid-hasan/2026_problems GitHub README](https://github.com/junaid-hasan/2026_problems) |
| Maestro (Opus 5) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Fable 5) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Codex (GPT-5.6 Sol, plain agent) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| EasyProver (Fable-5) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [Scaling Lean Theorem Proving for Real-Worl…](https://arxiv.org/abs/2610.38174) |
| h1 (Gemini 3.1 Pro) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| h1 (GPT-5.6 Sol, T50) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| h1 (GPT-5.6 Sol, T200) | Closed | 100 | 6/6 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Maestro (Opus 4.8) | Closed | 83.33 | 5/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Eureka (DeepSeek-V4.1-Flash) | Open | 83.3 | 5/6 | — | — | Agent | 2026-12-12 | [Eureka](https://arxiv.org/abs/2611.41292) |
| Claude Code (Opus 5, plain agent) | Closed | 66.67 | 4/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code (Fable 5, plain agent) | Closed | 66.67 | 4/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Midas Prover 1.1 (Midas Intelligence) | Closed | 50 | 3/6 | — | — | not stated | 2026-12-12 | [midas-intelligence/IMO2026 GitHub README](https://github.com/midas-intelligence/IMO2026) |
| Claude Code (Opus 4.8, plain agent) | Closed | 16.67 | 1/6 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |

### Lean-IMO-Bench

60 IMO-level problems in Lean (30 basic, 30 advanced).

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Maestro (Opus 5) | Closed | 98.33 | 59/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Fable 5) | Closed | 98.33 | 59/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol) | Closed | 98.33 | 59/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Opus 4.8) | Closed | 95 | 57/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code (Opus 5, plain agent) | Closed | 93.33 | 56/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Codex (GPT-5.6 Sol, plain agent) | Closed | 93.33 | 56/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code (Fable 5, plain agent) | Closed | 85 | 51/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code (Opus 4.8, plain agent) | Closed | 76.67 | 46/60 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| LEAP (Gemini 3.1 Pro) | Closed | 70 | 42/60 | 2 | — | Agent | 2026-12-12 | [IMO-Bench site](https://imobench.github.io/) |
| Aristotle (Harmonic) | Closed | 48 | 29/60 | 2 | — | Informal + formal | 2026-12-12 | [LEAP paper v3](https://arxiv.org/abs/2606.03303) |
| Gemini 3.1 Pro (one-shot proof generation) | Closed | 11.6 | 7/60 | 128 | — | Whole proof | 2026-12-12 | [IMO-Bench site](https://imobench.github.io/) |
| Goedel-Prover-V2-32B | Open | 5 | 3/60 | 128 | — | Whole proof | 2026-12-12 | [LEAP paper v3](https://arxiv.org/abs/2606.03303) |

## Research math

Graduate algebra, category theory, theoretical CS and conjectures from recent papers.

### FATE-M

150 graduate abstract algebra problems, the easiest of the [FATE](https://github.com/frenzymath/FATE) series.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Leanstral 1.5 | Open | 100 | — | 2 | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| Leanstral 1.5 | Open | 100 | — | 8 | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| DeepSeek-V4-Flash-0731 (daVinci-Prover harness, high reasoning, w/ Mathlib retrieval) | Open | 99.3 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| AxProverBase (Claude Opus 4.5, 32k thinking, 50 iterations) | Closed | 98 | — | 1 | — | Agent | 2026-12-12 | [AxProverBase](https://arxiv.org/abs/2602.24273) |
| daVinci-Prover Qwen3.5-midtrain-35B (with memory compaction) | Closed | 97.3 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| daVinci-Prover Qwen3.5-midtrain-9B (with memory compaction) | Open | 96.7 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| DeepSeek-V4-Flash-0731 (daVinci-Prover harness, high reasoning) | Open | 94.7 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| DeepSeek-Prover-V2-671B | Open | 62.7 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3.6-35B-A3B (daVinci-Prover harness, w/ Mathlib retrieval) | Open | 57.3 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| o3 | Closed | 51.3 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3.6-35B-A3B (daVinci-Prover harness) | Open | 48.7 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Goedel-Prover-V2-32B | Open | 48.7 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Claude-Sonnet-4 | Closed | 45.3 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Gemini-2.5-Pro | Closed | 40 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Kimina-Prover-72B | Open | 36 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-R1 | Open | 34.7 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-Prover-V2-671B | Open | 25.3 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| o3 | Closed | 24.8 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Goedel-Prover-V2-32B | Open | 21.2 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3-235B-A22B-Thinking | Open | 16 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Claude-Sonnet-4 | Closed | 11.6 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Kimina-Prover-72B | Open | 10.5 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Gemini-2.5-Pro | Closed | 8 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-R1 | Open | 7.4 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3-235B-A22B-Thinking | Open | 2.7 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |

### FATE-H

100 harder algebra problems ([FATE-H](https://github.com/frenzymath/FATE-H)). Goedel-Prover-V3’s page reports pass@1 while its repository README describes four attempts; we show the page’s k.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Goedel-Prover-V3 | Open | 95 | 95/100 | 1 | 2M | Agent | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Leanstral 1.5 | Open | 87 | — | 8 | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| LeanGraphSearch (reasoning mode, failure memory) + Gemini 3.1 Pro | Closed | 81 | 81/100 | — | — | Whole proof | 2026-12-12 | [Lean Graph Search for Formal Theorem Provi…](https://arxiv.org/abs/2610.22339) |
| Seed-Prover 1.5 (high, full system) | Closed | 80 | — | — | — | Agent | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| Leanstral 1.5 | Open | 78 | — | 2 | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| AxProverBase (Claude Opus 4.5, 32k thinking, 50 iterations) | Closed | 66 | — | 1 | — | Agent | 2026-12-12 | [AxProverBase](https://arxiv.org/abs/2602.24273) |
| Seed-Prover 1.5 (agentic prover only) | Closed | 57 | 57/100 | — | — | Agent | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| daVinci-Prover Qwen3.5-midtrain-35B (with memory compaction) | Closed | 42 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Seed-Prover 1.0 (medium) | Closed | 35 | 35/100 | — | — | test-time workflow (medium) | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| DeepSeek-V4-Flash-0731 (daVinci-Prover harness, high reasoning, w/ Mathlib retrieval) | Open | 29 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| daVinci-Prover Qwen3.5-midtrain-9B (with memory compaction) | Open | 28 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| DeepSeek-V4-Flash-0731 (daVinci-Prover harness, high reasoning) | Open | 19 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.6-35B-A3B (daVinci-Prover harness, w/ Mathlib retrieval) | Open | 5 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| Qwen3.6-35B-A3B (daVinci-Prover harness) | Open | 4 | — | 1 | — | Agent | 2026-12-12 | [daVinci-Prover](https://arxiv.org/abs/2611.16433) |
| o3 | Closed | 3 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-Prover-V2-671B | Open | 3 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Goedel-Prover-V2-32B | Open | 2 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Kimina-Prover-72B | Open | 2 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Kimina-Prover-72B | Open | 0.5 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-Prover-V2-671B | Open | 0.4 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Goedel-Prover-V2-32B | Open | 0.4 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| o3 | Closed | 0.1 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Claude-Sonnet-4 | Closed | 0 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Gemini-2.5-Pro | Closed | 0 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-R1 | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3-235B-A22B-Thinking | Open | 0 | — | 1 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Claude-Sonnet-4 | Closed | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Gemini-2.5-Pro | Closed | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-R1 | Open | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3-235B-A22B-Thinking | Open | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |

### FATE-X

100 research-level algebra problems ([FATE-X](https://github.com/frenzymath/FATE-X)). Same pass@1 vs pass@4 question for Goedel-Prover-V3 as on FATE-H.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Maestro (Claude Fable 5) | Closed | 91 | 91/100 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| h1 + GPT-5.6 Sol | Closed | 90 | 90/100 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Maestro (Claude Opus 5) | Closed | 90 | 90/100 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol) | Closed | 84 | 84/100 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| h1 + Claude Opus 4.8 | Closed | 83 | 83/100 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Maestro (Claude Opus 4.8) | Closed | 79 | 79/100 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code + h1 prompt and Lean tools via MCP (Claude Opus 4.8) | Closed | 73 | 73/100 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Goedel-Prover-V3 | Open | 59 | 59/100 | 1 | 2M | Agent | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Leanstral 1.5 | Open | 34 | — | 8 | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| Seed-Prover 1.5 (high, full system) | Closed | 33 | — | — | — | Agent | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| Leanstral 1.5 | Open | 27 | — | 2 | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| AxProverBase (Claude Opus 4.5, 32k thinking, 50 iterations) | Closed | 24 | — | 1 | — | Agent | 2026-12-12 | [AxProverBase](https://arxiv.org/abs/2602.24273) |
| Seed-Prover 1.5 (agentic prover only) | Closed | 10 | 10/100 | — | — | Agent | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| Seed-Prover 1.0 (medium) | Closed | 9 | 9/100 | — | — | test-time workflow (medium) | 2026-12-12 | [Seed-Prover 1.5](https://arxiv.org/abs/2512.17260) |
| o3 | Closed | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-R1 | Open | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| Qwen3-235B-A22B-Thinking | Open | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |
| DeepSeek-Prover-V2-671B | Open | 0 | — | 64 | — | Whole proof | 2026-12-12 | [FATE](https://arxiv.org/abs/2511.02872) |

### ArXivLean · Mar 2026

Conjectures from March 2026 arXiv papers stated in Lean by [MathArena](https://matharena.ai/), one attempt each. Most models were released after the set, which MathArena flags.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Maestro (Claude Fable 5) | Closed | 63.41 | 26/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 5) | Closed | 60.98 | 25/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol) | Closed | 60.98 | 25/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 4.8) | Closed | 46.34 | 19/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Fable 5 (Claude Code) | Closed | 41.46 | 17/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| GPT-5.6 Sol (Codex) | Closed | 36.59 | 15/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| AlephProver | Closed | 34.15 | 14/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| Claude Opus 5 (Claude Code) | Closed | 34.15 | 14/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Opus 4.8 (Claude Code) | Closed | 26.83 | 11/41 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Goedel-Prover-V3 | Open | 21.95 | 9/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| GPT-5.6-Sol (max, via Codex) | Closed | 18.98 | — | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| Leanstral 1.5 | Open | 17.1 | 7/41 | — | — | Agent | 2026-12-12 | [Leanstral technical report](https://github.com/mistralai/LeanstralSafeVerify/blob/main/LeanstralReport.pdf) |
| Leanstral 1.5 | Open | 17.07 | 7/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| Aristotle | Closed | 17.07 | 7/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| GPT-5.5 (xhigh) | Closed | 17.07 | 7/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| GPT-5.4 (xhigh) | Closed | 17.07 | 7/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| Gemini 3.1 Pro Preview (high) | Closed | 14.63 | 6/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| Claude-Opus-4.7 (high) | Closed | 14.63 | 6/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| GLM 5.1 | Open | 2.44 | 1/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |
| Step 3.5 Flash | Open | 0 | 0/41 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--march) |

### ArXivLean · Jun 2026

Conjectures from June 2026 arXiv papers stated in Lean by [MathArena](https://matharena.ai/), one attempt each. Most models were released after the set, which MathArena flags.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AlephProver | Closed | 86.96 | 40/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| GPT-6 Astra (max) | Closed | 65.22 | 30/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Qwen3.8-Max (max) | Open | 45.65 | 21/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| GPT-5.6-Sol (max, via Codex) | Closed | 39.13 | 18/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Goedel-Prover-V3 | Open | 37 | 17/46 | 1 | — | Agent | 2026-12-12 | [Goedel-Prover-V3 project page](https://princeton-pli.github.io/Goedel-Prover-V3/) |
| Claude-Opus-5 (max) | Closed | 32.61 | 15/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Muse Spark 1.3 (max) | Closed | 28.26 | 13/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Aristotle | Closed | 26.09 | 12/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Claude-Opus-4.8 (max) | Closed | 23.91 | 11/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Gemini 3.7 Flash (high) | Closed | 21.74 | 10/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Gemini 3.8 Flash (high) | Closed | 19.57 | 9/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Claude-Fable-5 (max) | Closed | 15.22 | 7/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Gemini 3.1 Pro Preview (high) | Closed | 10.87 | 5/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| GLM 5.2 (max) | Open | 8.7 | 4/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |
| Step 3.7 Flash (high) | Open | 0 | 0/46 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--june) |

### ArXivLean · Sep 2026

Conjectures from September 2026 arXiv papers stated in Lean by [MathArena](https://matharena.ai/), one attempt each. Most models were released after the set, which MathArena flags. From September the score counts proofs and disproofs.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Gemini 4 Neon (high) | Closed | 84.91 | 45/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| GPT-6.2 Astra (max) | Closed | 79.25 | 42/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| GPT-6.2 Sol (max) | Closed | 73.58 | 39/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| Gemini 4 Carbon (high) | Closed | 69.81 | 37/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| Claude-Opus-5.5 (high) | Closed | 47.17 | 25/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| Gemini 4 Argon (high) | Closed | 39.62 | 21/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| GPT-6 Astra (max) | Closed | 37.74 | 20/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| GPT-6.1 Sol (max) | Closed | 35.85 | 19/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| Kimi K3.1 Pro (max) | Open | 16.98 | 9/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| DeepSeek-V4.1-Flash (max) | Open | 5.66 | 3/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| Qwen4 Max | Closed | 3.77 | 2/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |
| Qwen3.8-2.4T-A95B (max) | Open | 1.89 | 1/53 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--september) |

### ArXivLean · Nov 2026

Conjectures from November 2026 arXiv papers stated in Lean by [MathArena](https://matharena.ai/), one attempt each. Most models were released after the set, which MathArena flags. From September the score counts proofs and disproofs.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-6.3 Astra (max) | Closed | 94 | 47/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |
| Gemini 4 Neon (high) | Closed | 46 | 23/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |
| GPT-6.2 Astra (max) | Closed | 44 | 22/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |
| GPT-6.2 Sol (max) | Closed | 32 | 16/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |
| Claude-Fable-5.2 (max) | Closed | 10 | 5/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |
| Claude-Opus-5.5 (max) | Closed | 4 | 2/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |
| Kimi K3.1 Pro (Think) | Open | 0 | 0/50 | 1 | — | Agent | 2026-12-12 | [MathArena leaderboard](https://matharena.ai/?comp=arxivlean--november) |

### LeanCat · Part I

100 statements about 1-categories from [LeanCat](https://github.com/sciencraft/LeanCat).

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AxProverBase (Claude Opus 4.5, 32k thinking, 50 iterations) | Closed | 59 | — | 1 | — | Agent | 2026-12-12 | [AxProverBase](https://arxiv.org/abs/2602.24273) |
| LeanBridge (Claude-Opus-4.5) | Closed | 16 | — | — | 50k | Agent | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| LeanBridge (GPT-5.2) | Closed | 14 | — | — | 50k | Agent | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| LeanBridge (Gemini-3-Pro) | Closed | 14 | — | — | 50k | Agent | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Claude-Opus-4.5 | Closed | 12 | — | 4 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| LeanBridge (DeepSeek-V3.2) | Open | 11 | — | — | 50k | Agent | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| DeepSeek-Prover-V2-671B | Open | 9 | — | 32 | — | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Claude-Opus-4.5 | Closed | 8.25 | — | 1 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Gemini-3-Pro | Closed | 8 | — | 4 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| DeepSeek-V3.2 | Open | 8 | — | 4 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| LeanBridge (Kimi-K2) | Open | 7 | — | — | 50k | Agent | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| GPT-5.2 | Closed | 7 | — | 4 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| GPT-5.2 | Closed | 5.5 | — | 1 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Goedel-Prover-V2-32B | Open | 5 | — | 32 | — | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| StepFun-Prover-32B | Open | 5 | — | 32 | — | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| DeepSeek-V3.2 | Open | 4 | — | 1 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Kimi-K2 | Open | 4 | — | 4 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Gemini-3-Pro | Closed | 3.25 | — | 1 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Kimi-K2 | Open | 2 | — | 1 | 50k | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |
| Kimina-72B | Open | 2 | — | 32 | — | Whole proof | 2026-12-12 | [LeanCat](https://arxiv.org/abs/2512.24796) |

### Lean Eval

The Lean FRO’s [evaluation](https://lean-lang.org/eval/) of 128 Mathlib-level problems; a solution counts once the Comparator accepts it. Rows are submissions as declared by the submitter.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GenProof | — | 71.88 | 92/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Axiom Prover (Axiom Math) | — | 70.31 | 90/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Humanifa + GPT 5.6 sol | — | 69.53 | 89/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| NEAR AI w/ DeepSeek V4 | — | 68.75 | 88/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Infinigence AI | — | 68.75 | 88/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Forge | — | 54.69 | 70/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Tau (caj.al) | — | 22.66 | 29/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Midas | — | 21.88 | 28/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Aristotle (Harmonic) | — | 9.38 | 12/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| DeepScientist Math + GPT-6.1 (gpt-6.1-sol) | — | 7.03 | 9/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Humanize2 flame chase: GPT-5.6-sol + Claude Opus 5 | — | 5.47 | 7/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Numina Fuse | — | 4.69 | 6/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| trureturing | — | 4.69 | 6/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| CRAP: Can't Reasonably Articulate Proofs | — | 3.91 | 5/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| gpt-5.6-Sol | — | 3.12 | 4/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Ivan Bogatyy | — | 3.12 | 4/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Codex (with human in the loop) | — | 1.56 | 2/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Humanize RLCR: GPT-5.6-sol (max) worker + reviewer | — | 1.56 | 2/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Archon Horizon + Codex | — | 1.56 | 2/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| trureturning | — | 1.56 | 2/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Claude Opus 5.5 and earlier Claude Opus models (human-orchestrated) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| (various models) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Claude Fable 5 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Codex 5.6 Sol + HITL | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Fable 5 and GPT-5.6 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Fable 5.1 and GPT-6 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| github.com/mlgraham (Claude Fable 5) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| OpenAI Codex (GPT-5.6 Sol) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Opus-5 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Seed Prover (ByteDance) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| AxiomMath CFSG (imported; no model) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| BRILLiant + ChatGPT 5.6 Sol | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Claude Fable 5.2 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| DeepScientist + GPT-5.6 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| Deepseek-v4.1 Flash-1017 | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| github.com/mlgraham (various models) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| GPT-6.1-sol xhigh with additional custom tools | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |
| OpenAI Codex (GPT-6 + GPT-5.6 Sol) | — | 0.78 | 1/128 | — | — | Submitted system | 2026-12-12 | [LeanEval leaderboard](https://lean-lang.org/eval/) |

### Proof Bench (Vals)

Vals AI’s [Proof Bench](https://github.com/vals-ai/proof-bench) v1.1, 100 private test problems, Lean-checked, every model run in the same tool harness.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Fable 5.2 | Closed | 100 | 100/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Sonnet 5.5 | Closed | 100 | 100/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Opus 5.5 | Closed | 100 | 100/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Fable 5.1 | Closed | 100 | 100/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| AlephProver | Closed | 100 | 100/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-6.1 Sol | Closed | 99 | 99/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-6 Astra | Closed | 99 | 99/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Gemini 4 Argon | Closed | 99 | 99/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Opus 5 | Closed | 99 | 99/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Fable 5 | Closed | 95 | 95/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Wonder Full | Closed | 94 | 94/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Kimi K3.1 Pro | Open | 91 | 91/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Haiku 5.5 | Closed | 89 | 89/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| MiniMax-M4 | Open | 89 | 89/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Kimi K3 | Open | 87 | 87/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Aristotle | Closed | 86 | 86/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Wonder | Closed | 84 | 84/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-6 Sol | Closed | 83 | 83/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-5.6 Sol | Closed | 83 | 83/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Claude Sonnet 5 | Closed | 77 | 77/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Hy4 Preview | Open | 75 | 75/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-5.6 Terra | Closed | 74 | 74/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| MiMo V2.6 Pro | Open | 70 | 70/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-6 Luna | Closed | 64 | 64/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| MiMo V2.6 Flash | Open | 63 | 63/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Ember-1 | Closed | 61 | 61/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GPT-5.6 Luna | Closed | 60 | 60/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Gemini 3.7 Flash | Closed | 58 | 58/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Muse Spark 1.3 Max | Closed | 58 | 58/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Qwen 3.8 Max | Closed | 58 | 58/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| DeepSeek V4 Flash 0731 | Open | 56 | 56/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Muse Spark 1.3 | Closed | 55 | 55/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| DeepSeek V4.1 Flash | Open | 54 | 54/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Grok 4.6 | Closed | 51 | 51/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| DeepSeek V4 Pro 0813 | Open | 50 | 50/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GLM 5.3 | Open | 49 | 49/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Gemini 3.8 Flash | Closed | 48 | 48/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Muse Spark 1.2 | Closed | 43 | 43/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Step 5 Preview | Open | 42 | 42/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Gemini 3.5 Flash | Closed | 31 | 31/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Grok 4.5 | Closed | 31 | 31/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Grok 4.7 | Closed | 26 | 26/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Gemini 3.1 Pro Preview (02/26) | Closed | 26 | 26/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| MiMo V2.5 Pro | Open | 22 | 22/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| GLM 5.3 Flash | Open | 21 | 21/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Beam 1.0 | Open | 18 | 18/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Inkling 2 Mini | Open | 18 | 18/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| MiniMax-M3 | Open | 18 | 18/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| DeepSeek V4 | Open | 16 | 16/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| MiMo V2.5 | Open | 16 | 16/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Qwen 3.8 27B | Open | 16 | 16/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Mistral Large 4 Preview | Open | 10 | 10/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Mistral Medium 3.5 | Open | 9 | 9/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Inkling Small | Open | 6 | 6/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Mercury 2.5 | Closed | 3 | 3/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Inkling | Open | 0 | 0/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |
| Nemotron 3.5 Lightning | Open | 0 | 0/100 | 1 | — | Agent | 2026-12-12 | [Vals AI ProofBench leaderboard v1.1](https://www.vals.ai/benchmarks/proof_bench) |

### FormalQualBench

23 qualifying-exam style problems; rows marked with the official 4-hour limit where the source says so.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Maestro (Claude Fable 5) | Closed | 73.91 | 17/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 5) | Closed | 69.57 | 16/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol) | Closed | 65.22 | 15/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| h1 + Claude Opus 4.8 | Closed | 56.52 | 13/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Maestro (Claude Opus 4.8) | Closed | 56.52 | 13/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Fable 5 (Claude Code) | Closed | 56.52 | 13/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| h1 + GPT-5.6 Sol | Closed | 47.83 | 11/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Claude Opus 5 (Claude Code) | Closed | 47.83 | 11/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| MerLean + Claude Opus 4.7 | Closed | 39.13 | 9/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| h1 + Claude Opus 4.6 (best seed of 4) | Closed | 34.78 | 8/23 | — | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| OpenGauss (math.inc run, Claude Opus 4.6) | Closed | 34.78 | 8/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| h1 + Claude Opus 4.7 | Closed | 34.78 | 8/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| GPT-5.6 Sol (Codex) | Closed | 34.78 | 8/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code (h1 authors' rerun, Claude Opus 4.6, /goal) | Closed | 30.43 | 7/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Claude Opus 4.8 (Claude Code) | Closed | 30.43 | 7/23 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| Claude Code (Skills) (math.inc run) | Closed | 21.74 | 5/23 | 1 | — | Agent | 2026-12-12 | [Math Inc FormalQualBench page](https://web.archive.org/web/20260910174946/https://www.math.inc/formalqualbench) |
| Codex (math.inc run) | Closed | 21.74 | 5/23 | 1 | — | Agent | 2026-12-12 | [Math Inc FormalQualBench page](https://web.archive.org/web/20260910174946/https://www.math.inc/formalqualbench) |
| opencode (Opus, Skills + MCP) (math.inc run) | Closed | 21.74 | 5/23 | 1 | — | Agent | 2026-12-12 | [Math Inc FormalQualBench page](https://web.archive.org/web/20260910174946/https://www.math.inc/formalqualbench) |
| Claude Code (math.inc run, Claude Opus 4.6) | Closed | 17.39 | 4/23 | 1 | — | Agent | 2026-12-12 | [h1](https://arxiv.org/abs/2610.35962) |
| Claude Code (MCP) (math.inc run) | Closed | 13.04 | 3/23 | 1 | — | Agent | 2026-12-12 | [Math Inc FormalQualBench page](https://web.archive.org/web/20260910174946/https://www.math.inc/formalqualbench) |
| Codex (Skills + MCP CLI) (math.inc run) | Closed | 13.04 | 3/23 | 1 | — | Agent | 2026-12-12 | [Math Inc FormalQualBench page](https://web.archive.org/web/20260910174946/https://www.math.inc/formalqualbench) |

### FormalTCS

Theoretical computer science theorems from [FormalTCS](https://github.com/zirui-HIT/FormalTCS), proving from the human-written formal statement.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fyan (DeepSeek-V4.1-Flash) | Open | 60.1 | 86/143 | 1 | — | Agent | 2026-12-12 | [Fyan](https://arxiv.org/abs/2609.39228) |
| General-purpose agent harness (DeepSeek-V4.1-Flash), Fyan control | Open | 48.3 | 69/143 | 1 | — | Agent | 2026-12-12 | [Fyan](https://arxiv.org/abs/2609.39228) |
| Claude Opus-5 (Claude Code) | Closed | 28.7 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| GPT-5.6 sol (Codex) | Closed | 26.6 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| Claude Sonnet-5 (Claude Code) | Closed | 23.8 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| DeepSeek-V4 Pro (DeepSeek Harness) | Open | 21 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| GPT-5.6 terra (Codex) | Closed | 18.2 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| DeepSeek-V4 Flash (DeepSeek Harness) | Open | 17.5 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| GPT-5.6 luna (Codex) | Closed | 14 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |
| Claude Haiku-4.5 (Claude Code) | Closed | 7.7 | — | 8 | — | Agent | 2026-12-12 | [FormalTCS](https://arxiv.org/abs/2608.20153) |

## Verified code

Programs with Lean specifications: write the code, the specification or the proof, or all three.

### Verina · proof

Prove that a given implementation meets its specification on the 189 tasks of [Verina](https://github.com/sunblaze-ucb/verina). Rows from the Verina paper are pass@1; rows from the Goedel-Code-Prover and CoCo-Prover papers use their own budgets and are marked by source.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CoCo-Prover (GPT-5.6-Terra) | Closed | 100 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| CoCo-Prover (DeepSeek-V4-Flash) | — | 100 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Eureka (DeepSeek-V4.1-Flash) | Open | 99.5 | 188/189 | — | — | Agent | 2026-12-12 | [Eureka](https://arxiv.org/abs/2611.41292) |
| Humanize (GPT-5.6-Terra) | Closed | 98.9 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| CoCo-Prover (Gemini-3.5-Flash) | Closed | 98.4 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Aristotle (Harmonic, public API version) | Closed | 84.7 | 160/189 | — | — | Agent | 2026-12-12 | [Harmonic blog: Aristotle Learns to Code](https://www.harmonic.fun/news/verina-benchmark/) |
| Goedel-Code-Prover-8B | Open | 68.8 | 130/189 | 32 | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Goedel-Code-Prover-8B | Open | 57.1 | — | 20 | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Goedel-Code-Prover-8B | Open | 46 | — | 10 | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| GPT-OSS-120B (hierarchical search framework, no fine-tuning) | Open | 44.9 | — | — | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Goedel-Code-Prover-8B | Open | 29.1 | — | 1 | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| BFS-Prover-V2-32B | Open | 24.3 | 46/189 | 128 | — | Tree search | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| GPT-OSS-120B (whole proof) | Open | 20.1 | — | — | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| o4-mini (iterative proof refinement) | Closed | 14.29 | — | — | — | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Goedel-Prover-V2-32B | Open | 11.2 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| DeepSeek-Prover-V2-7B | Open | 8.6 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Copra (o4-mini) | Closed | 7.94 | — | — | — | Agent | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Copra (o4-mini) | Closed | 7.9 | — | 1 | — | Agent | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |

### Verina · code

Write the implementation from the description; pass@1 means it compiles and passes all unit tests.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AuXSpec-9B-RL | Open | 97.4 | — | 4 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| AuXSpec-27B-RL | Open | 93.7 | — | 4 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| AuXSpec-9B-RL | Open | 89.8 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| AuXSpec-27B-RL | Open | 89.7 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| o3 | Closed | 72.6 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Claude Opus 4.0 | Closed | 66.7 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| o4-mini | Closed | 61.4 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Qwen3-Coder-30B-A3B + VeriSpecGen SFT Full | — | 61.2 | — | 1 | 10k | direct generation (fine-tuned) | 2026-12-12 | [VeriSpecGen](https://arxiv.org/abs/2604.10392) |
| AuXSpec-27B-SFT | — | 58.7 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| Qwen3-Coder-30B-A3B + VeriSpecGen SFT No-Test (VeriSpecGen-30B-A3B) | — | 58.7 | — | 1 | 10k | direct generation (fine-tuned) | 2026-12-12 | [VeriSpecGen](https://arxiv.org/abs/2604.10392) |
| Claude-Opus-5 | Closed | 57 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| GPT-4.1 | Closed | 56.4 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| GPT-4o | Closed | 45.7 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Claude Sonnet 3.7 | Closed | 44.2 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Gemini 2.5 Flash (preview 04-17) | Closed | 36.5 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| AuXSpec-9B-SFT | — | 36.5 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| DeepSeek-V3-0324 | Open | 36 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Kimi-K3 | — | 34 | — | 1 | — | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| DeepSeek-V4-Pro | — | 32.3 | — | 1 | — | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| GPT-4o-mini | Closed | 28.6 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Qwen3.5-9B | — | 25.3 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| Claude-Sonnet-5 | Closed | 20.2 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| GPT-5.6-Luna | Closed | 20.2 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| Qwen3-235B-A22B-FP8 | Open | 20 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| GPT-5.6-Sol | Closed | 16.3 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| DeepSeek-V4-Flash | — | 6.5 | — | 1 | — | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| Qwen3.8-27B | — | 4.2 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |

### Verina · specification

Write pre- and postconditions that are both sound and complete, pass@1.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AuXSpec-9B-RL | Open | 90.5 | — | 4 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| AuXSpec-27B-RL | Open | 90.5 | — | 4 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| VeriSpecGen (Claude Opus 4.5) | Closed | 86.6 | — | 1 | 10k | iterative refinement (requirement-traced tests) | 2026-12-12 | [VeriSpecGen](https://arxiv.org/abs/2604.10392) |
| AuXSpec-27B-RL | Open | 84.5 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| Claude-Opus-5 | Closed | 77.8 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| AuXSpec-9B-RL | Open | 73.7 | — | 1 | 16384 | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| VeriSpecGen (Claude Sonnet 4.5) | Closed | 72 | — | 1 | 10k | iterative refinement (requirement-traced tests) | 2026-12-12 | [VeriSpecGen](https://arxiv.org/abs/2604.10392) |
| Kimi-K3 | — | 69.2 | — | 1 | — | direct generation | 2026-12-12 | [AuXSpec](https://arxiv.org/abs/2611.21421) |
| VeriSpecGen (Qwen3-Coder-480B-A35B) | Open | 68.5 | — | 1 | 10k | iterative refinement (requirement-traced tests) | 2026-12-12 | [VeriSpecGen](https://arxiv.org/abs/2604.10392) |
| Claude Sonnet 5 | Closed | 63.5 | — | 1 | — | direct generation (single shot) | 2026-12-12 | [Eliciting Specifications: When Does Intera…](https://arxiv.org/abs/2610.22382) |
| Claude Sonnet 4.6 | Closed | 60.3 | — | 1 | — | direct generation (single shot) | 2026-12-12 | [Eliciting Specifications: When Does Intera…](https://arxiv.org/abs/2610.22382) |
| Gemini 3.8 Flash | Closed | 59.8 | — | 1 | — | direct generation (single shot) | 2026-12-12 | [Eliciting Specifications: When Does Intera…](https://arxiv.org/abs/2610.22382) |
| GPT-5.6 | Closed | 59.3 | — | 1 | — | direct generation (single shot) | 2026-12-12 | [Eliciting Specifications: When Does Intera…](https://arxiv.org/abs/2610.22382) |
| o3 | Closed | 52.3 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| o4-mini | Closed | 51 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Claude Opus 4.0 | Closed | 47.6 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Claude Sonnet 3.7 | Closed | 45.6 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |

### Verina · end to end

Code, specification and proof all correct for the same task, pass@1.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| o4-mini | Closed | 3.2 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| o3 | Closed | 3.2 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| GPT-4.1 | Closed | 2.7 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Gemini 2.5 Flash (preview 04-17) | Closed | 2.1 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Claude Sonnet 3.7 | Closed | 1.6 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| GPT-4o | Closed | 1.1 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| GPT-4o-mini | Closed | 0.5 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| DeepSeek-V3-0324 | Open | 0.5 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Claude Opus 4.0 | Closed | 0 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |
| Qwen3-235B-A22B-FP8 | Open | 0 | — | 1 | 10k | Whole proof | 2026-12-12 | [VERINA](https://arxiv.org/abs/2505.23135) |

### Verina · code and proof

Write an implementation and its correctness proof against the given specification.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code (Claude Opus 4.8, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 4.8, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Claude Code (Claude Opus 5, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 5, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Claude Code (Claude Fable 5, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Fable 5, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Codex (GPT-5.6 Sol, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol, high effort) | Closed | 100 | 189/189 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.4) | Closed | 99.47 | 188/189 | 1 | — | Agent | 2026-12-12 | [Maestro](https://arxiv.org/abs/2610.25920) |
| IDS (Codex, GPT-5.4) | Closed | 93.12 | 176/189 | — | — | Agent | 2026-12-12 | [Inductive Deductive Synthesis](https://arxiv.org/abs/2605.23109) |
| Claude Code (Claude Opus 4.6) | Closed | 78.84 | 149/189 | — | — | Agent | 2026-12-12 | [Inductive Deductive Synthesis](https://arxiv.org/abs/2605.23109) |
| P3 (Codex-GPT-5.5) | Closed | 77.2 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Claude-Opus-4.7) | Closed | 74.6 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Claude-Sonnet-4.6) | Closed | 73 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Codex-GPT-5.5) | Closed | 72 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Gemini-3-Pro) | Closed | 72 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| Codex (GPT-5.4) | Closed | 71.96 | 136/189 | — | — | Agent | 2026-12-12 | [Inductive Deductive Synthesis](https://arxiv.org/abs/2605.23109) |
| PLAIN (Claude-Opus-4.7) | Closed | 68.8 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Claude-Opus-4.7) | Closed | 68.3 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Codex-GPT-5.5) | Closed | 67.7 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Claude-Sonnet-4.6) | Closed | 64 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Claude-Sonnet-4.6) | Closed | 61.9 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Gemini-3-Pro) | Closed | 60.8 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Gemini-3-Pro) | Closed | 59.3 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |

### CLEVER · end to end

161 tasks from [CLEVER](https://github.com/trishullab/clever): certify both the specification and the implementation.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code (Claude Opus 4.6), agentic proving | Closed | 36.646 | 59/161 | — | — | Agent | 2026-12-12 | [CLEVER Leaderboard](https://trishullab.github.io/clever/leaderboard.html) |
| Codex CLI + GPT-5.4 | Closed | 34.8 | 56/161 | — | — | Agent | 2026-12-12 | [Isomorphism Is Not Enough: An Agentic Audi…](https://arxiv.org/abs/2605.23772) |
| Claude Code + Claude Opus 4.6 | Closed | 34.2 | 55/161 | — | — | Agent | 2026-12-12 | [Isomorphism Is Not Enough: An Agentic Audi…](https://arxiv.org/abs/2605.23772) |
| OpenHands + Kimi K2.5 | Open | 21.7 | 35/161 | — | — | Agent | 2026-12-12 | [Isomorphism Is Not Enough: An Agentic Audi…](https://arxiv.org/abs/2605.23772) |
| o4-mini | Closed | 0.621 | 1/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| Claude-3.7 | Closed | 0.621 | 1/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| DeepSeek-R1 | Open | 0.621 | 1/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| GPT-4o + COPRA | Closed | 0.621 | 1/161 | — | — | Tree search | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| Claude-3.7 + COPRA | Closed | 0.621 | 1/161 | — | — | Tree search | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| GPT-OSS-20B + COPRA | Open | 0.621 | 1/161 | — | — | Tree search | 2026-12-12 | [CLEVER Leaderboard](https://trishullab.github.io/clever/leaderboard.html) |
| GPT-4o | Closed | 0 | 0/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| GPT-5-mini + Kimina-Prover-7B (hybrid) | Closed | 0 | 0/161 | — | — | GPT-5-mini generation + Kimina-Prover proofs | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |

### CLEVER · implementation

Prove the generated implementation correct against the reference specification.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Codex CLI + GPT-5.4 | Closed | 65.2 | 105/161 | 1 | — | Agent | 2026-12-12 | [Isomorphism Is Not Enough: An Agentic Audi…](https://arxiv.org/abs/2605.23772) |
| Claude Code + Claude Opus 4.6 | Closed | 64.6 | 104/161 | 1 | — | Agent | 2026-12-12 | [Isomorphism Is Not Enough: An Agentic Audi…](https://arxiv.org/abs/2605.23772) |
| Claude Code (Claude Opus 4.6), agentic proving | Closed | 64.596 | 104/161 | — | — | Agent | 2026-12-12 | [CLEVER Leaderboard](https://trishullab.github.io/clever/leaderboard.html) |
| OpenHands + Kimi K2.5 | Open | 47.8 | 77/161 | 1 | — | Agent | 2026-12-12 | [Isomorphism Is Not Enough: An Agentic Audi…](https://arxiv.org/abs/2605.23772) |
| Claude-3.7 + COPRA | Closed | 8.696 | 14/161 | — | — | Tree search | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| DeepSeek-R1 | Open | 5.559 | 9/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| GPT-OSS-20B + COPRA | Open | 4.969 | 8/161 | — | — | Tree search | 2026-12-12 | [CLEVER Leaderboard](https://trishullab.github.io/clever/leaderboard.html) |
| GPT-4o + COPRA | Closed | 3.727 | 6/161 | — | — | Tree search | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| o4-mini | Closed | 1.863 | 3/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| Claude-3.7 | Closed | 1.863 | 3/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| GPT-4o | Closed | 0.621 | 1/161 | — | — | Whole proof | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |
| GPT-5-mini + Kimina-Prover-7B (hybrid) | Closed | 0.621 | 1/161 | — | — | GPT-5-mini generation + Kimina-Prover proofs | 2026-12-12 | [CLEVER](https://arxiv.org/abs/2505.13938) |

### CLEVER · proof only, generated code

Proof only, on implementations another model wrote (GPT-5.2 in the Goedel-Code-Prover paper, GPT-5.6 Sol in CoCo-Prover), so this is not CLEVER’s own task. Rows are marked by source.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CoCo-Prover (GPT-5.6-Terra) | Closed | 100 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| CoCo-Prover (Gemini-3.5-Flash) | Closed | 100 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Humanize (GPT-5.6-Terra) | Closed | 97.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Humanize (Gemini-3.5-Flash) | Closed | 97.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| CoCo-Prover (DeepSeek-V4-Flash) | — | 96.9 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (Gemini CLI) (Gemini-3.5-Flash) | Closed | 94.4 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (Codex) (GPT-5.6-Terra) | Closed | 91.9 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Humanize (DeepSeek-V4-Flash) | — | 91.9 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Ax-Prover-Base (GPT-5.6-Terra) | Closed | 89.4 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Ax-Prover-Base (Gemini-3.5-Flash) | Closed | 85.7 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (DeepSeek Harness) (DeepSeek-V4-Flash) | — | 78.9 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Ax-Prover-Base (DeepSeek-V4-Flash) | — | 73.9 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Goedel-Code-Prover-8B | Open | 54 | 87/161 | — | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Goedel-Prover-V2-32B | Open | 25.5 | 41/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| DeepSeek-Prover-V2-671B | Open | 24.8 | 40/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| BFS-Prover-V2-32B | Open | 24.8 | 40/161 | 128 | — | Tree search | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| GPT-5.3-Codex | Closed | 23.6 | 38/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Kimina-Prover-72B | Open | 23 | 37/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Gemini-3-Flash | Closed | 21.1 | 34/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| GPT-5.2-Pro | Closed | 18 | 29/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| DeepSeek-V3.2-Speciale | Open | 14.9 | 24/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Claude-Opus-4.6 | Closed | 11.2 | 18/161 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |

### AlgoVeri

77 algorithm verification tasks from [AlgoVeri](https://github.com/haoyuzhao123/algoveri), Lean part. The “full mark” rows also pass an LLM check against spec gaming.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Eureka (DeepSeek-V4.1-Flash) | Open | 100 | 77/77 | — | — | Agent | 2026-12-12 | [Eureka](https://arxiv.org/abs/2611.41292) |
| Maestro (Claude Opus 5, high effort) | Closed | 98.7 | 76/77 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 4.8, high effort) | Closed | 97.4 | 75/77 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Fable 5, high effort) | Closed | 97.4 | 75/77 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol, high effort) | Closed | 97.4 | 75/77 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| P3 (Claude-Opus-4.7) | Closed | 48.1 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Codex-GPT-5.5) | Closed | 44.2 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Claude-Sonnet-4.6) | Closed | 40.3 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Claude-Opus-4.7) | Closed | 40.3 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| GPT-OSS-120B | Open | 14.29 | — | 10 | — | Generate + repair | 2026-12-12 | [AlgoVeri](https://arxiv.org/abs/2602.09464) |
| GPT-5.3 Codex | Closed | 11.69 | — | 1 | — | Generate + repair | 2026-12-12 | [AlgoVeri](https://arxiv.org/abs/2602.09464) |
| Gemini-3 Flash (gemini-3-flash-preview) | Closed | 7.79 | — | 1 | — | Generate + repair | 2026-12-12 | [AlgoVeri](https://arxiv.org/abs/2602.09464) |
| GPT-OSS-120B | Open | 7.01 | — | 1 | — | Generate + repair | 2026-12-12 | [AlgoVeri](https://arxiv.org/abs/2602.09464) |
| Qwen3-235B-A22B-Instruct-2507 | Open | 6.49 | — | 10 | — | Generate + repair | 2026-12-12 | [AlgoVeri](https://arxiv.org/abs/2602.09464) |
| Qwen3-235B-A22B-Instruct-2507 | Open | 3.77 | — | 1 | — | Generate + repair | 2026-12-12 | [AlgoVeri](https://arxiv.org/abs/2602.09464) |

### AlgoVeri · proof only, generated code

Proof only, on implementations another model wrote. Not AlgoVeri’s own task.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CoCo-Prover (DeepSeek-V4-Flash) | — | 93.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| CoCo-Prover (GPT-5.6-Terra) | Closed | 89.6 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Humanize (GPT-5.6-Terra) | Closed | 85.7 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Ax-Prover-Base (GPT-5.6-Terra) | Closed | 81.8 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Humanize (Gemini-3.5-Flash) | Closed | 80.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| CoCo-Prover (Gemini-3.5-Flash) | Closed | 80.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (DeepSeek Harness) (DeepSeek-V4-Flash) | — | 79.2 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Ax-Prover-Base (Gemini-3.5-Flash) | Closed | 76.6 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (Gemini CLI) (Gemini-3.5-Flash) | Closed | 71.4 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (Codex) (GPT-5.6-Terra) | Closed | 67.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Humanize (DeepSeek-V4-Flash) | — | 66.2 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Goedel-Code-Prover-8B | Open | 62.3 | 48/77 | — | — | Agent | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Ax-Prover-Base (DeepSeek-V4-Flash) | — | 58.4 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| DeepSeek-Prover-V2-671B | Open | 23.4 | 18/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Goedel-Prover-V2-32B | Open | 22.1 | 17/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| BFS-Prover-V2-32B | Open | 20.8 | 16/77 | 128 | — | Tree search | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Kimina-Prover-72B | Open | 19.5 | 15/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| GPT-5.2-Pro | Closed | 18.2 | 14/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| GPT-5.3-Codex | Closed | 14.3 | 11/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Claude-Opus-4.6 | Closed | 11.7 | 9/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| Gemini-3-Flash | Closed | 11.7 | 9/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |
| DeepSeek-V3.2-Speciale | Open | 5.2 | 4/77 | 128 | — | Whole proof | 2026-12-12 | [Goedel-Code-Prover](https://arxiv.org/abs/2603.19329) |

### NTP4VC

The Lean track of NTP4VC: 600 verification conditions from real programs.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code (Claude Opus 5, high effort) | Closed | 98.17 | 589/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 5, high effort) | Closed | 98.17 | 589/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Claude Code (Claude Fable 5, high effort) | Closed | 98.17 | 589/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Fable 5, high effort) | Closed | 98 | 588/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Codex (GPT-5.6 Sol, high effort) | Closed | 98 | 588/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (GPT-5.6 Sol, high effort) | Closed | 98 | 588/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Maestro (Claude Opus 4.8, high effort) | Closed | 97.67 | 586/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| Eureka (DeepSeek-V4.1-Flash) | Open | 97.5 | 585/600 | — | — | Agent | 2026-12-12 | [Eureka](https://arxiv.org/abs/2611.41292) |
| Claude Code (Claude Opus 4.8, high effort) | Closed | 95.67 | 574/600 | 1 | — | Agent | 2026-12-12 | [Maestro: Agentic Formal Proof Development …](https://arxiv.org/abs/2610.25920) |
| DeepSeek-Prover-V2-671B | Open | 3 | — | 8 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| DeepSeek-Prover-V2-671B | Open | 2.17 | — | 4 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Goedel-Prover-V2-32B | Open | 2.17 | — | 8 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| DeepSeek-Prover-V2-671B | Open | 1.67 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| DeepSeek-V3.1 | Open | 1.67 | — | 8 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Goedel-Prover-V2-32B | Open | 1.17 | — | 4 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Qwen3-32B | Open | 1.17 | — | 8 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| DeepSeek-V3.1 | Open | 1 | — | 4 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Qwen3-235B-A22B | Open | 1 | — | 4 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Qwen3-235B-A22B | Open | 1 | — | 8 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Qwen3-32B | Open | 0.83 | — | 4 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Qwen3-235B-A22B | Open | 0.67 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| GPT-o4-mini-high | Closed | 0.5 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| DeepSeek-V3.1 | Open | 0.5 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Goedel-Prover-V2-32B | Open | 0.5 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| Qwen3-32B | Open | 0.33 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| K2-Think | Open | 0 | — | 1 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| K2-Think | Open | 0 | — | 4 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |
| K2-Think | Open | 0 | — | 8 | 32k | Whole proof | 2026-12-12 | [NTP4VC](https://arxiv.org/abs/2601.18944) |

### VeriSoftBench

Repository-level verification tasks from [VeriSoftBench](https://github.com/utopia-group/VeriSoftBench), on the 100-task subset that most systems report.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Code (Claude Opus 5, xhigh) | Closed | 100 | 100/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| FORALL-LEAN-AGENT + Claude Code (Claude Opus 5, xhigh) | Closed | 100 | 100/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| FORALL-LEAN-AGENT + Claude Code (Claude Opus 5, low) | Closed | 100 | 100/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| FORALL-LEAN-AGENT + Claude Code (Fable 5, low) | Closed | 100 | 100/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| FORALL-LEAN-AGENT + Codex (GPT-5.6 Sol, low) | Closed | 100 | 100/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| FORALL-LEAN-AGENT + Codex (GPT-5.6 Sol, xhigh) | Closed | 100 | 100/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Emergence AI | Closed | 99 | — | — | — | Agent | 2026-12-12 | [VeriSoftBench leaderboard](https://utopia-group.github.io/VeriSoftBench/) |
| Claude Code (Claude Opus 5, low) | Closed | 99 | 99/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Codex (GPT-5.6 Sol, xhigh) | Closed | 97 | 97/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Claude Code (Fable 5, low) | Closed | 96 | 96/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Aleph Prover (Logical Intelligence) | Closed | 94 | — | — | — | Agent | 2026-12-12 | [Logical Intelligence blog](https://logicalintelligence.com/blog/aleph-leading-benchmarks) |
| Codex (GPT-5.6 Sol, low) | Closed | 93 | 93/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Numina-Lean-Agent (Fable 5, low) | Closed | 86 | 86/100 | 1 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Forall (Astrio) | Closed | 85 | — | — | — | Agent | 2026-12-12 | [VeriSoftBench leaderboard](https://utopia-group.github.io/VeriSoftBench/) |
| FORALL-LEAN-AGENT + OpenCode (GPT-5.6 Sol, low) | Closed | 70 | 70/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Aristotle (Harmonic) | Closed | 69 | — | — | — | Agent | 2026-12-12 | [VeriSoftBench](https://arxiv.org/abs/2602.18307) |
| OpenCode (GPT-5.6 Sol, low) | Closed | 67 | 67/100 | 8 | — | Agent | 2026-12-12 | [FORALL-LEAN-AGENT](https://arxiv.org/abs/2610.00885) |
| Gemini-3-Pro | Closed | 65 | — | 8 | — | Whole proof + self-correction | 2026-12-12 | [VeriSoftBench](https://arxiv.org/abs/2602.18307) |

### Vericoding

Code plus proof from a formal specification, all 2,361 Lean tasks of the vericoding benchmark.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-5 | Closed | 17.9 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| claude-sonnet-4 | Closed | 11.9 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| gemini-2.5-pro | Closed | 10.9 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| claude-opus-4.1 | Closed | 10.7 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| gpt-5-mini | Closed | 5.7 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| grok-code | Closed | 4.2 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| glm-4.5 | Open | 1.6 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| gemini-2.5-flash | Closed | 0.7 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| deepseek-chat-v3.1 | Open | 0 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |

### FVAPPS

[FVAPPS](https://github.com/quinn-dougherty/fvapps): 4,006 programming problems with Lean specifications, as run in the vericoding benchmark.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| gpt-5 | Closed | 38 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| gemini-2.5-pro | Closed | 12.7 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| gpt-5-mini | Closed | 6.2 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| claude-opus-4.1 | Closed | 6.1 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| grok-code | Closed | 4.5 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| claude-sonnet-4 | Closed | 4 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| glm-4.5 | Open | 1.7 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| gemini-2.5-flash | Closed | 0.1 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |
| deepseek-chat-v3.1 | Open | 0.1 | — | — | — | Generate + repair | 2026-12-12 | [A benchmark for vericoding](https://arxiv.org/abs/2509.22908) |

### Ethereum Verification Benchmark

Smart-contract proofs against a fixed contract model and specification, from the [LFG Labs leaderboard](https://github.com/lfglabs-dev/ethereum-verification-benchmark) (50-task panel).

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| claude-opus-5.5 | Closed | 54 | 27/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| gemini-4-argon | Closed | 54 | 27/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| gpt-6-astra | Closed | 46 | 23/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| gpt-6.1-sol | Closed | 44 | 22/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| muse-wonder-1.0 | Closed | 38 | 19/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| gpt-6-luna | Closed | 24 | 12/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| glm-5.3 | Open | 24 | 12/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| muse-spark-1.3 | Closed | 22 | 11/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| minimax-m4 | — | 22 | 11/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| grok-4.7 | Closed | 18 | 9/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| mistral-small | — | 8 | 4/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| mistral-medium | Closed | 6 | 3/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |
| leanstral-1.5 (labs-leanstral-1-5-1) | Open | 4 | 2/50 | — | — | Agent | 2026-12-12 | [Ethereum Verification Benchmark leaderboar…](https://lfglabs.dev/benchmark) |

### Vero · proof only

43 instances from [Vero](https://github.com/sunblaze-ucb/vero); an instance counts when every specification is proved.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CoCo-Prover (Gemini-3.5-Flash) | Closed | 60.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Codex v0.140.0 + GPT-5.5 (xhigh) | Closed | 58.14 | 25/43 | 1 | — | Agent | 2026-12-12 | [Vero](https://arxiv.org/abs/2608.13522) |
| CoCo-Prover (GPT-5.6-Terra) | Closed | 53.5 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Claude Code v2.1.191 + Claude Opus 4.8 (xhigh) | Closed | 23.26 | 10/43 | 1 | — | Agent | 2026-12-12 | [Vero](https://arxiv.org/abs/2608.13522) |
| CoCo-Prover (DeepSeek-V4-Flash) | — | 14 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Codex v0.140.0 + GPT-5.5 (mid) | Closed | 13.95 | 6/43 | 1 | — | Agent | 2026-12-12 | [Vero](https://arxiv.org/abs/2608.13522) |
| Coding Agent (Gemini CLI) (Gemini-3.5-Flash) | Closed | 7 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Claude Code v2.1.191 + Claude Sonnet 5 (xhigh) | Closed | 4.65 | 2/43 | 1 | — | Agent | 2026-12-12 | [Vero](https://arxiv.org/abs/2608.13522) |
| Coding Agent (Codex) (GPT-5.6-Terra) | Closed | 2.3 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |
| Coding Agent (DeepSeek Harness) (DeepSeek-V4-Flash) | — | 0 | — | — | — | Agent | 2026-12-12 | [CoCo-Prover](https://arxiv.org/abs/2610.09681) |

## Proof engineering

Work inside a real Lean repository: edits to Mathlib, project context, whole libraries.

### FLTEval

Tasks taken from pull requests to the [Fermat’s Last Theorem project](https://github.com/mistralai/FLTEval). Mistral’s March table gives no k for most rows.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Leanstral 1.5 | Open | 43.2 | — | 8 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) |
| Claude Opus 4.6 | Closed | 39.6 | — | — | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Leanstral-2603 (Leanstral 119B-A6B) | Open | 31.9 | — | 16 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Leanstral-2603 (Leanstral 119B-A6B) | Open | 31 | — | 8 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Leanstral-2603 (Leanstral 119B-A6B) | Open | 29.3 | — | 4 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Leanstral 1.5 | Open | 28.9 | — | 1 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral 1.5](https://mistral.ai/news/leanstral-1-5/) |
| Leanstral-2603 (Leanstral 119B-A6B) | Open | 26.3 | — | 2 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Qwen3.5-397B-A17B | Open | 25.4 | — | 4 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Claude Sonnet 4.6 | Closed | 23.7 | — | — | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Claude Haiku 4.5 | Closed | 23 | — | — | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Leanstral-2603 (Leanstral 119B-A6B) | Open | 21.9 | — | 1 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| Kimi-K2.5-1T-A32B | Open | 20.1 | — | 4 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |
| GLM5-744B-A40B | Open | 16.6 | — | 4 | — | Agent | 2026-12-12 | [Mistral blog: Leanstral](https://mistral.ai/news/leanstral/) |

### APE-Bench

Mathlib edit tasks from [APE-Bench](https://github.com/xinhjBrant/APE-Bench), v3 instantiation on January 2026 commits; a patch must compile and pass a semantic judge.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| APE-Agent (Gemini 3 Flash) | Closed | 47 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| Codex CLI (Gemini 3 Flash) | Closed | 32 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| APE-Agent (GPT-5.2) | Closed | 27 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| Claude Code (Gemini 3 Flash) | Closed | 27 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| APE-Agent (Gemini 3 Pro) | Closed | 24 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| Codex CLI (GPT-5.2) | Closed | 11 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| Claude Code (GPT-5.2) | Closed | 10 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| Claude Code (Gemini 3 Pro) | Closed | 8 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |
| Codex CLI (Gemini 3 Pro) | Closed | 1 | — | — | — | Agent | 2026-12-12 | [APE-Bench](https://arxiv.org/abs/2504.19110) |

### miniCTX

Theorems that depend on their surrounding project context, from [miniCTX](https://huggingface.co/datasets/l3lab/miniCTX) (test, average over splits).

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| File tuning (DeepSeek-Coder-1.3b) | Open | 35.94 | — | — | — | Tree search | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |
| File tuning (DeepSeek-Coder-1.3b) + premise | Open | 30.21 | — | — | — | Tree search | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |
| GPT-4o (full proof) + context | Closed | 27.08 | — | 8 | — | Whole proof | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |
| GPT-4o (full proof) + context + premise | Closed | 26.82 | — | 8 | — | Whole proof | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |
| State-tactic tuning (DeepSeek-Coder-1.3b) | Open | 19.53 | — | — | — | Tree search | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |
| State-tactic prompting (Llemma-7b) | Open | 14.58 | — | — | — | Tree search | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |
| GPT-4o (full proof) | Closed | 11.72 | — | 8 | — | Whole proof | 2026-12-12 | [miniCTX](https://arxiv.org/abs/2408.03350) |

### miniCTX-v2

The newer miniCTX release: theorems from real projects added after the models’ training cutoff. Recent results report this version rather than v1.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Compiler-guided adaptive proof search (Gemini-2.5-Flash + DeepSeek-Prover-V2-7B) | Closed | 52.86 | — | — | — | Whole proof | 2026-12-12 | [Compiler-Guided Adaptive Proof Search](https://arxiv.org/abs/2608.18084) |
| DeepSeek-Prover-V2-7B | Open | 46.72 | — | 16 | — | Whole proof | 2026-12-12 | [Compiler-Guided Adaptive Proof Search](https://arxiv.org/abs/2608.18084) |
| Gemini-2.5-Flash | Closed | 44.18 | — | 16 | — | Whole proof | 2026-12-12 | [Compiler-Guided Adaptive Proof Search](https://arxiv.org/abs/2608.18084) |

### Lean4Commit0

Implement and verify 108 Lean libraries from scratch.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P3 (Claude-Opus-4.7) | Closed | 22.2 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Codex-GPT-5.5) | Closed | 18.5 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Claude-Sonnet-4.6) | Closed | 17.6 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Claude-Opus-4.7) | Closed | 17.6 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| P3 (Gemini-3-Pro) | Closed | 15.7 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Claude-Opus-4.7) | Closed | 13.9 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| Plan-Seq (Claude-Opus-4.7) | Closed | 13.9 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Codex-GPT-5.5) | Closed | 13 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Claude-Sonnet-4.6) | Closed | 13 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Codex-GPT-5.5) | Closed | 11.1 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| SEQ (Gemini-3-Pro) | Closed | 11.1 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Claude-Sonnet-4.6) | Closed | 10.2 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |
| PLAIN (Gemini-3-Pro) | Closed | 9.3 | — | 1 | — | Agent | 2026-12-12 | [P^3](https://arxiv.org/abs/2608.09277) |

## Autoformalization

Natural language to Lean statements. Every paper judges equivalence its own way (BEq+, an LLM judge, human review), so each setting here is one paper’s table and its metric is in the name.

### ProofNet# · BEq+

BEq+ counts a generated statement only when it is provably equivalent to the reference (both directions closed by a fixed tactic budget). 186 ProofNet# test statements, from Poiroux et al.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-4o | Closed | 23.4 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| GPT-4o | Closed | 18.5 | — | 1 | — | 12-shot prompting | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B | Open | 17.9 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| GPT-4-Turbo | Closed | 16.8 | — | 1 | — | 12-shot prompting | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-34B | Open | 14.7 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B (fine-tuned on Lean Workbook) | — | 10.2 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B | Open | 9.2 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B (fine-tuned on MMA) | — | 8.1 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-34B | Open | 7.1 | — | 1 | — | 12-shot prompting | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B (fine-tuned on Lean Workbook) | — | 6.5 | — | 1 | — | fine-tuned, greedy | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B | Open | 6.5 | — | 1 | — | 12-shot prompting | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B (fine-tuned on MMA) | — | 4.3 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B | Open | 3.3 | — | 1 | — | 12-shot prompting | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B (fine-tuned on MMA) | — | 1.1 | — | 1 | — | fine-tuned, greedy | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B (fine-tuned on MMA) | — | 0.5 | — | 1 | — | fine-tuned, greedy | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |

### RLM25 · BEq+

The same BEq+ check on 619 statements taken from real Lean research projects ([RLM25](https://github.com/augustepoiroux/RLMEval)), from Poiroux et al.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Llemma-34B | Open | 33.4 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| GPT-4o | Closed | 31.6 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-34B | Open | 30.3 | — | 1 | — | in-file context prompt, proofs removed | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B | Open | 28.8 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| GPT-4o | Closed | 24.56 | — | 1 | — | in-file context prompt, proofs removed | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B | Open | 24.16 | — | 1 | — | in-file context prompt, proofs removed | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B | Open | 23.9 | — | — | — | Best of 50 samples, picked by a filter | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B (fine-tuned on Lean Workbook) | — | 23.55 | — | 1 | — | in-file context prompt, proofs removed, fine-tuned | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B (fine-tuned on MMA) | — | 22.63 | — | 1 | — | in-file context prompt, proofs removed, fine-tuned | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B | Open | 20.29 | — | 1 | — | in-file context prompt, proofs removed | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B (fine-tuned on MMA) | — | 19.24 | — | 1 | — | in-file context prompt, proofs removed, fine-tuned | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-7B | Open | 2.78 | — | 1 | — | 12-shot, natural-language statement only (no file context) | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| GPT-4o | Closed | 1.5 | — | 1 | — | 12-shot, natural-language statement only (no file context) | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llemma-34B | Open | 0.79 | — | 1 | — | 12-shot, natural-language statement only (no file context) | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |
| Llama3-8B | Open | 0.4 | — | 1 | — | 12-shot, natural-language statement only (no file context) | 2026-12-12 | [Poiroux et al.](https://arxiv.org/abs/2406.07222) |

### FormalMATH-Lite · compile + LLM judge

The statement must compile and two LLM judges must agree it says the same as the problem. One paper’s table (ATF), so the rows share a judge.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ATF-8B-Distilled | — | 99.52 | — | 16 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 99.52 | — | 16 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 99.27 | — | 8 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 98.82 | — | 8 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 98.8 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 97.68 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 97.13 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 96.23 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 94.51 | — | 1 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 93.54 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 91.12 | — | 1 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 90.67 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 90.67 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 90.63 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 88.22 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 86.81 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 85.41 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 83.06 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 73.11 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 69.72 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 64.77 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |

### ProverBench · compile + LLM judge

Same protocol and paper (ATF) on 230 ProverBench statements.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ATF-32B | — | 98.7 | — | 16 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 98.2 | — | 8 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 97.83 | — | 16 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 97.24 | — | 8 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 95.22 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 94.78 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 94.27 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 94.03 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 89.78 | — | 1 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 85.16 | — | 1 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 79.7 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 79.57 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 78.64 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 74.71 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 73.91 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 69.13 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 68.59 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 65.51 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 49.7 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 45.95 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 45.16 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |

### CombiBench · compile + LLM judge

Same protocol and paper (ATF) on the 100 CombiBench statements.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ATF-32B | — | 96 | — | 16 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 92.22 | — | 8 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 87 | — | 16 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 81.88 | — | 8 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 79 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 70.58 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 66 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-32B | — | 65.38 | — | 1 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 57.78 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| ATF-8B-Distilled | — | 51.69 | — | 1 | — | Agent | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 51 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 46.1 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 44 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-32B | Open | 36.25 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 36.17 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Goedel-Formalizer-V2-8B | Open | 31.44 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 30 | — | 16 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 26.56 | — | 8 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-32B | Open | 25.5 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| StepFun-Formalizer-7B | Open | 16.5 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |
| Kimina-Autoformalizer-7B | Open | 14 | — | 1 | — | released formalizer | 2026-12-12 | [ATF](https://arxiv.org/abs/2510.06857) |

### FATE-H · compile + LLM judge @8

Graduate algebra statements: compiles and a gpt-oss-120b judge accepts at least one of 8 samples. From the MathForm paper.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen3.7-Plus | — | 77 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| DeepSeek-V4-Pro | Open | 68 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| MathForm-8B | Open | 63 | — | 8 | — | retrieval-planned, verification-guided formalizer (SFT + RL) | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| MathForm-8B-SFT | — | 58 | — | 8 | — | retrieval-planned, verification-guided formalizer (SFT) | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| ReForm-8B | — | 53 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| ReForm-32B | — | 52 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Goedel-Formalizer-V2-32B | Open | 48 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Goedel-Formalizer-V2-8B | Open | 44 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Qwen3-235B-A22B-Thinking-2507 | Open | 30 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Qwen3-32B | Open | 19 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| StepFun-Formalizer-32B | Open | 17 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Herald-Translator-7B | Open | 15 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| StepFun-Formalizer-7B | Open | 12 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Kimina-Autoformalizer-7B | Open | 8 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Mathesis-Autoformalizer-HPO-7B | Open | 4 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| DeepSeek-R1-0528-Qwen3-8B | Open | 4 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Qwen3-8B | Open | 3 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |

### FATE-X · compile + LLM judge @8

The same check on the research-level FATE-X statements, from the MathForm paper.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Qwen3.7-Plus | — | 48 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| MathForm-8B | Open | 37 | — | 8 | — | retrieval-planned, verification-guided formalizer (SFT + RL) | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| DeepSeek-V4-Pro | Open | 33 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| ReForm-32B | — | 25 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| MathForm-8B-SFT | — | 25 | — | 8 | — | retrieval-planned, verification-guided formalizer (SFT) | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| ReForm-8B | — | 21 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Qwen3-235B-A22B-Thinking-2507 | Open | 18 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Goedel-Formalizer-V2-32B | Open | 13 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Goedel-Formalizer-V2-8B | Open | 8 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| StepFun-Formalizer-32B | Open | 7 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Qwen3-32B | Open | 7 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Herald-Translator-7B | Open | 6 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Kimina-Autoformalizer-7B | Open | 5 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| StepFun-Formalizer-7B | Open | 4 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Mathesis-Autoformalizer-HPO-7B | Open | 3 | — | 8 | — | released specialized autoformalizer | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| DeepSeek-R1-0528-Qwen3-8B | Open | 1 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |
| Qwen3-8B | Open | 0 | — | 8 | — | prompted general-purpose LLM | 2026-12-12 | [MathForm](https://arxiv.org/abs/2608.14221) |

### AutoFormBench

Agentic formalization of 72 advanced results from [AutoFormBench](https://github.com/facebookresearch/autoformbench), counted when the formal proof is verified.

| System | Weights | Score (%) | Solved | pass@k | Max tokens per attempt | Method | Checked | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-6 Astra | Closed | 82.4 | 281/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| GPT-5.6 Sol | Closed | 62.5 | 45/72 | 3 | — | Agent | 2026-12-12 | [AutoformBench](https://arxiv.org/abs/2611.33165) |
| Claude Opus 5 | Closed | 61.9 | 211/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| GPT-5.6 Sol | Closed | 58.9 | 201/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| Gemini 3.7 Flash | Closed | 54.17 | 39/72 | 3 | — | Agent | 2026-12-12 | [AutoformBench](https://arxiv.org/abs/2611.33165) |
| Claude Fable 5 | Closed | 53.1 | 181/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| DeepSeek V4.1 Flash | Open | 52.8 | 180/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| Gemini 3.7 Flash | Closed | 52.5 | 179/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| Kimi K3 | Open | 48.4 | 165/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| Claude Sonnet 5 | Closed | 44.6 | 152/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |
| Claude Opus 4.8 | Closed | 44 | 150/341 | 1 | — | Informal + formal | 2026-12-12 | [facebookresearch/autoformbench README lead…](https://github.com/facebookresearch/autoformbench) |

[Contribute](../CONTRIBUTING.md) · [All topics](../README.md)
