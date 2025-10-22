#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=================================================================== 
Project: Fruit Ninja (Python, Pygame) 
File: test_utils.py 
Author: Mobin Yousefi (GitHub: github.com/mobinyousefi-cs) 
Created: 2025-10-22 
Updated: 2025-10-22 
License: MIT License (see LICENSE file for details)
=================================================================== 

Description: 
Unit tests for geometry utilities.

Usage: 
pytest -q

Notes: 
- Keeps tests fast and deterministic.

===================================================================
"""
from fruit_ninja.utils import segment_circle_intersection, dist_point_to_segment


def test_point_to_segment_distance():
    a, b = (0, 0), (10, 0)
    assert dist_point_to_segment((5, 5), a, b) == 5
    assert dist_point_to_segment((5, 0), a, b) == 0
    assert dist_point_to_segment((15, 0), a, b) == 5


def test_segment_circle_intersection():
    center = (5, 0)
    a, b = (0, 0), (10, 0)
    assert segment_circle_intersection(a, b, center, 1) is True
    assert segment_circle_intersection(a, b, center, 0.1) is True
    assert segment_circle_intersection(a, b, (20, 0), 1) is False
