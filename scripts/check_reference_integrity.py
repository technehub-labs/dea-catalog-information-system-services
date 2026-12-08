#!/usr/bin/env python3
"""Gate 8 (CR-IS-CAT-03E/03G): cross-catalogue reference integrity.

All resolved references use vendored target-ID snapshots pinned to commits.
A target absent from its snapshot is permitted only when the target catalogue
and owning change request are both recorded in the historical forward-
declarations register. A declaration whose target now exists is resolved,
not an active forward reference.

The gate also checks that each ISS record's exposed_via pointers agree with
the ISS-owned dea:exposes assertions in the relationship registry. The IFI
catalogue owns its own records and exposure registry, including legacy anchors
that need not be duplicated into an ISS record's exposed_via list.
"""
from __future__ import annotations

import glob
import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
RECORD_GLOB = "entities/v1-alpha/**/service.yaml"
SNAPSHOT_PATH = REPO / "docs" / "is-semantic-architecture" / "target-id-snapshots.yaml"
FORWARD_PATH = REPO / "docs" / "is-semantic-architecture" / "forward-declarations.yaml"
REGISTRY_PATH = REPO / "relationships" / "v1-alpha" / "relationships.yaml"

REQUIRED_ANCHORS = (
    "dea:information-system-service-identity-service",
    "dea:information-system-service-api-gateway-service",
)
ISC_KEY = "dea-catalog-application-components"
IFI_KEY = "dea-catalog-integration-interfaces"


def load_yaml(path: Path) -> dict:
    value = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(value, dict):
        raise ValueError(f"{path.relative_to(REPO)}: expected a YAML mapping")
    return value


def valid_pin(value: str | None) -> bool:
    return bool(value and re.fullmatch(r"[0-9a-f]{40}", str(value)))


def main() -> int:
    records = sorted(glob.glob(str(REPO / RECORD_GLOB), recursive=True))
    print(f"Record count: {len(records)}")

    for path in (SNAPSHOT_PATH, FORWARD_PATH, REGISTRY_PATH):
        if not path.exists():
            print(f"  - FAIL: {path.relative_to(REPO)} is missing")
            print("Findings: 1")
            return 1

    snap_doc = load_yaml(SNAPSHOT_PATH)
    snapshots = snap_doc.get("snapshots") or {}
    pinned = snap_doc.get("pinned_commits") or {}
    isc_ids = set((snapshots.get(ISC_KEY) or {}).keys())
    ifi_ids = set((snapshots.get(IFI_KEY) or {}).keys())
    isc_pin = pinned.get(ISC_KEY)
    ifi_pin = pinned.get(IFI_KEY)

    findings: list[str] = []
    if not valid_pin(isc_pin):
        findings.append(f"{ISC_KEY} snapshot has no valid 40-character commit pin")
    if not valid_pin(ifi_pin):
        findings.append(f"{IFI_KEY} snapshot has no valid 40-character commit pin")
    if not isc_ids:
        findings.append(f"{ISC_KEY} target-ID snapshot is empty")
    if not ifi_ids:
        findings.append(f"{IFI_KEY} target-ID snapshot is empty")
    print(f"ISC snapshot ids: {len(isc_ids)}; pinned: {isc_pin}")
    print(f"IFI snapshot ids: {len(ifi_ids)}; pinned: {ifi_pin}")

    counts = snap_doc.get("counts") or {}
    if counts.get(ISC_KEY) is not None and counts[ISC_KEY] != len(isc_ids):
        findings.append("ISC snapshot count does not match its ID map")
    if counts.get(IFI_KEY) is not None and counts[IFI_KEY] != len(ifi_ids):
        findings.append("IFI snapshot count does not match its ID map")

    forward_doc = load_yaml(FORWARD_PATH)
    declared = {}
    for entry in forward_doc.get("forward_declarations") or []:
        if isinstance(entry, dict) and entry.get("id"):
            declared[entry["id"]] = (entry.get("target_repo"), entry.get("owning_cr"))

    registry_doc = load_yaml(REGISTRY_PATH)
    registry_pairs = set()
    for edge in registry_doc.get("relationships") or []:
        if not isinstance(edge, dict) or edge.get("relationship_type") != "dea:exposes":
            continue
        source = edge.get("source_id") or ""
        target = edge.get("target_id") or ""
        if source.startswith("dea:information-system-service-"):
            registry_pairs.add((source, target))

    findings_count = {"isc_resolved": 0, "ifi_resolved": 0, "forward": 0}
    present_ids = set()
    record_pairs = set()

    for filename in records:
        path = Path(filename)
        relative = path.relative_to(REPO)
        record = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        record_id = record.get("id") or ""
        present_ids.add(record_id)

        for target in record.get("provided_by") or []:
            if target in isc_ids:
                findings_count["isc_resolved"] += 1
            else:
                findings.append(
                    f"{relative}: provided_by target {target} does not resolve "
                    f"against the pinned {ISC_KEY} snapshot"
                )

        for target in record.get("exposed_via") or []:
            pair = (record_id, target)
            record_pairs.add(pair)
            if target in ifi_ids:
                findings_count["ifi_resolved"] += 1
            elif target in declared:
                target_repo, owning_cr = declared[target]
                if target_repo != IFI_KEY:
                    findings.append(
                        f"{relative}: exposed_via target {target} is declared to "
                        f"{target_repo}; expected {IFI_KEY}"
                    )
                elif not owning_cr:
                    findings.append(
                        f"{relative}: forward declaration {target} has no owning CR"
                    )
                else:
                    findings_count["forward"] += 1
            else:
                findings.append(
                    f"{relative}: exposed_via target {target} is neither present "
                    "in the pinned IFI snapshot nor declared"
                )
            if pair not in registry_pairs:
                findings.append(
                    f"{relative}: exposed_via target {target} has no matching "
                    f"ISS-owned dea:exposes assertion in {REGISTRY_PATH.relative_to(REPO)}"
                )

    for pair in sorted(registry_pairs - record_pairs):
        findings.append(
            f"ISS registry dea:exposes edge {pair[0]} -> {pair[1]} has no matching "
            "record exposed_via pointer"
        )
    for source, target in sorted(registry_pairs):
        if source not in present_ids:
            findings.append(
                f"ISS registry dea:exposes source {source} is not an admitted ISS record"
            )
        if target not in ifi_ids and target not in declared:
            findings.append(
                f"ISS registry dea:exposes target {target} is neither in the IFI snapshot "
                "nor declared"
            )

    for anchor in REQUIRED_ANCHORS:
        if anchor not in present_ids:
            findings.append(
                f"anchor record {anchor} is absent; a sibling catalogue registry depends on it"
            )

    print(
        f"References: {findings_count['isc_resolved']} ISC resolved; "
        f"{findings_count['ifi_resolved']} IFI resolved; "
        f"{findings_count['forward']} active forward-declared; "
        f"{len(findings)} findings"
    )
    print(
        f"ISS exposure registry: {len(registry_pairs)} service-originating "
        "dea:exposes assertions; record-pointer pairs: "
        f"{len(record_pairs)}"
    )
    if findings:
        for item in findings[:80]:
            print(f"  - FAIL: {item}")
        if len(findings) > 80:
            print(f"  ... and {len(findings) - 80} more")
    print(f"Findings: {len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
