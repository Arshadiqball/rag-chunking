"""Compare fixed-size chunks with sentence chunks."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

def compare(text: str, question: str, size: int) -> dict:
    body = text.strip()
    query = words(question)
    if not body or not query or size < 8:
        raise ValueError("text, question, and size required")
    fixed = [body[i:i + size] for i in range(0, len(body), size)]
    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\\s+", body) if part.strip()]
    def best(chunks: list[str]) -> int:
        return max((len(query & words(chunk)) for chunk in chunks), default=0)
    fixed_score, sentence_score = best(fixed), best(sentences)
    if fixed_score == sentence_score:
        winner = "tie"
    elif fixed_score > sentence_score:
        winner = "fixed"
    else:
        winner = "sentence"
    return {"winner": winner, "fixed": fixed_score, "sentence": sentence_score}

def main() -> None:
    print(compare("Refunds take five days. Shipping is free.", "refund days", 12))

if __name__ == "__main__":
    main()
