import hashlib

import pytest

from mlebench.data import cache, get_checksum


@pytest.mark.parametrize(
    "size",
    [
        0,
        4_095,
        4_096,
        4_097,
        1024 * 1024 - 1,
        1024 * 1024,
        1024 * 1024 + 1,
    ],
)
def test_get_checksum_matches_md5_across_block_boundaries(tmp_path, size):
    payload = bytes(range(256)) * (size // 256) + bytes(range(size % 256))
    path = tmp_path / f"fixture-{size}.bin"
    path.write_bytes(payload)

    try:
        assert get_checksum(path) == hashlib.md5(payload).hexdigest()
    finally:
        cache.clear()
