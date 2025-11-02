# Time-Series Signal Modeling for Decentralized Markets
Minimal, research-style repo to demonstrate data collection, signal modeling, and evaluation on synthetic or CSV price-series data.

## What this shows (for Mila reviewers)
- Problem definition: detect short-term inefficiencies and anomalies in price dynamics
- Methods: rolling correlations, moving-average crossovers, z-score anomaly flags
- Evaluation: MAE/MAPE for forecasting baseline; precision/recall for anomaly flags; latency budget simulation

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
python src/train.py --generate-synthetic 10000 --window 60
python src/evaluate.py --input runs/last_run.json
python src/backtest.py --input runs/last_run.json --fee 0.0005
```
Outputs live under `runs/` with metrics JSON.

## Files
- `src/train.py` – trains simple signal models (MA/EMA/corr) and saves metrics
- `src/evaluate.py` – computes anomaly detection quality and summary
- `src/backtest.py` – naive cross-over backtest with fee and latency knobs
- `data/` – optional CSVs (`timestamp,price`); otherwise synthetic generation

## Notes
- The goal is *reproducibility & evaluation design*, not profit claims.
- Keep commits focused: data → method → eval → discussion.
