#!/usr/bin/env python3
"""NEWS-26 b55 entrypoint (layout V53): copy the pre-rendered entry.png into MAKEFUN_OUTPUT_DIR.

The image itself is rendered at build time by gen.py (Pillow) and committed as entry.png next to this
file; this program is deliberately stdlib-only (os, shutil, hashlib, sys) because the grader runs with
the standard library only and any third-party import (Pillow, numpy) fails the run. It copies the file
byte for byte, verifies the copy with a SHA-256 digest, and exits non-zero on any mismatch so a bad
copy can never pass silently. Destination is os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'),
'entry.png') exactly as the competition requires; the output directory is created when missing.
"""
import hashlib
import os
import shutil
import sys

ENTRY_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "out"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"


def source_path():
    """Absolute path of the entry image shipped beside this program in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ENTRY_NAME)


def destination_path():
    """Absolute destination path inside the grader-provided output directory."""
    out_dir = os.environ.get(OUTPUT_ENV_VAR, FALLBACK_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_NAME)


def sha256_of(path):
    """SHA-256 hex digest of a file, streamed in 64 KiB blocks to stay small in memory."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def check_png_magic(path):
    """Confirm the shipped file really is a PNG (first 8 magic bytes) before trusting the copy."""
    with open(path, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry image is not a PNG file: %s" % path)
    return True


def copy_entry(src, dst):
    """Copy src to dst (creating the output directory first) and verify byte identity."""
    if not os.path.isfile(src):
        raise FileNotFoundError("entry image missing from repo: %s" % src)
    check_png_magic(src)
    out_dir = os.path.dirname(dst)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    src_hash = sha256_of(src)
    dst_hash = sha256_of(dst)
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_hash != dst_hash or src_size != dst_size:
        raise ValueError("copy verification failed: %s (%d bytes) != %s (%d bytes)" % (src, src_size, dst, dst_size))
    if src_size == 0 or src_size > 1048576:
        raise ValueError("entry image has an unexpected size: %d bytes" % src_size)
    return src_hash, src_size


def run():
    """Copy the entry image and report its digest; return a process exit code (0 on success)."""
    src = source_path()
    dst = destination_path()
    try:
        digest, size = copy_entry(src, dst)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print("copied %s -> %s (%d bytes, sha256 %s)" % (src, dst, size, digest))
    return 0


if __name__ == "__main__":
    sys.exit(run())
