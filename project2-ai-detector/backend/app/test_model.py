from model import token_logprobs

sample = "The quick brown fox jumps over the lazy dog."
for token, lp in token_logprobs(sample):
    print(f"{token!r}: {lp:.3f}")