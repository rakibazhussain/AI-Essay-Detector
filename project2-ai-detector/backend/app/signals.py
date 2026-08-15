import re
import numpy as np

def split_sentences(text: str) -> list[str]:
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s for s in sentences if s]

def burstiness(sentence_scores: list[float]) -> float:
    if len(sentence_scores) < 2:
        return 0.0
    return float(np.std(sentence_scores))

def ngram_diversity(text: str, n: int = 3) -> float:
    words = text.lower().split()
    if len(words) < n:
        return 1.0
    ngrams = [tuple(words[i:i+n]) for i in range(len(words) - n + 1)]
    return len(set(ngrams)) / len(ngrams)

def sentence_length_variance(sentences: list[str]) -> float:
    lengths = [len(s.split()) for s in sentences]
    if len(lengths) < 2:
        return 0.0
    return float(np.std(lengths))