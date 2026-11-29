"""Distances and areas on an image, in millimetres, from its pixel spacing (row, column), rounded to 0.1 mm."""

from __future__ import annotations

import math

Point = tuple[float, float]  # (row, column) in pixels


def _check(spacing: tuple[float, float]) -> None:
    if len(spacing) != 2 or any(not math.isfinite(s) or s <= 0 for s in spacing):
        raise ValueError(f"pixel spacing must be two positive numbers, got {spacing!r}")


def distance_mm(a: Point, b: Point, spacing: tuple[float, float]) -> float:
    _check(spacing)
    rows, columns = (b[0] - a[0]) * spacing[0], (b[1] - a[1]) * spacing[1]
    return round(math.hypot(rows, columns), 1)


def area_mm2(points: list[Point], spacing: tuple[float, float]) -> float:
    """The area inside a closed outline (the shoelace formula), in square millimetres."""

    _check(spacing)
    if len(points) < 3:
        raise ValueError("an outline needs at least three points")
    twice = sum(points[i][1] * points[(i + 1) % len(points)][0] - points[(i + 1) % len(points)][1] * points[i][0]
                for i in range(len(points)))
    return round(abs(twice) / 2 * spacing[0] * spacing[1], 1)
