import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

_tokenizer = GPT2TokenizerFast.from_pretrained("gpt2")
_model = GPT2LMHeadModel.from_pretrained("gpt2")
_model.eval()

def token_logprobs(text: str):
    input_ids = _tokenizer.encode(text, return_tensors="pt")
    if input_ids.shape[1] < 2:
        return []
    with torch.no_grad():
        outputs = _model(input_ids, labels=input_ids)
        logits = outputs.logits
    log_probs = torch.log_softmax(logits, dim=-1)
    token_ids = input_ids[0]
    results = []
    for i in range(1, len(token_ids)):
        actual_token_id = token_ids[i]
        lp = log_probs[0, i - 1, actual_token_id].item()
        token_str = _tokenizer.decode([actual_token_id])
        results.append((token_str, lp))
    return results

def sentence_perplexities(sentences: list[str]):
    """Average log-prob per sentence (higher/closer-to-0 = more predictable)."""
    results = []
    for sent in sentences:
        lps = token_logprobs(sent)
        if not lps:
            results.append(0.0)
            continue
        avg_lp = sum(lp for _, lp in lps) / len(lps)
        results.append(avg_lp)
    return results