#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: utils.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Utility helpers for geometry, timing, and sprites.

Usage: 
from fruit_ninja.utils import segment_circle_intersection, clamp

Notes: 
- Pure functions here are unit tested.

===================================================================
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Tuple
import math

Vec2 = Tuple[float, float]


def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def length(v: Vec2) -> float:
    return math.hypot(v[0], v[1])


def sub(a: Vec2, b: Vec2) -> Vec2:
    return (a[0] - b[0], a[1] - b[1])


def dot(a: Vec2, b: Vec2) -> float:
    return a[0] * b[0] + a[1] * b[1]


def dist_point_to_segment(p: Vec2, a: Vec2, b: Vec2) -> float:
    """Distance from point p to segment AB."""
    ab = sub(b, a)
    if ab == (0, 0):
        return length(sub(p, a))
    t = dot(sub(p, a), ab) / dot(ab, ab)
    t = clamp(t, 0.0, 1.0)
    closest = (a[0] + ab[0] * t, a[1] + ab[1] * t)
    return math.hypot(p[0] - closest[0], p[1] - closest[1])


def segment_circle_intersection(a: Vec2, b: Vec2, center: Vec2, radius: float) -> bool:
    """Returns True if segment AB intersects circle (center, radius)."""
    return dist_point_to_segment(center, a, b) <= radius


@dataclass
class Timer:
    duration: float
    value: float = 0.0

    def tick(self, dt: float) -> None:
        self.value = max(0.0, self.value - dt)

    def start(self) -> None:
        self.value = self.duration

    @property
    def active(self) -> bool:
        return self.value > 0.0


def moving_average(points: Iterable[Vec2], window: int) -> list[Vec2]:
    pts = list(points)
    if window <= 1 or len(pts) <= 2:
        return pts
    out: list[Vec2] = []
    for i in range(len(pts)):
        lo = max(0, i - window + 1)
        chunk = pts[lo : i + 1]
        sx = sum(p[0] for p in chunk) / len(chunk)
        sy = sum(p[1] for p in chunk) / len(chunk)
        out.append((sx, sy))
    return out
