#!/usr/bin/env python3

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path("altsource.json"))
    parser.add_argument("--ipa", type=Path, required=True)
    parser.add_argument("--upstream-version", required=True)
    parser.add_argument("--build-id", required=True)
    parser.add_argument("--download-url", required=True)
    args = parser.parse_args()

    if not args.ipa.is_file():
        parser.error(f"IPA not found: {args.ipa}")

    source = json.loads(args.source.read_text())
    version = {
        "version": f"{args.upstream_version}-test.{args.build_id}",
        "date": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "downloadURL": args.download_url,
        "size": args.ipa.stat().st_size,
        "minOSVersion": "14.0",
        "localizedDescription": (
            f"Test build from upstream main ({args.build_id}). "
            "The launcher's internal GD launch-verification prompt is skipped; "
            "iOS signing and trust checks are unchanged."
        ),
    }

    app = source["apps"][0]
    app["versions"] = [version] + [
        old for old in app["versions"] if old["version"] != version["version"]
    ]
    app["versions"] = app["versions"][:10]
    args.source.write_text(json.dumps(source, indent=2) + "\n")


if __name__ == "__main__":
    main()
