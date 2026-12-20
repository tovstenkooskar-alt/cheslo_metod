from pathlib import Path
import timeit
import tracemalloc
import numpy as np
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename

sizes = [100, 1000, 10000]
table = []
for fn in [list, set, dict.fromkeys]:
    times = []
    for n in sizes:
        data = fn(range(n))
        t = min(timeit.repeat("-1 in data", globals={"data": data}, number=1000, repeat=5))
        times.append(t*1000)
    table.append(times)
    plt.plot(sizes, times, "o-", label="dict" if fn == dict.fromkeys else fn.__name__)
print("N, list, set, dict (мкс), list/set")
for n, (a, b, c) in zip(sizes, zip(*table)):
    print(n, a, b, c, a/b)
plt.yscale("log")
plt.xscale("log")
plt.grid(True, which="both", alpha=0.2)
plt.xlabel("Размер коллекции")
plt.ylabel("Время проверки, мкс")
plt.legend()
plt.savefig(picture("search.png"), dpi=150, bbox_inches="tight")

plt.close()



sizes = [100000, 1000000]
print("Способ, N, время (мс), пиковая память (МиБ)")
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
plt.savefig(picture("squares.png"), dpi=150, bbox_inches="tight")
