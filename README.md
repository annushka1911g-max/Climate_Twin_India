# ClimateTwin India

### Explore local heat and drought risk. Turn climate signals into practical questions.

ClimateTwin India is an interactive Streamlit prototype for exploring sample climate-risk indicators across six districts in Uttar Pradesh. It brings district comparisons, simple scenario controls, a geographic view, and adaptation prompts together in one lightweight dashboard.

> **Prototype, not a forecast:** the included district values are illustrative sample data. The forecast and scenario calculations are transparent demonstration formulas, not trained or validated AI models. The app does not currently use live weather, satellite, or government data and must not be used for emergency decisions.

## What you can explore

- **District snapshot** — review sample temperature, rainfall, heat-risk, and drought-risk indicators for Banda, Hamirpur, Jhansi, Kanpur, Lucknow, and Mahoba.
- **District comparison** — compare the included sample values with an interactive chart.
- **Forecast explorer** — change temperature and recent-rainfall inputs to see the output of a deliberately simple rainfall formula.
- **What-if scenarios** — explore how illustrative heat and drought scores respond to temperature and rainfall changes.
- **Risk map** — view district locations and compare sample heat-risk scores; download the bundled data as CSV.
- **Adaptation planner** — browse general preparedness prompts matched to the selected sample risk scores.

## Run locally

### Requirements

- Python 3.10 or later
- pip

### Setup

```bash
git clone https://github.com/annushka1911g-max/Climate_Twin_India.git
cd Climate_Twin_India

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

python -m pip install -r requirements.txt
streamlit run ISRO.py
```

Streamlit prints a local URL (typically `http://localhost:8501`) when the app is ready.

## How the demo calculations work

The app keeps its assumptions visible so the interface can be explored without implying forecast skill:

- **Rainfall estimate:** `(temperature × 0.1) + (recent rainfall × 0.2)`, with negative outputs clamped to zero.
- **Scenario heat score:** sample heat-risk score plus `5 × temperature change`, clamped to the 0–100 range.
- **Scenario drought score:** sample drought-risk score minus `0.35 × rainfall change (%)`, clamped to the 0–100 range.

These formulas exist only to demonstrate interactive controls and decision-support UX. They are not calibrated against observations, do not quantify uncertainty, and should not be interpreted as predictive science.

## Project structure

```text
.
├── ISRO.py          # Streamlit application and bundled illustrative district data
├── requirements.txt # Python dependencies
└── README.md        # Project overview and run instructions
```

## Data, interpretation, and responsible use

- Sample values are embedded directly in the app for demonstration.
- The district coordinates and risk values are not an official geospatial or hazard dataset.
- For current conditions and warnings, consult the India Meteorological Department (IMD), district authorities, and relevant local experts.
- Adaptation prompts are general starting points, not site-specific engineering, health, or agricultural guidance.

## Roadmap

- Connect a documented, quality-checked climate and weather data source.
- Add data provenance, observation dates, and clear uncertainty for every indicator.
- Replace demonstration formulas with validated models and evaluate performance across regions and seasons.
- Add finer-grained geography, accessibility improvements, and feedback from local stakeholders.

## Contributing

Issues and pull requests are welcome. Please include the motivation, steps to reproduce or validate the change, and any data-source or model assumptions. Do not submit private, sensitive, or unlicensed datasets.
