# FIRELINE-AI
## PS1 - THE WIND SHIFT

FIRELINE-AI is an educational wildfire simulation prototype.

### Technology Stack
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- FastAPI
- Uvicorn
- SQLite
- python-dotenv

### Features
- 64x64 grid-based fire simulation.
- Rule-based environmental risk calculation.
- Wind shift at step 5.
- Unit F002 failure at step 8.
- Secondary ignition at step 11.
- Dynamic resource allocation.
- Baseline vs adapted comparison.
- Interactive Streamlit dashboard.

### Verified Simulation
Initial conditions: 32°C, 45% humidity, North wind at 15 km/h.

Adapted results:
- 15 simulation steps.
- 28 burning cells.
- 232 burned cells.
- 260 total affected cells.
- 11 fire fronts.
- Average risk: 35.61.

### Resource Allocation
- F003: High Zone.
- F001: Moderate Zone.
- F002: Failed.

### Baseline vs Adapted
| Metric | Baseline | Adapted |
|---|---:|---:|
| Affected cells | 180 | 260 |
| Burning cells | 9 | 28 |
| Fire fronts | 6 | 11 |
| Average risk | 29.08 | 35.61 |

The adapted scenario includes three additional mission events. It does not demonstrate improved fire containment.

### Controlled Experiment
The controlled experiment produced identical results for baseline and response-enabled configurations: 260 affected cells and 35.61 average risk.

It validates reproducibility, not suppression effectiveness.

### Architecture
- ai_engine: Fire spread and risk.
- agents: Unit management and allocation.
- backend: Events and simulation.
- frontend: Dashboard.
- app: Application support.
- tests: Controlled experiment.

### Limitations
- Synthetic educational data.
- Rule-based risk prediction, not trained ML.
- No real firefighting control.
- Resource allocation does not modify fire spread.
- Not a real-world wildfire prediction system.

### Run
Install dependencies:
pip install -r requirements.txt

Start dashboard:
python -m streamlit run app.py

Run simulation:
python -m backend.strategy_comparison

Run agent tests:
python -m agents.test_agents

Run controlled experiment:
python -m tests.controlled_experiment
