import argparse, json, os, time
import numpy as np
import pandas as pd

def gen_synth(n=5000, seed=42):
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    trend = 0.0001 * t
    noise = rng.normal(0, 0.01, size=n)
    shocks = np.zeros(n)
    for k in range(100, n, 1000):
        shocks[k:k+5] += rng.normal(0, 0.08, size=5)
    price = 100 * (1 + trend + noise + shocks).cumsum() / n + 100
    ts = pd.DataFrame({"timestamp": pd.date_range("2020-01-01", periods=n, freq="min"),
                       "price": price})
    return ts

def rolling_features(df, window=60):
    df = df.copy()
    df["ret"] = df["price"].pct_change()
    df["ma"] = df["price"].rolling(window).mean()
    df["ema"] = df["price"].ewm(span=window, adjust=False).mean()
    df["ma_cross"] = np.sign(df["ema"] - df["ma"])
    df["zret"] = (df["ret"] - df["ret"].rolling(window).mean())/ (df["ret"].rolling(window).std()+1e-9)
    return df.dropna()

def forecast_baseline(df):
    # naive 1-step forecast using EMA
    y_true = df["price"].shift(-1).dropna()
    y_pred = df["ema"].shift(0).loc[y_true.index]
    err = y_pred - y_true
    mae = float(np.abs(err).mean())
    mape = float((np.abs(err)/np.clip(y_true,1e-9,None)).mean())
    return {"mae": mae, "mape": mape}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", type=str, help="CSV with timestamp,price")
    ap.add_argument("--generate-synthetic", type=int, default=0, help="Length of synthetic series")
    ap.add_argument("--window", type=int, default=60)
    ap.add_argument("--outdir", type=str, default="runs")
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    if args.csv:
        df = pd.read_csv(args.csv)
    else:
        n = args.generate_synthetic if args.generate_synthetic>0 else 5000
        df = gen_synth(n=n)

    df = rolling_features(df, window=args.window)
    fc = forecast_baseline(df)
    # anomaly flags via z-score
    thresh = 3.0
    anomalies = (np.abs(df["zret"])>thresh).astype(int).sum()

    out = {
        "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "window": args.window,
        "rows": int(len(df)),
        "metrics": fc,
        "anomaly_flags": int(anomalies),
        "notes": "EMA baseline; z-score anomaly flags; reproducible synthetic if no CSV.",
    }
    path = os.path.join(args.outdir, "last_run.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"Saved metrics to {path}")

if __name__ == "__main__":
    main()
