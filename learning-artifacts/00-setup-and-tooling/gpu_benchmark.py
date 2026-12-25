import torch
import time
import statistics

def matrix_time(a,b):
    if a.device.type == "mps":
        torch.mps.synchronize()

    start = time.perf_counter()
    c = a @ b

    if a.device.type == "mps":
        torch.mps.synchronize()

    end = time.perf_counter()
    return end - start


cpu_times = []
gpu_times = []

size = 3000
a = torch.randn(size, size)
b = torch.randn(size, size)
a_gpu = a.to("mps")
b_gpu = b.to("mps")


for i in range(10):
    cpu_times.append(matrix_time(a, b))
    gpu_times.append(matrix_time(a_gpu, b_gpu))

print("Медиана CPU: ", statistics.median(cpu_times))
print("Медиана GPU: ", statistics.median(gpu_times))
print("Средняя CPU: ", statistics.mean(cpu_times))
print("Средняя GPU: ", statistics.mean(gpu_times))
