# DECODERS (Safe Security Awareness Demo)

This is a safe, educational GUI wrapper for the security-awareness demo originally written as a console script.

Important: This program is explicitly educational and does NOT perform any real token stealing or destructive actions. The buttons labelled "Discord token grabber" and "Discord nuker" run safe simulations and/or show safety information only.

Files:
- `decoders_demo.py` — Main Tkinter GUI application.

Run locally (Windows PowerShell):

```powershell
python decoders_demo.py
```

Real-time simulation mode
- Open the app, click "Run Demo" → "Discord token grabber (Simulation)". In that window you'll find a "Start Real-time Simulation" button, a speed slider, a live log, and a progress bar. This runs a background worker that produces simulated steps in real time for educational purposes only.

Packaging to a single Windows executable (optional):

1. Install PyInstaller:

```powershell
python -m pip install --user pyinstaller
```

2. Build a one-file executable:

```powershell
python -m PyInstaller --onefile decoders_demo.py --name DECODERS
```

3. The built executable will be in the `dist` folder (e.g. `dist\DECODERS.exe`).

Notes and safety:
- This project will only ever write simulated token strings when you choose the "Store SIMULATED tokens" button. Do not use this project to attempt or enable real attacks.
- I cannot access your machine directly; you must run and package the program yourself following the steps above.

If you want, I can also:
- Add an installer script or an icon for the executable.
- Add a small unit test or a packaged Windows icon.

Tell me which of the above you want next.
