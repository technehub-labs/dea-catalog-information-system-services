#!/usr/bin/env python3
"""Deterministic regenerator for the vendored ISC and IFI target-id snapshots.

Run locally before opening a PR that changes cross-catalogue references.
The snapshot records canonical IDs and repository-relative source paths at
explicit commits. CI reads only this checked-in file; it never fetches live
catalogues at validation time.

Usage:
  python3 scripts/build_target_snapshots.py \
    --isc-path ../dea-catalog-application-components \
    --ifi-path ../dea-catalog-integration-interfaces \
    --isc-pin <ISC_COMMIT_SHA> \
    --ifi-pin <IFI_COMMIT_SHA>

The legacy --pin option remains an alias for --isc-pin.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

import yaml

WORKDIR = Path(__file__).resolve().parent.parent
SNAPSHOT_PATH = WORKDIR / "docs" / "is-semantic-architecture" / "target-id-snapshots.yaml"

DEFAULTS = {
    "isc": [
        WORKDIR.parent / "dea-catalog-application-components",
        Path("/home/hermes/dea-work/dea-catalog-application-components"),
    ],
    "ifi": [
        WORKDIR.parent / "dea-catalog-integration-interfaces",
        Path("/home/hermes/dea-work/dea-catalog-integration-interfaces"),
    ],
}


def locate_repo(explicit: str | None, key: str) -> Path:
    candidates = ([Path(explicit)] if explicit else []) + DEFAULTS[key]
    repo = next((candidate for candidate in candidates if candidate.exists()), None)
    if repo is None:
        raise FileNotFoundError(
            f"no local dea-catalog-{key_name(key)} checkout found; pass --{key}-path"
        )
    return repo


def key_name(key: str) -> str:
    return {
        "isc": "application-components",
        "ifi": "integration-interfaces",
    }[key]


def resolve_pin(explicit: str | None, repo: Path) -> str:
    if explicit:
        return explicit
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=str(repo)
        ).decode().strip()
    except Exception as exc:
        raise RuntimeError(
            f"cannot determine commit pin for {repo}; pass an explicit pin"
        ) from exc


def harvest(repo_path: Path, filename: str, include_name: bool) -> dict:
    snapshot = {}
    for path in sorted((repo_path / "entities").rglob(filename)):
        try:
            record = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(record, dict) or not record.get("id"):
            continue
        entry = {"source_file": str(path.relative_to(repo_path))}
        if include_name and record.get("name"):
            entry["name"] = record["name"]
        snapshot[record["id"]] = entry
    return snapshot


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--isc-path")
    parser.add_argument("--ifi-path")
    parser.add_argument("--isc-pin")
    parser.add_argument("--ifi-pin")
    parser.add_argument("--pin", help="legacy alias for --isc-pin")
    args = parser.parse_args()

    if args.pin and args.isc_pin:
        parser.error("use either --pin or --isc-pin, not both")

    try:
        isc_repo = locate_repo(args.isc_path, "isc")
        ifi_repo = locate_repo(args.ifi_path, "ifi")
        isc_pin = resolve_pin(args.isc_pin or args.pin, isc_repo)
        ifi_pin = resolve_pin(args.ifi_pin, ifi_repo)
        isc_snapshot = harvest(isc_repo, "component.yaml", include_name=True)
        ifi_snapshot = harvest(ifi_repo, "interface.yaml", include_name=False)
        if not isc_snapshot or not ifi_snapshot:
            raise ValueError("both target catalogues must yield at least one canonical ID")

        document = {
            "schema": "dea.iss.target-id-snapshots.v1",
            "generated_for": "CR-IS-CAT-03G cross-catalogue reference resolution",
            "pinned_commits": {
                "dea-catalog-application-components": isc_pin,
                "dea-catalog-integration-interfaces": ifi_pin,
            },
            "counts": {
                "dea-catalog-application-components": len(isc_snapshot),
                "dea-catalog-integration-interfaces": len(ifi_snapshot),
            },
            "snapshots": {
                "dea-catalog-application-components": isc_snapshot,
                "dea-catalog-integration-interfaces": ifi_snapshot,
            },
        }
        SNAPSHOT_PATH.parent.mkdir(parents=True, exist_ok=True)
        SNAPSHOT_PATH.write_text(
            yaml.safe_dump(document, sort_keys=True, allow_unicode=True),
            encoding="utf-8",
        )
    except (FileNotFoundError, RuntimeError, ValueError, yaml.YAMLError) as exc:
        print(f"FAIL: {exc}")
        return 1

    print(
        f"Snapshot written: {len(isc_snapshot)} ISC ids at {isc_pin}; "
        f"{len(ifi_snapshot)} IFI ids at {ifi_pin}"
    )
    print(f"Path: {SNAPSHOT_PATH.relative_to(WORKDIR)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
