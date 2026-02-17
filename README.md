# Mouse Jiggler

Moves the mouse cursor slightly at a set interval to prevent inactivity detection (sleep, away status, etc.).

## Run

```bash
pip install -r requirements.txt
python mouse_jiggler.py
```

## macOS

To allow the app to move the mouse, grant **Accessibility** permission:

1. **System Settings → Privacy & Security → Accessibility**
2. Add your terminal (e.g. Terminal, iTerm, Cursor) or **Python** if you run the script from Finder.
3. Enable the checkbox for it.

Without this, movements may be ignored.

## Usage

```bash
python mouse_jiggler.py              # jiggle every 30s (default)
python mouse_jiggler.py -i 60        # jiggle every 60s
python mouse_jiggler.py --interval 15
```

- The cursor is moved by a few pixels and back so it stays in place.
- Press **Ctrl+C** to stop.
