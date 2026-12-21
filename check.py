"""Verify the license text and README of one or more projects offline."""
import hashlib
import re
import sys
from pathlib import Path


def fingerprint(text):
    lines = text.splitlines()
    if len(lines) < 3 or not re.fullmatch(r"Copyright \(c\) \d{4} \S.*", lines[2]):
        raise ValueError("expected Copyright (c) YEAR HOLDER on line 3")
    lines[2] = ""
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()


REFERENCES = {
    "691ca44e160ab694ae13e2e7152b3f4b165b5c2260d9b4b5a4313382db51d80c": "LicenseRef-MIT-No-Anthropic",
    "cfb6000207e7f2ec3a258b05e5c242ef921285e395b503951cf8ca17f7ea9d3a": "LicenseRef-Apache-No-Anthropic",
    "c5a577b6206b35fc2ac9ea0371a2d54a3af7ee0cee473ef211e995f360c4c33b": "LicenseRef-BSD-No-Anthropic",
    "8adc4a783fe9706884a3ff8e6783da6f267e0e4188ebdd6e31d5212c3b047ba7": "LicenseRef-MPL-No-Anthropic",
    "a9d4cab040e764512cd52f13419dd7c3d456fee07d81aa1b9f81f89b32471d4f": "LicenseRef-GPL-No-Anthropic",
    "71bc1f057dde6321b07a653633645190fe28fb955a7bc630b868c309eabcc96f": "LicenseRef-LGPL-No-Anthropic",
    "66578051d790c92e8d186bd75d81ae02bcb2e211146edd039d1b6452b6194292": "LicenseRef-AI-Model-No-Anthropic",
    "797e6a5d18c1e14d60d326831308bb246e0769b11092983d25eb7f38ef33a0ee": "LicenseRef-Dataset-No-Anthropic",
    "749c7913cec860ac98e2ea3d90af8d234603415b3b3f2df76b9f6044c118d0a1": "LicenseRef-No-Anthropic-Crawler",
    "e19a76475aaefc7e77bcd8b61667ca6890d26a9aaf41dc2cd328bc41fe694a55": "LicenseRef-No-Anthropic-License-Checker",
    "2276182b71293d43bd73d28cbd1ec0f451453b3e7e754e93614a66070f2a868e": "LicenseRef-Anti-Anthropic-Licenses"
}


def check(root):
    digest = fingerprint((root / "LICENSE").read_text(encoding="utf-8"))
    if digest not in REFERENCES:
        raise ValueError("unknown or changed license terms")
    ref = REFERENCES[digest]
    readme = (root / "README.md").read_text(encoding="utf-8")
    if not re.search(r"\[[^\]]+\]\((?:\./)?LICENSE\)", readme):
        raise ValueError("missing README link to LICENSE")
    if set(re.findall(r"LicenseRef-[A-Za-z0-9.-]+", readme)) != {ref}:
        raise ValueError(f"expected README reference {ref}")
    return ref


if __name__ == "__main__":
    status = 0
    for directory in sys.argv[1:] or ["."]:
        try:
            print("PASS", directory, check(Path(directory)))
        except (OSError, ValueError) as error:
            print("FAIL", directory, error, file=sys.stderr)
            status = 1
    sys.exit(status)
