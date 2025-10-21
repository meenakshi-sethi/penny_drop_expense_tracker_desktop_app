# Penny Drop — Expense Tracker (development README)

Short guide to set up a local development environment, run the app, and handle common issues (PyQt6 imports on macOS).

## Prerequisites
- macOS / Linux / Windows with Python 3.10+ installed. (This project was tested with Python 3.13 in a virtualenv.)

## Quick start — run locally
1. Create a virtual environment (from the project root):

```bash
python -m venv venv
```

2. Activate the virtual environment:

On macOS / Linux (zsh/bash):

```bash
source venv/bin/activate
```

On Windows (PowerShell):

```powershell
venv\Scripts\Activate.ps1
```

3. (Optional but recommended) Upgrade pip inside the venv:

```bash
python -m pip install --upgrade pip
```

4. Install project dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python main.py
```

If you prefer not to activate the venv, run with the venv Python explicitly:

```bash
./venv/bin/python main.py
```

## Notes about requirements and freezing
- While developing you can keep `requirements.txt` minimal (e.g. `pyqt6`) so you can upgrade packages freely.
- When you need a reproducible environment for CI, testing, or sharing, create a pinned file:

```bash
# after installing packages you want pinned
./venv/bin/pip freeze > requirements-pinned.txt
```

- Use `requirements-pinned.txt` for deployments or CI to ensure identical installs.

## Common troubleshooting
- Error: `ModuleNotFoundError: No module named 'PyQt6'`
  - Make sure the virtualenv is activated before running `python main.py`.
  - Or run the app explicitly with the venv Python: `./venv/bin/python main.py`.
  - Verify PyQt6 is installed in the venv:

```bash
./venv/bin/pip show PyQt6 || ./venv/bin/pip list | grep PyQt
```

- If installation of `pyqt6` fails on macOS, make sure `pip` is up-to-date (see step 3). PyQt publishes platform wheels; upgrading pip usually fixes compatibility issues.

## Developing the app
- Edit the UI and logic in `app.py` and use `main.py` to run the window.
- Keep your environment active while working so imports resolve to the venv packages.

## Useful commands summary (zsh)

```bash
python -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

## Next steps / tips
- If you want reproducible installs for CI, add a `requirements-pinned.txt` as described above.
- Consider using `pip-tools` or `poetry` as your project grows.

---
If anything here doesn't work for your machine, tell me the exact error and your macOS CPU (Intel or Apple Silicon) and I'll give targeted steps.
