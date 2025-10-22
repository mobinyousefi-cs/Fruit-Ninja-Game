#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: settings.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Centralized configuration and game constants.

Usage: 
from fruit_ninja.settings import *

Notes: 
- Tweak values here to adjust difficulty and visuals.

===================================================================
"""
from __future__ import annotations

import os
from dataclasses import dataclass

# Window
WIDTH = 900
HEIGHT = 600
FPS = 120
TITLE = "Fruit Ninja — Python"

# Physics
GRAVITY = 0.35
FRUIT_MIN_SPAWN_TIME = 0.6  # seconds
FRUIT_MAX_SPAWN_TIME = 1.4  # seconds
FRUIT_MIN_SPEED = -12
FRUIT_MAX_SPEED = -20
FRUIT_SPIN_RANGE = (-6.0, 6.0)
BOMB_CHANCE = 0.22  # probability a spawn is a bomb

# Gameplay
MAX_BOMB_HITS = 3
COMBO_WINDOW = 0.35  # seconds

# Assets
ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "..", "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")

# Visuals
BG_COLOR = (15, 18, 30)
TRAIL_LENGTH = 14
TRAIL_FADE_MS = 220
HUD_COLOR = (240, 240, 240)
ACCENT_COLOR = (64, 160, 255)


@dataclass(frozen=True)
class Fonts:
    small: int = 18
    medium: int = 28
    large: int = 46
    xl: int = 72
