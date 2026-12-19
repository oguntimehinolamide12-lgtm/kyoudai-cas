# Kyoudai CAS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A small content-addressed store. Blobs are named by their SHA-256 hash, written once, and promoted atomically with `os.replace`.

- `put(data) -> hash`: idempotent. Identical content is stored once.
- `get(hash)`: verifies the hash on read. Corrupt blobs raise `ValueError`; missing blobs return `None`.
- `exists(hash)`

It is the storage layer under Kyoudai's self-update snapshots and artifact handling. Python 3.11+, standard library only. Extracted from Kyoudai.

## Quickstart

```python
from cas import Cas

store = Cas("/path/to/cas")
h = store.put(b"hello")
assert store.get(h) == b"hello"
```

## Tests

```sh
python3 -m pytest tests -q
```

## How this was built

I build with AI coding agents. A model drafts code; I review the result, fix what is broken, run the tests, and decide what ships. The public history is squashed because the repo was extracted from Kyoudai after it was working.

## License

MIT. See [LICENSE](LICENSE).
