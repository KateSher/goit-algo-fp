from __future__ import annotations

import uuid
from collections import deque
from typing import Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key: int, color: str = "#9E9E9E"):
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val: int = key
        self.color: str = color
        self.id: str = str(uuid.uuid4())


def add_edges(
    graph: nx.DiGraph,
    node: Optional[Node],
    pos: Dict[str, Tuple[float, float]],
    x: float = 0.0,
    y: float = 0.0,
    layer: int = 1,
) -> nx.DiGraph:
    # Додає вузли/ребра в NetworkX та розставляє координати
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            lx = x - 1 / (2**layer)
            pos[node.left.id] = (lx, y - 1)
            add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            rx = x + 1 / (2**layer)
            pos[node.right.id] = (rx, y - 1)
            add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root: Node, title: str = "") -> None:
    # Малює дерево за поточними кольорами вузлів
    tree = nx.DiGraph()
    pos: Dict[str, Tuple[float, float]] = {tree_root.id: (0.0, 0.0)}
    add_edges(tree, tree_root, pos)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}

    plt.clf()
    if title:
        plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.axis("off")


def _hex_to_rgb(h: str) -> Tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"


def gradient_colors(n: int, start_hex: str = "#0B1F3A", end_hex: str = "#CFE8FF") -> List[str]:
    # Генерує n HEX-кольорів від темного до світлого
    if n <= 0:
        return []
    sr, sg, sb = _hex_to_rgb(start_hex)
    er, eg, eb = _hex_to_rgb(end_hex)

    if n == 1:
        return [_rgb_to_hex(sr, sg, sb)]

    out: List[str] = []
    for i in range(n):
        t = i / (n - 1)
        r = round(sr + (er - sr) * t)
        g = round(sg + (eg - sg) * t)
        b = round(sb + (eb - sb) * t)
        out.append(_rgb_to_hex(r, g, b))
    return out


def reset_colors(root: Optional[Node], default: str = "#9E9E9E") -> None:
    # Скидає колір усіх вузлів
    if root is None:
        return
    q: deque[Node] = deque([root])
    seen: set[str] = set()

    while q:
        node = q.popleft()
        if node.id in seen:
            continue
        seen.add(node.id)

        node.color = default

        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)


def dfs_order_stack(root: Optional[Node]) -> List[Node]:
    # DFS (стек), порядок: Root -> Left -> Right
    if root is None:
        return []
    order: List[Node] = []
    stack: List[Node] = [root]

    while stack:
        node = stack.pop()
        order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return order


def bfs_order_queue(root: Optional[Node]) -> List[Node]:
    # BFS (черга)
    if root is None:
        return []
    order: List[Node] = []
    q: deque[Node] = deque([root])

    while q:
        node = q.popleft()
        order.append(node)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)

    return order


def visualize_traversal(root: Node, order: List[Node], caption: str, pause_sec: float = 0.8) -> None:
    # Візуалізує обхід: кожен крок — новий колір (від темного до світлого)
    if not order:
        print("Немає вузлів для обходу.")
        return

    colors = gradient_colors(len(order), start_hex="#0B1F3A", end_hex="#CFE8FF")

    plt.ion()
    plt.figure(figsize=(10, 6))

    for step, (node, col) in enumerate(zip(order, colors), start=1):
        node.color = col
        draw_tree(root, title=f"{caption} — крок {step}/{len(order)} (вузол: {node.val})")
        plt.pause(pause_sec)

    plt.ioff()
    plt.show()


if __name__ == "__main__":
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    # DFS
    reset_colors(root)
    visualize_traversal(root, dfs_order_stack(root), caption="DFS (стек)", pause_sec=0.8)

    # BFS
    reset_colors(root)
    visualize_traversal(root, bfs_order_queue(root), caption="BFS (черга)", pause_sec=0.8)