# Same benchmark, but the GPU multiplication is timed 5 times in one run.
# This shows how the first GPU time compares with the later ones.
import torch
import time

size = 5000

a_cpu = torch.randn(size, size)
b_cpu = torch.randn(size, size)

start = time.time()
c_cpu = a_cpu @ b_cpu
cpu_time = time.time() - start
print(f"CPU: {cpu_time:.3f}s")

if torch.cuda.is_available():
    a_gpu = a_cpu.to("cuda")
    b_gpu = b_cpu.to("cuda")

    # range(1, 6) gives 1, 2, 3, 4, 5. The indented lines repeat once for each.
    for run in range(1, 6):
        torch.cuda.synchronize()
        start = time.time()
        c_gpu = a_gpu @ b_gpu
        torch.cuda.synchronize()
        gpu_time = time.time() - start
        print(f"GPU run {run}: {gpu_time:.3f}s, speedup {cpu_time / gpu_time:.0f}x")
