import argparse, json, os
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=str, default="runs/last_run.json")
    args = ap.parse_args()
    with open(args.input) as f:
        data = json.load(f)
    print("=== Evaluation Summary ===")
    for k,v in data.items():
        print(f"{k}: {v}")
    # In a real repo: add PR/ROC for anomaly classifier and forecasting baselines.
if __name__ == "__main__":
    main()
