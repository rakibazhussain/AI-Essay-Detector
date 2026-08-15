from model import sentence_perplexities
from signals import split_sentences, burstiness, ngram_diversity, sentence_length_variance

def analyze_essay(text: str) -> dict:
    sentences = split_sentences(text)
    scores = sentence_perplexities(sentences)

    overall_burstiness = burstiness(scores)
    overall_ngram_div = ngram_diversity(text)
    overall_len_var = sentence_length_variance(sentences)

    # Thresholds calibrated against a small pilot sample (6 human / 6 AI essays,
    # matched prompts). sentence_length_variance was the most discriminating
    # signal in this sample (human essays showed more varied sentence lengths);
    # burstiness and n-gram diversity did not separate the groups as cleanly
    # at this sample size / with this model, and are weighted lower as a result.
    # See eval/report.md for the full discussion.
    reasons_essay_level = []
    ai_score = 0

    if overall_len_var < 9.0:
        ai_score += 2
        reasons_essay_level.append("Sentence lengths are unusually consistent (low variance)")
    if overall_burstiness < 0.55:
        ai_score += 1
        reasons_essay_level.append("Lower-than-typical variation in predictability across sentences")
    if overall_ngram_div > 0.98:
        ai_score += 1
        reasons_essay_level.append("Very high phrase-level diversity with little repetition")

    likely_ai = ai_score >= 2

    flagged = []
    for i, sent in enumerate(sentences):
        flagged.append({
            "sentence": sent,
            "score": round(scores[i], 3) if i < len(scores) else None,
            "flagged": likely_ai,
            "reasons": reasons_essay_level if likely_ai else [],
        })

    return {
        "sentences": flagged,
        "overall_burstiness": round(overall_burstiness, 3),
        "overall_ngram_diversity": round(overall_ngram_div, 3),
        "overall_sentence_length_variance": round(overall_len_var, 3),
        "likely_ai_written": likely_ai,
        "ai_flag_ratio": 1.0 if likely_ai else 0.0,
        "ai_score": ai_score,
    }