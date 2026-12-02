# RAG Chunking

Compare two chunking strategies on the same text. The winner is the strategy whose chunk shares more words with the question.

People look this up as `rag chunking strategies github` when they want source code they can run, read, and change.

## Features

- Fixed windows cut by size.
- Sentence chunks split on periods.
- The question picks a winner.
- A question with no overlap is a tie at zero.

## Quick start

```bash
python rag_chunking.py
python test_rag_chunking.py
```

## Example

```python
from rag_chunking import compare
print(compare("Refunds take five days. Shipping is free.", "refund days", 12)["winner"])
```

## How it fits together

compare() returns both chunk lists and the winner. Use it when you cannot decide how to split a corpus.

## Limits

The score is word overlap, so the comparison is easy to audit.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
