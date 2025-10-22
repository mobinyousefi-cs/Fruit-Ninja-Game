#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: game.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Game controller: loop, states, spawning, scoring, HUD, pause and game over.

Usage: 
from fruit_ninja.game import FruitNinjaGame

Notes: 
- Spawner uses stochastic intervals with bomb probability.

===================================================================
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass

import pygame as pg

from .assets import AssetStore
from .entities import Fruit, Bomb, BladeTrail
from .settings import (
    WIDTH,
    HEIGHT,
    FPS,
    TITLE,
    BG_COLOR,
    HUD_COLOR,
    ACCENT_COLOR,
    TRAIL_LENGTH,
    TRAIL_FADE_MS,
    FRUIT_MIN_SPAWN_TIME,
    FRUIT_MAX_SPAWN_TIME,
    FRUIT_MIN_SPEED,
    FRUIT_MAX_SPEED,
    BOMB_CHANCE,
    MAX_BOMB_HITS,
    Fonts,
)


@dataclass
class ScoreState:
    score: int = 0
    combo_count: int = 0
    bomb_hits: int = 0


class FruitNinjaGame:
    def __init__(self) -> None:
        pg.init()
        pg.display.set_caption(TITLE)
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        self.clock = pg.time.Clock()

        # audio is optional
        try:
            pg.mixer.init()
        except Exception:
            pass

        self.assets = AssetStore()
        self.assets.load()

        self.font_small = pg.font.SysFont("arial", Fonts.small)
        self.font_med = pg.font.SysFont("arial", Fonts.medium)
        self.font_large = pg.font.SysFont("arial", Fonts.large)
        self.font_xl = pg.font.SysFont("arial", Fonts.xl)

        # groups
        self.all_sprites = pg.sprite.Group()
        self.fruits = pg.sprite.Group()
        self.bombs = pg.sprite.Group()

        # gameplay
        self.score_state = ScoreState()
        self.running = True
        self.paused = False
        self.game_over = False

        self.blade = BladeTrail(TRAIL_LENGTH, TRAIL_FADE_MS)
        self.spawn_timer = 0.0
        self.next_spawn_interval = self._rand_spawn_interval()

    # ---------------- Helpers ----------------
    def _rand_spawn_interval(self) -> float:
        return random.uniform(FRUIT_MIN_SPAWN_TIME, FRUIT_MAX_SPAWN_TIME)

    def _spawn(self) -> None:
        x = random.randint(100, WIDTH - 100)
        y = HEIGHT + 10
        speed_y = random.uniform(FRUIT_MAX_SPEED, FRUIT_MIN_SPEED)
        speed_x = random.uniform(-6.0, 6.0)
        spin = random.uniform(-6.0, 6.0)

        if random.random() < BOMB_CHANCE:
            img = self.assets.bomb()
            Bomb(img, (x, y), (speed_x, speed_y), spin, self.all_sprites, self.bombs)
        else:
            img = self.assets.random_fruit()
            Fruit(img, (x, y), (speed_x, speed_y), spin, self.all_sprites, self.fruits)
        self.assets.play("spawn", volume=0.25)

    def _reset(self) -> None:
        self.all_sprites.empty()
        self.fruits.empty()
        self.bombs.empty()
        self.score_state = ScoreState()
        self.game_over = False
        self.paused = False
        self.blade.clear()
        self.spawn_timer = 0.0
        self.next_spawn_interval = self._rand_spawn_interval()

    # --------------- Main Loop ---------------
    def run(self) -> None:
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            self._handle_events()
            if not self.paused and not self.game_over:
                self._update(dt)
            self._draw()
        pg.quit()

    # --------------- Events ------------------
    def _handle_events(self) -> None:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                self.running = False
            elif e.type == pg.KEYDOWN:
                if e.key == pg.K_ESCAPE:
                    if self.game_over:
                        self.running = False
                    else:
                        self.paused = not self.paused
                elif e.key == pg.K_q:
                    self.running = False
                elif e.key == pg.K_r and self.game_over:
                    self._reset()

        # blade trail
        if pg.mouse.get_pressed()[0] and not self.paused and not self.game_over:
            self.blade.add(pg.mouse.get_pos(), pg.time.get_ticks())
        else:
            # slowly clear
            if self.blade.points:
                self.blade.points = self.blade.points[-4:]

    # --------------- Update ------------------
    def _update(self, dt: float) -> None:
        # spawn
        self.spawn_timer += dt
        if self.spawn_timer >= self.next_spawn_interval:
            self.spawn_timer = 0.0
            self.next_spawn_interval = self._rand_spawn_interval()
            # spawn a small burst
            for _ in range(random.randint(1, 3)):
                self._spawn()

        # update sprites
        self.all_sprites.update(dt)

        # slicing detection
        segments = self.blade.segments()
        sliced_fruits = 0
        for a, b in segments:
            for f in list(self.fruits):
                if f.check_slice(a, b):
                    sliced_fruits += 1
                    self.score_state.score += f.points
                    self.assets.play("slice")
            for bmb in list(self.bombs):
                if bmb.check_slice(a, b):
                    self.score_state.bomb_hits += 1
                    self.assets.play("boom", volume=0.4)
                    if self.score_state.bomb_hits >= MAX_BOMB_HITS:
                        self.game_over = True

        # simple combo bonus
        if sliced_fruits >= 2:
            self.score_state.score += sliced_fruits - 1

    # --------------- Draw --------------------
    def _draw(self) -> None:
        self.screen.fill(BG_COLOR)

        # sprites
        self.all_sprites.draw(self.screen)

        # trail
        self.blade.draw(self.screen, color=(255, 255, 255))

        # HUD
        self._draw_hud()

        # overlays
        if self.paused:
            self._draw_center_text("PAUSED — ESC to resume", ACCENT_COLOR)
        if self.game_over:
            self._draw_center_text("GAME OVER — Press R to restart", (255, 90, 90))

        pg.display.flip()

    def _draw_hud(self) -> None:
        score_surf = self.font_med.render(f"Score: {self.score_state.score}", True, HUD_COLOR)
        lives_surf = self.font_med.render(
            f"Bombs: {self.score_state.bomb_hits}/{MAX_BOMB_HITS}", True, HUD_COLOR
        )
        self.screen.blit(score_surf, (16, 12))
        self.screen.blit(lives_surf, (16, 44))

    def _draw_center_text(self, text: str, color) -> None:
        surf = self.font_large.render(text, True, color)
        rect = surf.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() // 2))
        self.screen.blit(surf, rect)
