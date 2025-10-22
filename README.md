# Fruit Ninja (Python, Pygame)

A polished, modular Fruit Ninja–style game written in Python using **Pygame**, structured for professional GitHub workflows (src layout, tests, CI, Ruff/Black, MIT).

> **Author:** Mobin Yousefi — [github.com/mobinyousefi-cs](https://github.com/mobinyousefi-cs)

---

## Features
- Smooth fruit & bomb spawning with physics (gravity, arcs, spin)
- Mouse slicing with blade trail & hit detection
- Score, combo window, lives via **bomb hits ≤ 3** rule
- Pause/Resume, Game Over screen, restart flow
- Asset fallbacks (runs even with missing images/sounds)
- Clean architecture (`src/fruit_ninja/*`), unit tests, CI

## Project Structure
```
fruit-ninja-py/
├─ src/
│  └─ fruit_ninja/
│     ├─ __init__.py
│     ├─ main.py
│     ├─ game.py
│     ├─ settings.py
│     ├─ entities.py
│     ├─ utils.py
│     └─ assets.py
├─ tests/
│  ├─ test_utils.py
│  └─ __init__.py (implicit)
├─ assets/
│  ├─ images/
│  │  ├─ fruit_*.png (optional)
│  │  └─ bomb.png (optional)
│  └─ sounds/
│     ├─ slice.wav (optional)
│     ├─ spawn.wav (optional)
│     └─ boom.wav  (optional)
├─ .github/workflows/ci.yml
├─ .editorconfig
├─ .gitignore
├─ LICENSE
├─ pyproject.toml
└─ README.md
```

## Quick Start
```bash
# 1) Create & activate venv (recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install
pip install -U pip
pip install -e .[dev]

# 3) Run
python -m fruit_ninja
```

If you prefer a direct script:
```bash
python src/fruit_ninja/main.py
```

## Controls
- **Hold Left Mouse** and **slice through** fruits.
- **Avoid bombs** — after **3 bomb hits** → Game Over.
- **Esc**: Pause/Resume
- **R** (Game Over): Restart
- **Q/Esc**: Quit

## Assets (Optional)
Place PNGs/WAVs under `assets/images` and `assets/sounds`. If files are missing, the game generates simple procedural placeholders so you can play immediately.

Suggested filenames:
- Fruits: `fruit_apple.png`, `fruit_banana.png`, `fruit_kiwi.png` (any `fruit_*.png` is auto-discovered)
- Bomb:   `bomb.png`
- Sounds:  `slice.wav`, `spawn.wav`, `boom.wav`

## Testing & Linting
```bash
pytest -q
ruff check .
ruff format .   # or: black .
```

## Packaging Notes
- PEP 621 metadata via `pyproject.toml`
- `src/` layout & editable installs

## CI
GitHub Actions runs lint + tests on pushes/PRs to `main`.

## License
MIT — see [LICENSE](LICENSE).

