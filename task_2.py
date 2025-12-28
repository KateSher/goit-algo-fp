from __future__ import annotations

import turtle


DRAW_SPEED = 10
DELAY_MS = 5


def read_depth(default: int = 8, max_depth: int = 14) -> int:
    # Зчитує рівень рекурсії (Enter -> default) і обмежує його зверху max_depth
    raw = input("Введіть рівень рекурсії: ").strip()
    if raw == "":
        return default
    try:
        d = int(raw)
    except ValueError:
        return default
    if d < 0:
        return 0
    if d > max_depth:
        return max_depth
    return d


def setup_turtle() -> tuple[turtle.Screen, turtle.Turtle]:
    # Налаштовує turtle для керованої анімації
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.tracer(1, DELAY_MS)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(DRAW_SPEED)
    t.pensize(1)
    t.color("forest green")

    t.left(90)
    t.penup()
    t.goto(0, -250)
    t.pendown()

    return screen, t


def draw_tree(t: turtle.Turtle, length: float, angle: float, depth: int) -> None:
    # Рекурсивно малює фрактальне дерево гілками
    if depth == 0:
        return

    t.forward(length)

    t.left(angle)
    draw_tree(t, length * 0.7, angle, depth - 1)

    t.right(2 * angle)
    draw_tree(t, length * 0.7, angle, depth - 1)

    t.left(angle)
    t.backward(length)


def main() -> None:
    # Запуск: читає depth і малює дерево
    depth = read_depth(default=8, max_depth=14)

    screen, t = setup_turtle()
    draw_tree(t, length=120, angle=35, depth=depth)

    screen.exitonclick()


if __name__ == "__main__":
    main()