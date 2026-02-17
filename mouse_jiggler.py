#!/usr/bin/env python3
"""
Mouse Jiggler — Moves the cursor periodically to prevent inactivity detection.
CLI only (no GUI), so it works without tkinter.
"""

import argparse
import random
import sys
import time

try:
    import pyautogui
except ImportError:
    print("Installing pyautogui...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pyautogui"])
    import pyautogui

# Disable pyautogui fail-safe (moving to corner to abort) so it doesn't interfere
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0


def jiggle(radius: int = 3) -> None:
    """Move the mouse by a small random offset and back to simulate activity."""
    try:
        dx = random.randint(-radius, radius)
        dy = random.randint(-radius, radius)
        pyautogui.moveRel(dx, dy, duration=0.1)
        pyautogui.moveRel(-dx, -dy, duration=0.1)
    except Exception:
        pass


def main():
    parser = argparse.ArgumentParser(description="Mouse jiggler — prevents inactivity detection.")
    parser.add_argument(
        "-i", "--interval",
        type=int,
        default=30,
        metavar="SEC",
        help="Seconds between jiggles (default: 30, min: 5, max: 300)",
    )
    args = parser.parse_args()
    interval = max(5, min(300, args.interval))

    print(f"Mouse jiggler started — jiggling every {interval}s. Press Ctrl+C to stop.")
    try:
        while True:
            jiggle()
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
