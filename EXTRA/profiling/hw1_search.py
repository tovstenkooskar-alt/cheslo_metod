import timeit
import matplotlib.pyplot as plt

sizes = [100, 1000, 10000, 100000]
table = []
for fn in [list, set, dict.fromkeys]:
    times = []
    for n in sizes:
        data = fn(range(n))
        t = min(timeit.repeat("-1 in data", globals={"data": data}, number=1000, repeat=5))
        times.append(t*1000)
    table.append(times)
    plt.plot(sizes, times, "o-", label=fn.__name__)
print("N, list, set, dict (мкс), ускорение set и dict")
for n, (a, b, c) in zip(sizes, zip(*table)):
    print(n, a, b, c, a/b, a/c)
plt.yscale("log")
plt.xscale("log")
plt.grid(True, which="both", alpha=0.2)
plt.xlabel("Размер коллекции")
plt.ylabel("Время проверки, мкс")
plt.legend()
plt.savefig("hw1_search.png", dpi=150, bbox_inches="tight")
