"""Entrypoint for the news-image-20261203 entry.

Validates the front-page image (entry.png, drawn by render_frontpage.py)
and copies it byte-identically to the output location:

    $MAKEFUN_OUTPUT_DIR/entry.png   (or /output/entry.png by default)

Standard library only. No network, no randomness, no timestamps: the
copy is the exact bytes of the validated source file, so two runs
always write identical output.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def validate_png(data):
    """Check that data is one whole, well-formed PNG image.

    Returns (width, height). Raises ValueError on any problem:
    wrong signature, over the size cap, a truncated or overrunning
    chunk, a bad chunk CRC, a tIME chunk (timestamps break
    determinism), an IHDR that is not first or gives dimensions over
    1024, or anything after the final IEND chunk.
    """
    if len(data) > MAX_BYTES:
        raise ValueError("PNG larger than 1 MiB: %d bytes" % len(data))
    if data[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    offset = 8
    width = height = None
    seen_iend = False
    first = True
    while offset < len(data):
        if offset + 8 > len(data):
            raise ValueError("truncated chunk header at offset %d" % offset)
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        start = offset + 8
        end = start + length
        if end + 4 > len(data):
            raise ValueError("chunk %r overruns the file" % chunk_type)
        body = data[start:end]
        stored_crc = struct.unpack(">I", data[end:end + 4])[0]
        actual_crc = zlib.crc32(chunk_type + body) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError("bad CRC in chunk %r" % chunk_type)
        if chunk_type == b"tIME":
            raise ValueError("tIME chunk present: timestamps break "
                             "determinism")
        if first and chunk_type != b"IHDR":
            raise ValueError("first chunk is not IHDR")
        first = False
        if chunk_type == b"IHDR":
            width, height = struct.unpack(">II", body[:8])
            if width > MAX_DIMENSION or height > MAX_DIMENSION:
                raise ValueError("image too large: %dx%d" % (width, height))
        if chunk_type == b"IEND":
            seen_iend = True
            offset = end + 4
            break
        offset = end + 4
    if not seen_iend:
        raise ValueError("missing IEND chunk")
    if offset != len(data):
        raise ValueError("trailing bytes after IEND chunk")
    if width is None or height is None:
        raise ValueError("missing IHDR chunk")
    return width, height


def main():
    """Validate entry.png and copy it byte-identically to the output."""
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    try:
        data = source.read_bytes()
    except FileNotFoundError:
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    try:
        width, height = validate_png(data)
    except ValueError as exc:
        print("invalid entry.png: %s" % exc, file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)
    written = target.read_bytes()
    if written != data:
        print("output copy differs from entry.png", file=sys.stderr)
        return 1
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), digest))
    print("verified and wrote %s" % target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
