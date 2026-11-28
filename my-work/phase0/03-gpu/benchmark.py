# Phase 0, lesson 03, exercise 1: the lesson's CPU vs GPU benchmark, unchanged.
import torch
import time

size = 5000

# Two tables of random numbers, 5000 x 5000 each, in normal (CPU) memory.
a_cpu = torch.randn(size, size)
b_cpu = torch.randn(size, size)

# Time the matrix multiplication on the CPU.
start = time.time()
c_cpu = a_cpu @ b_cpu
cpu_time = time.time() - start
print(f"CPU: {cpu_time:.3f}s")

if torch.cuda.is_available():
    # Copy both tables to GPU memory. This happens before the timer starts.
    a_gpu = a_cpu.to("cuda")
    b_gpu = b_cpu.to("cuda")

    # synchronize() waits for the GPU to finish its queued work.
    torch.cuda.synchronize()
    start = time.time()
    c_gpu = a_gpu @ b_gpu
    torch.cuda.synchronize()
    gpu_time = time.time() - start
    print(f"GPU: {gpu_time:.3f}s")
    print(f"Speedup: {cpu_time / gpu_time:.0f}x")
