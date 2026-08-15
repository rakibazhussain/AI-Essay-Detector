"""
Quick evaluation: runs the detector against your human and machine essay CSVs
and prints how well it separates them, so you have real numbers to report.
Run from inside backend/ with venv active: python eval/evaluate.py
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "app"))

import pandas as pd
from detector import analyze_essay

human = pd.read_csv("data/raw/human_essays.csv")
machine = pd.read_csv("data/raw/machine_essays.csv")

# Only test against human essays matching the same prompts you generated machine essays for,
# so it's a fair apples-to-apples comparison
matched_prompts = machine["prompt_name"].unique().tolist()
human_subset = human[human["prompt_name"].isin(matched_prompts)].sample(
    n=min(len(machine), len(human)), random_state=42
)

results = []

for _, row in human_subset.iterrows():
    r = analyze_essay(str(row["full_text"]))
    results.append({"true_label": "human", "predicted": "ai" if r["likely_ai_written"] else "human",
                     "prompt": row["prompt_name"]})

for _, row in machine.iterrows():
    r = analyze_essay(str(row["text"]))
    results.append({"true_label": "ai", "predicted": "ai" if r["likely_ai_written"] else "human",
                     "prompt": row["prompt_name"]})

df = pd.DataFrame(results)
correct = (df["true_label"] == df["predicted"]).sum()
total = len(df)

print(f"\nTotal test essays: {total}")
print(f"Correct: {correct}")
print(f"Accuracy: {correct/total:.2%}\n")
print("Confusion breakdown:")
print(df.groupby(["true_label", "predicted"]).size())
print("\nFull results:")
print(df)

df.to_csv("eval/results.csv", index=False)
print("\nSaved detailed results to eval/results.csv")