#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: assets.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Lightweight asset loader with graceful fallbacks if files are missing.

Usage: 
from fruit_ninja.assets import AssetStore

Notes: 
- Procedural placeholders are generated when real files are absent.

===================================================================
"""
from __future__ import annotations

import os
import glob
import random
from typing import Dict, List

import pygame as pg

from .settings import IMAGES_DIR, SOUNDS_DIR


class AssetStore:
    def __init__(self) -> None:
        self.images: Dict[str, pg.Surface] = {}
        self.sounds: Dict[str, pg.mixer.Sound] = {}

    def load(self) -> None:
        self._load_images()
        self._load_sounds()

    # ---------------- Images -----------------
    def _load_images(self) -> None:
        # Fruits
        fruit_paths = glob.glob(os.path.join(IMAGES_DIR, "fruit_*.png"))
        if not fruit_paths:
            # Fallback procedural fruit circles
            for i, color in enumerate([(230, 65, 70), (240, 210, 70), (100, 200, 120), (120, 220, 255)]):
                surf = pg.Surface((80, 80), pg.SRCALPHA)
                pg.draw.circle(surf, color, (40, 40), 36)
                pg.draw.circle(surf, (255, 255, 255, 35), (28, 28), 12)
                self.images[f"fruit_{i}"] = surf
        else:
            for p in fruit_paths:
                try:
                    img = pg.image.load(p).convert_alpha()
                    key = os.path.splitext(os.path.basename(p))[0]
                    self.images[key] = img
                except Exception:
                    pass

        # Bomb
        bomb_path = os.path.join(IMAGES_DIR, "bomb.png")
        if os.path.exists(bomb_path):
            try:
                self.images["bomb"] = pg.image.load(bomb_path).convert_alpha()
            except Exception:
                self.images["bomb"] = self._bomb_fallback()
        else:
            self.images["bomb"] = self._bomb_fallback()

    def _bomb_fallback(self) -> pg.Surface:
        surf = pg.Surface((70, 70), pg.SRCALPHA)
        pg.draw.circle(surf, (30, 30, 35), (35, 37), 28)
        pg.draw.circle(surf, (90, 90, 100), (27, 29), 8)
        pg.draw.rect(surf, (180, 160, 60), pg.Rect(32, 7, 6, 12))
        return surf

    # ---------------- Sounds -----------------
    def _load_sounds(self) -> None:
        names = ["slice", "spawn", "boom"]
        for n in names:
            path = os.path.join(SOUNDS_DIR, f"{n}.wav")
            if os.path.exists(path):
                try:
                    self.sounds[n] = pg.mixer.Sound(path)
                except Exception:
                    pass  # audio optional

    # ---------------- API --------------------
    def random_fruit(self) -> pg.Surface:
        candidates = [k for k in self.images.keys() if k.startswith("fruit_")]
        key = random.choice(candidates)
        return self.images[key]

    def bomb(self) -> pg.Surface:
        return self.images["bomb"]

    def play(self, name: str, volume: float = 0.35) -> None:
        s = self.sounds.get(name)
        if s is not None:
            s.set_volume(volume)
            s.play()
