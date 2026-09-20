---
name: "Mission Control Python"
description: "Use for Python, FastAPI, YOLO, SQLite, and Windows setup changes in Sarion Mission-Control."
applyTo: "Mission-Control/**/*.py, Mission-Control/requirements.txt, Mission-Control/**/*.md, README.md"
---

- Treat `Mission-Control/` as the application root; preserve its `app.main:app` import path and `python run.py` entrypoint unless a verified fix requires otherwise.
- Use pathlib or paths derived from the application root for model, template, static, capture, and database paths. Do not rely on the process current directory accidentally.
- Keep camera access optional for health checks and demos. A missing or unavailable webcam must not prevent the web app from serving its landing page, status API, or simulation workflow.
- Avoid constructing heavyweight optional resources at module import time when that can make every route fail. Prefer explicit startup/lazy initialization with actionable errors and a usable degraded mode.
- Keep FastAPI route behavior and Jinja template context compatible with existing pages unless the change is required to fix a runtime error.
- Pin or bound dependencies only after checking Python-version and package compatibility. Keep requirements minimal and document why non-obvious versions are needed.
- Validate changes with `python -m compileall Mission-Control/app Mission-Control/run.py`, an import/startup smoke check, and the narrowest relevant API or test check.
- Update the nearest README when commands, paths, environment variables, model placement, or hardware requirements change.
- Do not modify datasets, training artifacts, weights, or generated static simulation files as part of setup recovery.
