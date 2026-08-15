import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "app"))

import pandas as pd
from model import sentence_perplexities
from signals import split_sentences, burstiness, ngram_diversity, sentence_length_variance

human = pd.read_csv("data/raw/human_essays.csv")
machine = pd.read_csv("data/raw/machine_essays.csv")

matched_prompts = machine["prompt_name"].unique().tolist()
human_subset = human[human["prompt_name"].isin(matched_prompts)].sample(
    n=min(len(machine), len(human)), random_state=42
)

rows = []

for _, row in human_subset.iterrows():
    sentences = split_sentences(str(row["full_text"]))
    scores = sentence_perplexities(sentences)
    rows.append({
        "label": "human",
        "burstiness": round(burstiness(scores), 3),
        "ngram_div": round(ngram_diversity(str(row["full_text"])), 3),
        "len_var": round(sentence_length_variance(sentences), 3),
    })

for _, row in machine.iterrows():
    sentences = split_sentences(str(row["text"]))
    scores = sentence_perplexities(sentences)
    rows.append({
        "label": "ai",
        "burstiness": round(burstiness(scores), 3),
        "ngram_div": round(ngram_diversity(str(row["text"])), 3),
        "len_var": round(sentence_length_variance(sentences), 3),
    })

df = pd.DataFrame(rows)
print(df.to_string(index=False))
print("\nAverages by label:")
print(df.groupby("label")[["burstiness", "ngram_div", "len_var"]].mean())