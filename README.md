# Space-shooter
a space shooter game made using python-arcade library
# Space Shooter

A 2D arcade space shooter built with **Python** and the **Arcade** library. Pilot your ship across a parallax starfield, aim with the mouse, blast incoming blue enemy triangles, and survive as long as you can.

## Features

- **Game State Flow:** Start menu (`MENU`), active combat (`PLAYING`), translucent pause overlay (`PAUSED`), and game-over screen (`GAME_OVER`) with instant restart.
- **Mouse Aiming & Dual Firing:** Aim smoothly toward the cursor using `atan2`, and fire with either `Spacebar` (held cooldown) or `Left Click`.
- **Multi-Edge Enemy Spawning:** Enemies spawn randomly from the top, bottom, left, or right edges and steer directly toward the player.
- **Parallax Starfield & Explosions:** 120 drifting stars at varying speeds plus expanding dual-ring (`YELLOW` and `ORANGE_RED`) explosion effects.
- **HUD & Scoring:** Real-time health (`100` start, `-10` on collision) and score (`+10` per destroyed enemy) counters.

## Controls

| Action | Input |
| :--- | :--- |
| **Move** | `W`, `A`, `S`, `D` |
| **Aim** | Mouse cursor |
| **Shoot** | `Spacebar` (hold) or `Left Click` |
| **Start Game** | `Enter` / `Return` (on menu) |
| **Pause / Resume** | `Esc` |
| **Restart** | `R` (on Game Over) |

## Project Structure

```text
.
├── main.py          # Gamewindow, classes (Enemy, bullet, Explosion), and entry point
└── README.md
