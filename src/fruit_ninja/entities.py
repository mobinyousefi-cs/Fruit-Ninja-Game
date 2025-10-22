#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: entities.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Sprite entities for fruits, bombs, and blade trails. Includes physics and slicing.

Usage: 
from fruit_ninja.entities import Fruit, Bomb, BladeTrail

Notes: 
- Physics uses simple Euler integration with gravity and spin.

===================================================================
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Tuple

import pygame as pg

from .settings import GRAVITY
from .utils import segment_circle_intersection

Vec2 = Tuple[float, float]


class Entity(pg.sprite.Sprite):
    def __init__(self, image: pg.Surface, pos: Vec2, vel: Vec2, spin: float, *groups) -> None:
        super().__init__(*groups)
        self.base_image = image
        self.image = image
        self.rect = self.image.get_rect(center=pos)
        self.pos = pg.Vector2(pos)
        self.vel = pg.Vector2(vel)
        self.spin = spin
        self.angle = 0.0
        self.radius = max(self.rect.width, self.rect.height) * 0.45
        self.alive_time = 0.0
        self.sliced = False

    def update(self, dt: float) -> None:
        if self.sliced:
            # quickly fade out
            self.alive_time += dt
            alpha = max(0, 255 - int(self.alive_time * 800))
            self.image.set_alpha(alpha)
            if alpha == 0:
                self.kill()
            return

        # Physics
        self.vel.y += GRAVITY
        self.pos += self.vel
        self.angle += self.spin
        self.image = pg.transform.rotozoom(self.base_image, self.angle, 1.0)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

        # Despawn when off-screen far enough
        if self.pos.y > pg.display.get_surface().get_height() + 200:
            self.kill()

    def check_slice(self, a: Vec2, b: Vec2) -> bool:
        if self.sliced:
            return False
        hit = segment_circle_intersection(a, b, (self.pos.x, self.pos.y), self.radius)
        if hit:
            self.sliced = True
        return hit


class Fruit(Entity):
    def __init__(self, image: pg.Surface, pos: Vec2, vel: Vec2, spin: float, *groups) -> None:
        super().__init__(image, pos, vel, spin, *groups)
        self.points = 1


class Bomb(Entity):
    def __init__(self, image: pg.Surface, pos: Vec2, vel: Vec2, spin: float, *groups) -> None:
        super().__init__(image, pos, vel, spin, *groups)
        self.points = 0


class BladeTrail:
    def __init__(self, length: int, fade_ms: int) -> None:
        self.length = length
        self.fade_ms = fade_ms
        self.points: list[Tuple[float, float, int]] = []  # x, y, timestamp_ms

    def add(self, pos: Vec2, now_ms: int) -> None:
        self.points.append((pos[0], pos[1], now_ms))
        if len(self.points) > self.length:
            self.points.pop(0)

    def clear(self) -> None:
        self.points.clear()

    def draw(self, surf: pg.Surface, color=(255, 255, 255)) -> None:
        if len(self.points) < 2:
            return
        now = pg.time.get_ticks()
        for i in range(1, len(self.points)):
            x1, y1, t1 = self.points[i - 1]
            x2, y2, t2 = self.points[i]
            age = now - t2
            if age > self.fade_ms:
                continue
            alpha = max(0, 180 - int(180 * (age / self.fade_ms)))
            width = max(1, int(6 * (1 - age / self.fade_ms)))
            col = (*color[:3], alpha)
            s = pg.Surface(surf.get_size(), pg.SRCALPHA)
            pg.draw.line(s, col, (x1, y1), (x2, y2), width)
            surf.blit(s, (0, 0))

    def segments(self) -> list[Tuple[Vec2, Vec2]]:
        if len(self.points) < 2:
            return []
        return [((self.points[i - 1][0], self.points[i - 1][1]), (self.points[i][0], self.points[i][1])) for i in range(1, len(self.points))]
