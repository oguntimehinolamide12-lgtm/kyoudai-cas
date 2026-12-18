import hashlib

from cas import Cas


def test_roundtrip_and_integrity(tmp_path):
    store = Cas(tmp_path / "cas")
    data = b"hello kyoudai"
    h = store.put(data)
    assert h == hashlib.sha256(data).hexdigest()
    assert store.exists(h)
    assert store.get(h) == data
    # idempotent put + dedup
    assert store.put(data) == h
    # missing blob is a normal None, not an error
    assert store.get("0" * 64) is None
    assert not store.exists("0" * 64)
    # tampered blob is caught on read
    (tmp_path / "cas" / h).write_bytes(b"tampered")
    try:
        store.get(h)
        raise AssertionError("expected ValueError for corrupt blob")
    except ValueError:
        pass
