import timeit
import tracemalloc
import numpy as np
import matplotlib.pyplot as plt

sizes = [50000, 200000, 800000]
methods = {
    "append": "out = []\nfor i in range(N):\n    out.append(i*i)",
    "список": "out = [i*i for i in range(N)]",
    "map": "out = list(map(lambda i: i*i, range(N)))"
}
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
for i, (name, code) in enumerate(methods.items()):
    times = []
    memory = []
    for n in sizes:
        t = min(timeit.repeat(code, globals={"N": n}, number=1, repeat=5))
        tracemalloc.start()
        exec(code, {"N": n})
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        times.append(t*1000)
        memory.append(peak/1024**2)
        print(name, n, round(times[-1], 3), round(memory[-1], 3))
    ax1.plot(sizes, times, "o-", label=name)
    ax2.bar(np.arange(len(sizes))+(i-1)*0.25, memory, 0.25, label=name)
ax1.set(xlabel="N", ylabel="Время, мс")
ax2.set_xticks(range(len(sizes)), [f"N={n}" for n in sizes])
ax2.set_ylabel("Пиковая память, МиБ")
ax1.legend()
ax2.legend()
plt.savefig("hw2_squares.png", dpi=150, bbox_inches="tight")
print("Списки занимают примерно одинаковую память. Включение обходится без вызова append. В map на каждом шаге вызывается lambda.")
