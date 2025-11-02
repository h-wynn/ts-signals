# Time-Series Signal Modeling for Decentralized Markets

This repository demonstrates applied research on **time-series anomaly detection and signal evaluation** in decentralized markets.  
It was designed as part of an applied AI study on **market feedback stability** and **self-correcting system behavior** using modern deep learning tools.

---

## 🔍 Project Overview

The project explores how decentralized market data (e.g., order-book movements) can be modeled to detect short-term instability signals.  
The focus is on **reproducible research** and **transparent evaluation** rather than profit prediction.

**Core goals:**
- Build and evaluate simple signal models (rolling correlation, volatility flags, anomaly detection)
- Analyze stability and feedback effects in unregulated environments
- Provide a minimal, transparent example of deep learning applied to financial dynamics

---

## ⚙️ Tech Stack

| Component | Description |
|------------|-------------|
| **Language** | Python 3.x |
| **Libraries** | PyTorch, NumPy, Pandas, Matplotlib |
| **Environment** | Tested locally and on Colab |
| **Structure** | Modular scripts for train, evaluate, and backtest |

---

## 📁 Repository Structure

```
ts-signals/
├── requirements.txt # Python dependencies
├── src/
│ ├── train.py # Model training loop
│ ├── evaluate.py # Performance metrics (MAE, MAPE, hit-rate)
│ └── backtest.py # Rolling test harness for signal robustness
└── README.md # You are here
```

---

## 🧠 Methodology

The workflow is built around three steps:
1. **Training:**  
   Simulated data or time-series imported from CSV is used to fit the signal model.
2. **Evaluation:**  
   Custom metrics (MAE/MAPE, hit-rate) measure predictive stability and delay impact.
3. **Backtesting:**  
   The trained model is evaluated under new volatility regimes to test generalization.

This approach follows the **research ethics of interpretability and reproducibility**, central to Mila’s open science values.

---

## 📈 Results (Example)

| Metric | Description | Example Value |
|---------|--------------|----------------|
| MAE | Mean Absolute Error | 0.0132 |
| MAPE | Mean Absolute Percentage Error | 2.45% |
| Hit Rate | Correct signal ratio | 86.4% |

---

## 🧩 Research Relevance

This repository aligns with **Mila’s mission** in applied AI:
- Emphasizing **model evaluation transparency**  
- Building **interpretable, ethically aware** deep learning systems  
- Exploring how AI can stabilize real-world feedback systems  

---

## 🧾 License

This project is for **educational and research purposes**.  
Please cite the repository if used in academic or applied contexts.

> “Understanding markets through stability, not speculation.”
