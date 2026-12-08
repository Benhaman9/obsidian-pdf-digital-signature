#!/usr/bin/env python3
"""Independent cryptographic check for the two pinned public signing-demo PDFs."""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from pypdf import PdfReader
from pypdf.generic import ArrayObject, NumberObject

EXPECTED = {
    "expedition.pdf": "77b027a734c57bebf18aee0175556bd86aa4eb2528698dad133f7ea69bbc39b2",
    "expedition.signed.pdf": "507364baf975ba23cbde2239096f477944d3878b50bd71bfbc72b5c30e853101",
}


def require(check, explanation):
    if not check:
        raise ValueError(explanation)


def fixture(directory, filename):
    path = directory / filename
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == EXPECTED[filename], f"{filename}: not the pinned public demo")
    return path, data


def detached_cms(field, data):
    require(str(field["/SubFilter"]) == "/adbe.pkcs7.detached", "unexpected signature format")
    bounds = field["/ByteRange"]
    require(isinstance(bounds, ArrayObject) and len(bounds) == 4 and all(isinstance(x, NumberObject) for x in bounds), "invalid ByteRange")
    origin, gap_begin, gap_end, tail = map(int, bounds)
    require(origin == 0 and 0 < gap_begin < gap_end < len(data) and gap_end + tail == len(data), "not a whole-file signature")
    raw_gap = data[gap_begin:gap_end]
    require(re.fullmatch(rb"<[0-9A-Fa-f]+>", raw_gap) is not None, "unexpected signature gap")
    gap_value = bytes.fromhex(raw_gap[1:-1].decode("ascii"))
    require(gap_value == field["/Contents"].original_bytes, "gap does not match the signature contents")
    # This demo stores DER ContentInfo followed by zero padding.
    require(len(gap_value) >= 2 and gap_value[0] == 0x30, "not a DER ContentInfo sequence")
    n = gap_value[1]
    if n < 128:
        end = 2 + n
    else:
        count = n & 0x7f
        require(0 < count <= 4 and len(gap_value) >= 2 + count, "unexpected DER length")
        end = 2 + count + int.from_bytes(gap_value[2:2 + count], "big")
    require(2 < end <= len(gap_value) and not any(gap_value[end:]), "malformed or unexpectedly padded CMS")
    return gap_value[:end], data[:gap_begin] + data[gap_end:], (gap_begin, gap_end)


def main():
    if len(sys.argv) > 2:
        raise ValueError("Usage: python verify-demo.py [directory with both public PDFs]")
    directory = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parent / "fixtures"
    original, _ = fixture(directory, "expedition.pdf")
    signed, data = fixture(directory, "expedition.signed.pdf")
    original_fields = PdfReader(original, strict=True).get_fields() or {}
    require(not any(f.get("/FT") == "/Sig" and f.get("/V") for f in original_fields.values()), "original unexpectedly signed")
    signed_fields = PdfReader(signed, strict=True).get_fields() or {}
    signatures = [f["/V"].get_object() for f in signed_fields.values() if f.get("/FT") == "/Sig" and f.get("/V")]
    require(len(signatures) == 1, "expected one signature")
    cms, content, (start, end) = detached_cms(signatures[0], data)

    with tempfile.TemporaryDirectory(prefix="obsidian-pdf-demo-") as work:
        d = Path(work)
        (d / "cms.der").write_bytes(cms)
        (d / "covered.bin").write_bytes(content)
        base = ["openssl", "cms", "-verify", "-binary", "-inform", "DER", "-in", str(d / "cms.der"),
                "-content", str(d / "covered.bin"), "-out", str(d / "verified.bin")]

        # Do not skip the content/signature checks. Only skip certificate chain validation.
        integrity = subprocess.run(base + ["-noverify"], capture_output=True, text=True)
        require(integrity.returncode == 0, "independent CMS verification failed: " + integrity.stderr.strip())
        require((d / "verified.bin").read_bytes() == content, "OpenSSL returned unexpected covered bytes")
        # No certificate is imported or trusted. OpenSSL 3.x provides a way to model an empty trust store.
        trust = subprocess.run(base + ["-no-CAfile", "-no-CApath", "-no-CAstore"], capture_output=True, text=True)
        require(trust.returncode != 0 and "self-signed certificate" in trust.stderr.lower(),
                "the empty-trust-store check did not produce the expected self-signed certificate result: " + trust.stderr.strip())

    print("Original: no populated signature field.")
    print(f"Signed copy: detached CMS verification passed; ranges [0, {start}) and [{end}, {len(data)}).")
    print("Certificate trust: rejected by an explicitly empty trust store (self-signed).")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from exc
