"""Metadata CLI for OSS Study Kit: W1nst0n / universal-android-debloater."""

from __future__ import annotations

import argparse
import json


METADATA = {
    "project": "oss-study-gitlab-w1nst0n-universal-android-debloater",
    "maintainer": "ljb90071-ship-it",
    "source_platform": "gitlab",
    "source_reference": "W1nst0n/universal-android-debloater",
    "source_url": "https://gitlab.com/W1nst0n/universal-android-debloater",
    "relationship": "independent study; no affiliation or endorsement",
    "version": "0.1.0",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Print attribution-safe study metadata.")
    parser.add_argument("--hello", action="store_true", help="Print a concise project identity")
    parser.add_argument("--json", action="store_true", help="Print machine-readable metadata")
    parser.add_argument("--version", action="store_true", help="Print the local version")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.version:
        print(METADATA["version"])
    elif args.json:
        print(json.dumps(METADATA, ensure_ascii=False, sort_keys=True))
    elif args.hello:
        print(f"{METADATA['project']}: {METADATA['relationship']}")
    else:
        build_parser().print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
