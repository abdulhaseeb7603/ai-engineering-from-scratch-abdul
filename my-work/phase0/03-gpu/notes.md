# Lesson 03 notes

The two Python files and this table were written by the tutor at my request. The tutor also ran them, on 2026-11-28.

## Exercise 1: CPU vs GPU, 5000 x 5000 matrix multiplication

`benchmark.py`, run twice (each run is a new program):

| Run | CPU time | GPU time | Speedup |
|---|---|---|---|
| 1 | 1.320s | 0.136s | 10x |
| 2 | 1.179s | 0.101s | 12x |

`benchmark_warmup.py`, one program, CPU time 1.291s:

| GPU run | GPU time | Speedup |
|---|---|---|
| 1 | 0.105s | 12x |
| 2 | 0.026s | 49x |
| 3 | 0.024s | 54x |
| 4 | 0.024s | 54x |
| 5 | 0.025s | 53x |

- The first GPU multiplication in a program is much slower than the later ones. Running the script again does not remove this; timing again inside the same run does.
- These numbers describe this setup: WSL has 4 processors, and PyTorch used 2 CPU threads.

## Exercise 2

Skipped: it is for people without a local GPU.

## Exercise 3
