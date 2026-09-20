# SARION File Map

```text
Sarion/
├── Mission-Control/
│   ├── app/
│   │   ├── api/
│   │   │   ├── endpoints.py
│   │   │   ├── settings.py
│   │   │   └── simulation.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   ├── drone_state.py
│   │   │   └── settings/
│   │   ├── models/
│   │   │   └── models.py
│   │   ├── services/
│   │   │   ├── detector.py
│   │   │   ├── planner.py
│   │   │   ├── drone/
│   │   │   ├── mission/
│   │   │   └── simulation/
│   │   ├── static/
│   │   │   └── simulations/
│   │   └── templates/
│   │       ├── dashboard.html
│   │       ├── landing.html
│   │       ├── layout.html
│   │       ├── mission_brief.html
│   │       └── settings.html
│   ├── best.pt
│   ├── requirements.txt
│   └── run.py
├── demo/
│   └── images/
│       └── sarion_demo.jpg
├── scripts/
│   ├── demo_detection.py
│   ├── showcase_demo.py
│   └── smoke_test.py
├── runs/
│   └── detect/
│       ├── train/
│       └── train2/
├── .github/
│   ├── agents/
│   ├── instructions/
│   └── prompts/
├── ARCHITECTURE.md
├── DEMO_SCRIPT.md
├── INTERVIEW_QA.md
├── ROADMAP.md
├── SHOWCASE.md
├── SETUP.md
├── TROUBLESHOOTING.md
└── README.md
```

## Important directories

- `Mission-Control/`: Main FastAPI application and its model/static/template resources.
- `Mission-Control/app/api/`: HTTP route modules. `endpoints.py` contains mission/status routes; `simulation.py` contains image-upload detection flow.
- `Mission-Control/app/core/`: Configuration, database setup, drone state, and settings management.
- `Mission-Control/app/models/`: SQLModel database entities.
- `Mission-Control/app/services/`: Detection, planning, mission coordination, simulated drone, and image simulation logic.
- `Mission-Control/app/services/drone/`: Drone interface and simulated drone implementation.
- `Mission-Control/app/services/mission/`: Survivor persistence and delivery mission coordination.
- `Mission-Control/app/services/simulation/`: A* pathfinding and OpenCV image simulation engine.
- `Mission-Control/app/templates/`: Jinja pages used by the dashboard and supporting views.
- `Mission-Control/app/static/`: Browser-served generated/static assets, including simulation output directories.
- `demo/images/`: Small, project-owned input used by the reproducible showcase.
- `scripts/`: Human/demo and validation entrypoints.
- `runs/detect/`: Existing training outputs and validation artifacts. These are not required for normal app startup.
- `.github/`: Workspace agent, instruction, and prompt customizations for project recovery work.

## Common entrypoints

- Start server: `Mission-Control/run.py`
- One-command showcase: `scripts/showcase_demo.py`
- Direct detection demo: `scripts/demo_detection.py`
- Full smoke test: `scripts/smoke_test.py`
