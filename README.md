# Smart Canteen Food Waste Planner (ML-05)

An academic machine learning and decision analytics project designed to forecast item-level canteen demand, recommend food preparation quantities, and support data-driven decisions to reduce food waste.

## Project Overview

The Smart Canteen Food Waste Planner helps canteen managers make better food preparation decisions by analysing historical demand patterns, estimating future requirements, and comparing preparation strategies.

The project combines demand forecasting, inventory reconciliation, scenario simulation, and manager controls in an interactive Streamlit dashboard.

## Key Features

- **Overview Dashboard:** Displays key performance indicators and canteen performance charts.
- **Demand Forecasting:** Estimates item-level demand using a trained machine learning model.
- **Preparation Planner:** Provides preparation quantity recommendations.
- **Scenario Simulator:** Compares preparation strategies and estimated costs.
- **Inventory Audit:** Supports reconciliation of prepared, sold, leftover, and disposed quantities.
- **Manager Controls:** Allows manual quantity overrides and saves manager decisions.
- **Model Evaluation:** Displays model performance metrics and comparisons.

## Technology Stack

- Python
- Pandas
- Streamlit
- Plotly
- Scikit-learn
- Machine Learning
- Pytest

## Important Data Disclosure

The included 84-day, 12-item dataset is **synthetic simulation data**, not real canteen observations.

The `actual_demand` column represents simulation-only ground truth for controlled model evaluation. It must never be used as a prediction-time feature.

The project also includes a blank template for two genuine spot-count days. It should only be completed using real observations collected with appropriate permission.

## Requirements

- Python 3.10 or later
- pip

## Installation and Setup

### Windows (PowerShell)

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following commands:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py -m src.data_generator
py -m src.train_model
streamlit run app.py
```

If PowerShell blocks virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.data_generator
python -m src.train_model
streamlit run app.py
```

Open the local Streamlit URL displayed in the terminal. The default address is:

http://localhost:8501

## Running Tests

From the project root directory, run:

```bash
py -m pytest tests -q
```

The project test suite contains 10 automated tests.

## Optional API

Train the model first, then start the API using:

```bash
uvicorn src.api:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Deployment

The Streamlit application can be deployed using Streamlit Community Cloud.

For Render deployment:

- Build command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`

A persistent disk may be required if saved manager overrides must survive application restarts.

For a separate React frontend, deploy the frontend as a static site and the API as a Python web service. Configure CORS to allow only the intended frontend origin before public production use.

## Limitations

- Synthetic data does not establish actual campus canteen performance.
- Stock-out rows are excluded from model training because recorded sales may be lower than true demand.
- This exclusion may introduce selection bias.
- The synthetic benchmark uses simulated historical ground truth for lag features. Real deployment requires completed historical logs and appropriate treatment of censored demand.
- The scenario simulator is an educational cost model, not a formal accounting system.
- Shelf-life information is presented to managers; the application does not make food safety decisions.
- Savings should not be claimed without evaluation against a declared holdout period and documented cost assumptions.

## Requirement Traceability

The project requirement mapping and acceptance testing documents are available at:

- `docs/requirement_traceability.csv`
- `docs/acceptance_test_plan.md`

## Project Status

The dashboard implementation and automated test suite have been completed and checked.

**Smart Canteen Food Waste Planner – ML-05**

*Smarter Decisions. Better Preparation. Less Food Waste.*