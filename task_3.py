from __future__ import annotations

import heapq
from typing import Dict, List, Tuple, Optional


Graph = Dict[str, List[Tuple[str, int]]]


def dijkstra(graph: Graph, start: str) -> tuple[Dict[str, float], Dict[str, Optional[str]]]:
    # Знаходить найкоротші відстані від start до всіх вершин (Dijkstra + бінарна купа)
    dist: Dict[str, float] = {v: float("inf") for v in graph}
    prev: Dict[str, Optional[str]] = {v: None for v in graph}

    dist[start] = 0.0
    heap: List[Tuple[float, str]] = [(0.0, start)]

    while heap:
        cur_dist, u = heapq.heappop(heap)

        # Якщо витягли "застарілий" запис — пропускаємо
        if cur_dist != dist[u]:
            continue

        for v, w in graph[u]:
            if w < 0:
                raise ValueError("Алгоритм Дейкстри не працює з від'ємними вагами ребер.")

            new_dist = cur_dist + w
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


def build_path(prev: Dict[str, Optional[str]], start: str, target: str) -> List[str]:
    # Відновлює шлях start -> target за словником попередників
    if start == target:
        return [start]

    path: List[str] = []
    cur: Optional[str] = target

    while cur is not None:
        path.append(cur)
        cur = prev[cur]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path


def main() -> None:
    # Приклад зваженого графа (орієнтований). Для неорієнтованого — додайте ребра в обидві сторони
    graph: Graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 5), ("D", 10)],
        "C": [("E", 3)],
        "D": [("F", 11)],
        "E": [("D", 4), ("F", 2)],
        "F": [],
    }

    start = "A"
    dist, prev = dijkstra(graph, start)

    print(f"Початкова вершина: {start}\n")

    for v in sorted(graph.keys()):
        if dist[v] == float("inf"):
            print(f"{start} -> {v}: недосяжно")
        else:
            path = build_path(prev, start, v)
            path_str = " -> ".join(path) if path else "(шлях не знайдено)"
            print(f"{start} -> {v}: відстань = {int(dist[v])}, шлях = {path_str}")


if __name__ == "__main__":
    main()