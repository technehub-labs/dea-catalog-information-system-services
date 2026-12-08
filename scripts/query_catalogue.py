#!/usr/bin/env python3
"""Query governed ISS records and relationship assertions without changing source data.

The service records, relationship registry and pinned target snapshots remain
authoritative. This utility is an offline, read-only projection over those files.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

RECORD_GLOB = "entities/v1-alpha/services/**/service.yaml"
REGISTRY_PATH = Path("relationships/v1-alpha/relationships.yaml")
SNAPSHOT_PATH = Path("docs/is-semantic-architecture/target-id-snapshots.yaml")
CSV_FIELDS = [
    "id", "name", "record_path", "system_class", "service_kind",
    "consumer_class", "interaction_pattern", "contract_status",
    "lifecycle_status", "approval_status", "provided_by", "exposed_via",
    "relationship_ids",
]


def load_mapping(path: Path) -> dict[str, Any]:
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return value


def tag_value(record: dict[str, Any], prefix: str) -> str:
    values = [tag[len(prefix):] for tag in record.get("tags", [])
              if isinstance(tag, str) and tag.startswith(prefix)]
    return values[0] if len(values) == 1 else ""


def list_values(value: Any) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ValueError("expected a list-valued record field")
    return sorted(str(item) for item in value)


def load_catalogue(root: Path) -> tuple[list[tuple[Path, dict]], list[dict], dict]:
    records = [(path, load_mapping(path)) for path in sorted(root.glob(RECORD_GLOB))]
    registry = load_mapping(root / REGISTRY_PATH)
    snapshot = load_mapping(root / SNAPSHOT_PATH)
    relationships = registry.get("relationships") or []
    if not isinstance(relationships, list):
        raise ValueError(f"{REGISTRY_PATH}: relationships must be a list")
    return records, relationships, snapshot


def query(root: Path, args: argparse.Namespace) -> tuple[dict, list[dict]]:
    records, relationships, snapshot = load_catalogue(root)
    edges_by_service: dict[str, list[dict]] = defaultdict(list)
    for edge in relationships:
        source = str(edge.get("source_id", ""))
        target = str(edge.get("target_id", ""))
        rel_type = str(edge.get("relationship_type", ""))
        if rel_type == "dea:provides":
            service_id = target
        elif rel_type == "dea:exposes":
            service_id = source
        else:
            continue
        edges_by_service[service_id].append(edge)

    matches: list[dict] = []
    for path, record in records:
        rid = str(record.get("id", ""))
        provider_ids = list_values(record.get("provided_by"))
        interface_ids = list_values(record.get("exposed_via"))
        contract_status = str((record.get("service_contract") or {}).get("contract_status", ""))
        approval_status = str((record.get("governance") or {}).get("approval_status", ""))
        system_class = tag_value(record, "system-class:")
        edges = sorted(edges_by_service.get(rid, []), key=lambda e: str(e.get("id", "")))
        consumers = list_values((record.get("service_contract") or {}).get("consumers"))
        haystack = " ".join([
            rid, str(record.get("name", "")), str(record.get("description", "")),
            str((record.get("service_contract") or {}).get("offering", "")),
            *consumers,
        ]).casefold()

        checks = [
            (args.id is None or rid == args.id),
            (args.text is None or args.text.casefold() in haystack),
            (args.consumer is None or any(args.consumer.casefold() in value.casefold() for value in consumers)),
            (args.system_class is None or system_class == args.system_class),
            (args.service_kind is None or record.get("service_kind") == args.service_kind),
            (args.consumer_class is None or record.get("consumer_class") == args.consumer_class),
            (args.interaction_pattern is None or record.get("interaction_pattern") == args.interaction_pattern),
            (args.contract_status is None or contract_status == args.contract_status),
            (args.lifecycle_status is None or record.get("lifecycle_status") == args.lifecycle_status),
            (args.approval_status is None or approval_status == args.approval_status),
            (args.provider_id is None or args.provider_id in provider_ids),
            (args.interface_id is None or args.interface_id in interface_ids),
            (args.relationship_type is None or any(e.get("relationship_type") == args.relationship_type for e in edges)),
            (args.relationship_validity is None or any(e.get("validity_status") == args.relationship_validity for e in edges)),
            (args.related_to is None or any(
                args.related_to in (str(e.get("source_id", "")), str(e.get("target_id", "")))
                for e in edges
            )),
        ]
        if not all(checks):
            continue

        matches.append({
            "id": rid,
            "name": str(record.get("name", "")),
            "record_path": path.relative_to(root).as_posix(),
            "classification": {
                "system_class": system_class,
                "service_kind": str(record.get("service_kind", "")),
                "consumer_class": str(record.get("consumer_class", "")),
                "interaction_pattern": str(record.get("interaction_pattern", "")),
            },
            "service_contract": {
                "offering": str((record.get("service_contract") or {}).get("offering", "")),
                "consumers": consumers,
                "contract_status": contract_status,
            },
            "lifecycle_status": str(record.get("lifecycle_status", "")),
            "approval_status": approval_status,
            "provided_by": provider_ids,
            "exposed_via": interface_ids,
            "relationships": edges,
            "record": record,
        })

    matches.sort(key=lambda item: item["id"])
    total = len(matches)
    if args.limit is not None:
        matches = matches[:args.limit]

    pins = snapshot.get("pinned_commits") or {}
    result = {
        "schema": "dea.iss.query-result.v1",
        "authority": {
            "records": RECORD_GLOB,
            "relationships": REGISTRY_PATH.as_posix(),
            "target_snapshots": SNAPSHOT_PATH.as_posix(),
            "status": "read_only_query_over_governed_sources",
            "iss_source_pin": pins.get("dea-catalog-information-system-services", ""),
            "isc_source_pin": pins.get("dea-catalog-application-components", ""),
            "ifi_source_pin": pins.get("dea-catalog-integration-interfaces", ""),
        },
        "query": {
            "id": args.id, "text": args.text, "consumer": args.consumer, "system_class": args.system_class,
            "service_kind": args.service_kind, "consumer_class": args.consumer_class,
            "interaction_pattern": args.interaction_pattern,
            "contract_status": args.contract_status, "lifecycle_status": args.lifecycle_status,
            "approval_status": args.approval_status, "provider_id": args.provider_id,
            "interface_id": args.interface_id, "relationship_type": args.relationship_type,
            "relationship_validity": args.relationship_validity, "related_to": args.related_to,
            "limit": args.limit,
        },
        "result_count": total,
        "returned_count": len(matches),
        "results": matches,
    }
    return result, matches


def csv_rows(matches: list[dict]) -> list[dict[str, str]]:
    rows = []
    for item in matches:
        classification = item["classification"]
        contract = item["service_contract"]
        rows.append({
            "id": item["id"], "name": item["name"], "record_path": item["record_path"],
            "system_class": classification["system_class"],
            "service_kind": classification["service_kind"],
            "consumer_class": classification["consumer_class"],
            "interaction_pattern": classification["interaction_pattern"],
            "contract_status": contract["contract_status"],
            "lifecycle_status": item["lifecycle_status"],
            "approval_status": item["approval_status"],
            "provided_by": ";".join(item["provided_by"]),
            "exposed_via": ";".join(item["exposed_via"]),
            "relationship_ids": ";".join(e.get("id", "") for e in item["relationships"]),
        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--id", help="exact canonical ISS identifier")
    parser.add_argument("--text", help="case-insensitive substring in ID, name, description, offering or consumers")
    parser.add_argument("--consumer", help="case-insensitive substring in service_contract.consumers")
    parser.add_argument("--system-class", help="exact system-class tag value")
    parser.add_argument("--service-kind", help="exact service_kind value")
    parser.add_argument("--consumer-class", help="exact consumer_class value")
    parser.add_argument("--interaction-pattern", help="exact interaction_pattern value")
    parser.add_argument("--contract-status", help="exact service_contract.contract_status value")
    parser.add_argument("--lifecycle-status", help="exact lifecycle_status value")
    parser.add_argument("--approval-status", help="exact governance.approval_status value")
    parser.add_argument("--provider-id", help="exact component ID in provided_by")
    parser.add_argument("--interface-id", help="exact IFI ID in exposed_via")
    parser.add_argument("--relationship-type", help="exact relationship type asserted for the service")
    parser.add_argument("--relationship-validity", help="exact relationship validity_status")
    parser.add_argument("--related-to", help="return services connected by an ISS registry edge to this ID")
    parser.add_argument("--limit", type=int, help="maximum number of returned services")
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--output", type=Path, help="write output to this path instead of standard output")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be a positive integer")
    try:
        result, matches = query(args.root.resolve(), args)
        if args.format == "json":
            payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
        else:
            import io
            buffer = io.StringIO(newline="")
            writer = csv.DictWriter(buffer, fieldnames=CSV_FIELDS, lineterminator="\n")
            writer.writeheader()
            writer.writerows(csv_rows(matches))
            payload = buffer.getvalue()
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(payload, encoding="utf-8", newline="")
        else:
            sys.stdout.write(payload)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
