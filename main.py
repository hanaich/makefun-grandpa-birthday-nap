#!/usr/bin/env python3
"""Copy entry.png to /output/entry.png (fallback: local output/)."""
import hashlib
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def png_dims(data: bytes) -> tuple[int, int]:
    assert len(data) > 33, "file too short to be a PNG"
    assert data[:8] == PNG_SIG, "not a PNG"
    assert data[12:16] == b"IHDR", "missing IHDR"
    # Gate requires a *whole* PNG: the IEND chunk must end the file.
    assert data[-8:-4] == b"IEND", "truncated PNG (no IEND trailer)"
    w, h = struct.unpack(">II", data[16:24])
    assert w > 0 and h > 0, f"invalid dims: {w}x{h}"
    return w, h


def main() -> None:
    data = SRC.read_bytes()
    assert len(data) <= MAX_BYTES, f"entry.png too large: {len(data)}"
    w, h = png_dims(data)
    assert w <= MAX_DIM and h <= MAX_DIM, f"dims too large: {w}x{h}"
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        probe = out_dir / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
    except OSError:
        out_dir = HERE / "output"
        out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    tmp = out_dir / "entry.png.tmp"
    shutil.copyfile(SRC, tmp)
    tmp.replace(dest)  # atomic: judge never sees a partial file
    assert dest.read_bytes() == data, "copy not byte-identical"
    print(f"entry.png {w}x{h} {len(data)} bytes sha256={hashlib.sha256(data).hexdigest()} -> {dest}")


if __name__ == "__main__":
    main()
