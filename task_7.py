from __future__ import annotations

from collections import defaultdict
from typing import Dict, Tuple

import matplotlib.pyplot as plt

try:
    import numpy as np
except ImportError:
    np = None


def analytic_probs() -> Dict[int, float]:
    # Аналітичні ймовірності сум для 2 кубиків (36 рівноймовірних випадків)
    counts = {2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 8: 5, 9: 4, 10: 3, 11: 2, 12: 1}
    return {s: c / 36.0 for s, c in counts.items()}


def simulate_two_dice(n_rolls: int = 1_000_000, seed: int = 42) -> Dict[int, float]:
    # Монте-Карло: оцінюємо ймовірність кожної суми 2..12
    if n_rolls <= 0:
        raise ValueError("Кількість кидків має бути додатною")

    counts: Dict[int, int] = defaultdict(int)

    if np is not None:
        rng = np.random.default_rng(seed)
        d1 = rng.integers(1, 7, size=n_rolls)
        d2 = rng.integers(1, 7, size=n_rolls)
        sums = d1 + d2

        vals, freq = np.unique(sums, return_counts=True)
        for v, f in zip(vals.tolist(), freq.tolist()):
            counts[int(v)] = int(f)
    else:
        import random

        rnd = random.Random(seed)
        for _ in range(n_rolls):
            s = rnd.randint(1, 6) + rnd.randint(1, 6)
            counts[s] += 1

    probs = {s: counts.get(s, 0) / n_rolls for s in range(2, 13)}
    return probs


def print_table(mc: Dict[int, float], an: Dict[int, float]) -> None:
    print("-" * 48)
    header = f"{'Сума':>4} | {'MC, %':>10} | {'Аналітична, %':>14} | {'|Δ|, %':>10}"
    print(header)
    print("-" * len(header))

    max_diff = 0.0
    for s in range(2, 13):
        mc_p = mc[s]
        an_p = an[s]
        diff = abs(mc_p - an_p)
        max_diff = max(max_diff, diff)

        print(f"{s:>4} | {mc_p*100:>10.4f} | {an_p*100:>14.4f} | {diff*100:>10.4f}")

    print("-" * len(header))
    print(f"Максимальне відхилення: {max_diff*100:.4f}%")
    print()


def plot_probs(mc: Dict[int, float], an: Dict[int, float]) -> None:
    sums = list(range(2, 13))
    mc_vals = [mc[s] for s in sums]
    an_vals = [an[s] for s in sums]

    x = list(range(len(sums)))
    w = 0.38

    plt.figure(figsize=(10, 5))
    plt.bar([i - w / 2 for i in x], mc_vals, width=w, label="Monte-Carlo")
    plt.bar([i + w / 2 for i in x], an_vals, width=w, label="Аналітична")
    plt.xticks(x, sums)
    plt.xlabel("Сума двох кубиків")
    plt.ylabel("Ймовірність")
    plt.title("Ймовірності сум (Monte-Carlo vs аналітичні)")
    plt.grid(axis="y", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


def main() -> None:
    n = 1_000_000  # можна збільшувати для кращої точності
    seed = 42

    mc = simulate_two_dice(n_rolls=n, seed=seed)
    an = analytic_probs()

    print(f"Кількість симуляцій: {n:,}".replace(",", " "))
    print_table(mc, an)
    plot_probs(mc, an)

    # Короткі висновки у виводі
    # (детальні висновки потім перенесете в README фінального проєкту)
    max_abs = max(abs(mc[s] - an[s]) for s in range(2, 13))
    print("Висновок:")
    print(
        f"Результати Монте-Карло близькі до аналітичних; найбільше відхилення ≈ {max_abs*100:.4f}%. "
        "При збільшенні кількості симуляцій похибка, як правило, зменшується."
    )


if __name__ == "__main__":
    main()