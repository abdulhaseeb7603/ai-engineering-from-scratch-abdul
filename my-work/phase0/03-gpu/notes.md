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

Measured GPU memory: 17.179344896 GB (about 16 GiB).

My answer: counting 16 billion bytes, an 8 billion parameter fp16 model would fill the whole memory. To leave room for other things, I would run a 7 billion parameter model in fp16.

Check:

- The method is right: bytes / 2 = parameters in fp16.
- With the measured 17.18 billion bytes, the completely full limit is about 8.6 billion parameters, not 8.
- A 7B model needs about 14 GB for its weights alone. That leaves about 3.2 GB on an empty card.
- On 2026-11-28, other programs were already using about 2.1 GB, leaving about 14.9 GB free. A 7B fp16 model would then have only about 0.9 GB spare, which is tight. Check free memory, not only total memory.
