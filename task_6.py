from __future__ import annotations

from typing import Dict, List, Tuple


ITEMS: Dict[str, Dict[str, int]] = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    # Жадібний вибір за спаданням calories/cost без перевищення бюджету
    if budget < 0:
        raise ValueError("Бюджет не може бути від'ємним")

    ranked = sorted(
        items.items(),
        key=lambda kv: (kv[1]["calories"] / kv[1]["cost"], kv[1]["calories"]),
        reverse=True,
    )

    chosen: List[str] = []
    remaining = budget

    for name, info in ranked:
        cost = info["cost"]
        if cost <= remaining:
            chosen.append(name)
            remaining -= cost

    return chosen


def dynamic_programming(items: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    # ДП: максимізує калорійність при обмеженому бюджеті
    if budget < 0:
        raise ValueError("Бюджет не може бути від'ємним")
    if budget == 0:
        return []

    names = list(items.keys())
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        cal = items[name]["calories"]
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + cal)

    chosen: List[str] = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name = names[i - 1]
            chosen.append(name)
            w -= items[name]["cost"]

    chosen.reverse()
    return chosen


def totals(items: Dict[str, Dict[str, int]], chosen: List[str]) -> Tuple[int, int]:
    # Повертає (вартість, калорійність) для обраного набору
    total_cost = sum(items[name]["cost"] for name in chosen)
    total_cal = sum(items[name]["calories"] for name in chosen)
    return total_cost, total_cal


def main() -> None:
    budget = 97

    greedy = greedy_algorithm(ITEMS, budget)
    g_cost, g_cal = totals(ITEMS, greedy)

    dp = dynamic_programming(ITEMS, budget)
    d_cost, d_cal = totals(ITEMS, dp)

    print(f"Бюджет: {budget}")
    print()

    print("Жадібний алгоритм (calories/cost):")
    print(f"Страви: {greedy}")
    print(f"Вартість: {g_cost}, Калорійність: {g_cal}")
    print()

    print("Динамічне програмування (оптимум):")
    print(f"Страви: {dp}")
    print(f"Вартість: {d_cost}, Калорійність: {d_cal}")


if __name__ == "__main__":
    main()