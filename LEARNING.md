# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Not captured yet. Ask the learner why they are learning AI engineering and what they want to build by the end.

Working setup: WSL distro `Ubuntu-24.04` on C:, user `poweruser`, repo at `~/code/ai-engineering-from-scratch-abdul`, branch `my-progress`, own work under `my-work/`. Hardware: NVIDIA GeForce RTX 3080 Laptop GPU (16 GB VRAM, compute capability 8.6), PyTorch 2.6.0+cu124 in `.venv` (Python 3.12), Node 22. Rebuilt and GPU-checked on 2026-11-27, after the D: drive failure on 2026-11-19.

## Placement
- Date: 2026-11-19
- Score: self-selected
- Entry point: Phase 0: Setup & Tooling
- Pace: not stated yet

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Do | 16 |
| 1 | Math Foundations | Do | 23 |
| 2 | ML Fundamentals | Do | 26 |
| 3 | Deep Learning Core | Do | 15 |
| 4 | Computer Vision | Do | 27 |
| 5 | NLP — Foundations to Advanced | Do | 30 |
| 6 | Speech & Audio | Do | 18 |
| 7 | Transformers Deep Dive | Do | 14 |
| 8 | Generative AI | Do | 14 |
| 9 | Reinforcement Learning | Do | 13 |
| 10 | LLMs from Scratch | Do | 26 |
| 11 | LLM Engineering | Do | 19 |
| 12 | Multimodal AI | Do | 65 |
| 13 | Tools & Protocols | Do | 76 |
| 14 | Agent Engineering | Do | 55 |
| 15 | Autonomous Systems | Do | 20 |
| 16 | Multi-Agent & Swarms | Do | 28 |
| 17 | Infrastructure & Production | Do | 34 |
| 18 | Ethics, Safety & Alignment | Do | 31 |
| 19 | Capstone Projects | Do | 620 |

Total for Do phases: ~1170 hours.

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-11-17 | 00/01-dev-environment | 3/3 | Hello world in Python, TypeScript and Rust under `my-work/phase0/01-hello/`, committed as f1c6a545. Julia (Exercise 3) skipped by choice. |
| 2026-11-17 | 00/02-git-and-collaboration | 3/3 | Exercises covered by the existing fork, branch and `.gitignore`; no files under `my-work/` for it. |
| 2026-11-28 | 00/03-gpu-setup-and-cloud | 3/3 | Work in `my-work/phase0/03-gpu/`. Exercise 1 code written and run by the tutor at my request: GPU 10-12x faster on the first multiply, about 54x after warm-up. Exercise 2 (Colab) skipped, local GPU. Exercise 3 answered by me. New to PyTorch: explain code from zero. |
| 2026-11-28 | 00/04-apis-and-keys | 2/3 | I know much of this as a developer. Code in `my-work/phase0/04-apis/` written by the tutor at my request. Exercise 3 (run by the tutor): fake key gave 401 `authentication_error`. Exercises 1 and 2 done 2026-11-29 (run by the tutor with my key): SDK and raw HTTP both worked, 18 tokens in and 73 out each; same fields, SDK gives objects and raw HTTP gives dicts. |
| 2026-12-11 | 00/05-jupyter-notebooks | 2/3 | Notebooks in `my-work/phase0/05-jupyter/`, done by me: ex1 NumPy about 12x faster than a list comprehension (393 µs vs 4.63 ms); ex2 CSV table and bar chart, clean restart-and-run-all. Exercise 3 (Colab) skipped, local GPU. Missed Q2: read "top to bottom" as ruling out out-of-order runs. |
| 2026-12-11 | 00/06-python-environments | 2/3 | Know the basics; took the quiz first and skipped the 4 exercises by choice. Missed Q1 (how to check which Python runs). |
| 2026-12-11 | 00/07-docker-for-ai | 1/2 | Quiz only; exercises skipped by choice. Q1 (volumes) unscored practice after I asked what a volume is, then answered correctly. Missed Q3 (Compose networking). |
| 2026-12-11 | 00/08-editor-setup | 3/3 | Quiz only; exercises skipped by choice. Note: basic type checking catches wrong types and arguments, not tensor shape mismatches (shapes are known at run time). |
| 2026-12-11 | 00/09-data-management | 3/3 | Full lesson, all 4 exercises done by me: MRPC 3668/408/1725; C4 streamed 45,855 then 68,751 rows in 10 s; Parquet about 1.5x smaller than CSV on short text; 70/15/15 split 5971/1279/1280, same result with seed 42 in a fresh process. |
| 2026-12-11 | 00/10-terminal-and-shell | 3/3 | Quiz only; exercises skipped by choice. |
| 2026-12-12 | 00/11-linux-for-ai | 3/3 | Read the full lesson; exercises skipped by choice. |
| 2026-12-12 | 00/12-debugging-and-profiling | 2/3 | Full lesson. Exercise 1 done by me in `my-work/phase0/12-debug/`: ran the toolkit, then `/ 0` in the model gave a NaN loss and NaN gradients in all 4 parameters, caught by `detect_nan`. Exercises 2-5 deferred to Phases 2-3; `train_debug.py` written by the tutor for them. Missed Q2 (data loading is the usual bottleneck). |

## Review queue
- 00/12: the most common profiling finding is that data loading takes more time than the forward and backward passes combined. Fix with `DataLoader(num_workers>0)`, not a faster GPU.
- 00/07: in Docker Compose, services reach each other by service name on the shared network (`http://qdrant:6333`); inside a container, `localhost` is that container itself.
- 00/06: `which python` shows which interpreter runs (`.venv/bin/python` vs `/usr/bin/python3`); `pip --version` numbers don't tell you. uv-made venvs have no pip: use `uv pip`.
- 00/05: a notebook can work for you only because you ran cells out of order; someone running it fresh, top to bottom, then hits the error. Use Kernel > Restart Kernel and Run All Cells before sharing.
- 00/04: Anthropic API keys go in the `x-api-key` header; `Authorization: Bearer` is for OAuth tokens.
- 00/03: when sizing a model, use measured GPU memory (17.18 GB, which is about 16 GiB) and check free memory, not only total. A 7B fp16 model is tight when other apps are using the GPU.
