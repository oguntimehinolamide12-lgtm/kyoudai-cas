# Kyoudai CAS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A tiny content-addressed store: blobs named by SHA-256, write-once, atomic promotion via `os.replace`.

- `put(data) -> hash` — idempotent; identical content deduplicates
- `get(hash)` — **verifies integrity on read**: corrupt/tampered blobs raise `ValueError` instead of silently feeding bad artefacts downstream; missing blobs return `None` (absent is a normal state)
- `exists(hash)`

The storage primitive under Kyoudai's governed self-update (snapshot-before-promote) and artifact handling. Stdlib only, Python ≥3.11.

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

## License

MIT — see [LICENSE](LICENSE).
