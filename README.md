# OpenEnv Inbox Manager (HF Space Qualified)

## Overview
OpenEnv Inbox Manager: RL environment for inbox tasks (classify, prioritize, summarize emails). HF Space deployable with Gradio UI, OpenAI inference, Docker.

Supports automated validation: reset()/step()/state() endpoints, baseline reproduction, graders (scores 0-1).

## Setup
1. Copy `.env.example` → `.env` & fill vars.
2. `python -m venv .venv && .venv/Scripts/activate && pip install -r requirements.txt`
3. Run: `.venv/Scripts/python.exe app.py` (Gradio UI @ http://127.0.0.1:7860)

## HF Space Deployment
- Push to HF repo → Auto-deploys via Gradio/Dockerfile (EXPOSE 7860, server-name 0.0.0.0).
- Ping `/` returns 200, `/reset` responds Obs.

## Inference
`python inference.py` - OpenAI agent loop, [START]/[STEP]/[END] logs.

## Validation
`python validator.py` - Tests Docker build, inference, baseline, env (scores 0-1).

## Project Structure
```
.
├── app.py              # Gradio UI + endpoints
├── inference.py        # Agent script (mandatory)
├── env/environment.py  # InboxEnv (typed reset/step/state)
├── scripts/baseline.py # Reproducible baseline
├── configs/openenv.yaml # Spec + 3+ tasks/graders
├── validator.py        # Pre-submission checker
├── Dockerfile          # Builds/runs
├── requirements.txt
├── .env.example        # Env vars
└── README.md
```

## Compliance
- OpenEnv spec: openenv.yaml, typed Pydantic models.
- Baseline/inference run <20min on 2vCPU/8GB.
- 4 tasks (3+), graders return 0.0-1.0.

Test locally, run validator, submit to HF!
├── requirements.txt       # Dependencies: pydantic, gradio
├── Dockerfile             # Docker support
├── TODO.md                # Task progress tracker
└── .venv/                 # Python virtual environment (created)
```

## Quick Start
1. **Setup virtual environment** (already done):
   ```
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   ```

2. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```
   (Installs `gradio` and `pydantic`; Gradio pulls additional deps like fastapi, uvicorn.)

3. **Run the app**:
   ```
   .venv\Scripts\python.exe app.py
   ```
   - Opens Gradio UI (local URL printed in terminal, e.g., http://127.0.0.1:7860).
   - UI has a "Check console for output" button.
   - **Expected**: Button click fails with `ImportError: No module named 'env.environment'` (InboxEnv missing – project incomplete).

## Expected Behavior
- Gradio launches successfully.
- Interacting with UI attempts to run baseline logic but fails due to unimplemented `InboxEnv` (from `env.environment`).
- Dataset exports (e.g., `.gradio/flagged/dataset1.csv`) generated on interactions.
- Baseline script (`scripts/baseline.py`) simulates RL loop: reset → classify emails → step → score.

## Next Steps (from TODO.md)
- Implement `InboxEnv` in `env/environment.py`.
- Fix imports and complete RL environment.
- Test full pipeline.

## Development
- Uses Python 3.x.
- Activate venv before running scripts.
- For Docker: `docker build -t openenv-inbox . && docker run -p 7860:7860 openenv-inbox`.

## Troubleshooting
- **ModuleNotFoundError: gradio**: Re-run `pip install gradio`.
- Gradio not accessible: Check firewall/port 7860; use `--share` flag for public URL: `.venv\Scripts\python.exe app.py --share`.

Happy developing! 🚀
