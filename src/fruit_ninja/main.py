#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: main.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Entry point for starting the Fruit Ninja game.

Usage: 
python main.py
# or
python -m fruit_ninja

Notes: 
- Initializes and runs the main game loop.

===================================================================
"""
from __future__ import annotations

from .game import FruitNinjaGame


def main() -> None:
    game = FruitNinjaGame()
    game.run()


if __name__ == "__main__":
    main()
