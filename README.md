# FIRELINE-AI
## PS1 — THE WIND SHIFT

FIRELINE-AI is an educational, deterministic wildfire-grid simulation prototype. It uses synthetic data and simplified rules. It is **not** a real-world wildfire forecast, emergency-response tool, or operational firefighting system.

## Features

- 64 × 64 synthetic grid (4,096 cells).
- Rule-based environmental risk scoring (not trained machine learning).
- PS1 event sequence: wind shift at step 5, F002 unit failure at step 8, and secondary ignition at step 11.
- Synthetic response-unit allocation and deployment metrics.
- Baseline and adapted scenario comparison.
- Streamlit home page and command-centre dashboard.
- Repeatable regression tests and a controlled allocation experiment.

## Technology

- Python 3.10 or later
- Streamlit
- NumPy and Pandas
- Plotly

## Setup

Create and activate a virtual environment (recommended):

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the dashboard

From the project root (the folder containing `app.py`):

```bash
python -m streamlit run app.py
```

Streamlit prints a local URL in the terminal. Open that URL in your browser.

## Run the simulation and tests

Run the PS1 simulation:

```bash
python -m backend.ps1_simulation_manager
```

Run the baseline/adapted scenario comparison:

```bash
python -m backend.strategy_comparison
```

Run the agent allocation demonstration:

```bash
python -m agents.test_agents
```

Run all regression tests:

```bash
python -m unittest discover -s tests -v
```

Run the controlled response-allocation experiment:

```bash
python -m tests.controlled_experiment
```

## Verified PS1 scenario behaviour

The default 15-step synthetic mission executes these events:

| Step | Event | Result |
|---:|---|---|
| 5 | Wind shift | North 15 km/h → South 35 km/h |
| 8 | Unit failure | F002 marked unavailable |
| 11 | Secondary ignition | Additional ignition at grid cell (48, 45) |

With the current default seed and settings, the adapted run ends with 28 burning cells, 232 burned cells, 3,836 unburned cells, 260 total affected cells, and 11 fire fronts. These are simulation outputs, not real-world predictions.

## How to interpret comparisons

The dashboard's **Baseline** scenario runs without the injected PS1 events. The **Adapted** scenario includes the wind shift, unit failure, and secondary ignition. They share the same starting settings, but they do not represent identical event conditions; the difference must not be presented as proof that response actions improve or worsen containment.

The controlled experiment instead runs the same PS1 events twice, with resource reallocation enabled and disabled. Current test results show identical fire-grid outcomes. This is expected because resource allocation currently records deployment assignments but does not feed back into fire propagation.

## Project structure

```text
FIRELINE-AI-merged/
├── app.py
├── config.py
├── requirements.txt
├── agents/
├── ai_engine/
├── backend/
├── frontend/
└── tests/
```

## Limitations

- Synthetic educational grid and simplified spread rules.
- Risk prediction is rule-based, not trained ML.
- Resource assignments do not change fire spread or demonstrate suppression effectiveness.
- No real sensor feed, geospatial validation, or field-tested response model.
- Not suitable for real-world fire prediction, dispatch, or safety decisions.
