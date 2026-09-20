---
name: "Prepare Mission Control Prototype"
description: "Repair and verify the Sarion Mission-Control prototype for a basic Windows showcase."
argument-hint: "Optional: describe the current startup error, Python version, or showcase constraint."
agent: "Mission Control Recovery"
---

Make the Sarion Mission-Control prototype runnable and showcase-ready at a basic local level.

User context or current error:
${input}

Follow this order:
1. Inspect the repository and identify the real application root, entrypoint, dependency declarations, model files, and current working-tree changes. Do not overwrite unrelated user work.
2. Reproduce the startup issue from a clean PowerShell-oriented workflow and record the first meaningful error.
3. Form one falsifiable local hypothesis and run one cheap check before changing code.
4. Repair the smallest root cause. Address Python/package version mismatches, import paths, relative paths, startup-time YOLO loading, database initialization, and camera availability only as evidence requires.
5. Make the basic prototype usable without physical camera hardware when possible. Preserve the existing simulation endpoint and UI rather than replacing them.
6. Add or update only focused smoke coverage needed to prove the app imports, starts, serves a page/status endpoint, and can exercise a no-camera simulation path when a suitable asset is available.
7. Update the nearest README with exact Windows PowerShell setup, activation, install, launch, URL, model placement, and troubleshooting instructions.
8. Run the final executable checks from the documented directory and report every command and result.

Do not retrain the model, alter dataset labels, remove weights or generated assets, introduce a new framework, or claim production readiness. Stop only after the documented prototype launch and at least one camera-independent smoke check pass, or clearly identify the concrete blocker and leave the repository in the best verified state possible.

End with:
- Status
- Root cause and fix
- Files changed
- Verification commands/results
- Exact PowerShell run steps and URL
- Known limitations and next technical risks
