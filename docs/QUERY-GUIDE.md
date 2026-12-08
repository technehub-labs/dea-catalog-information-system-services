# ISS Query Guide

The repository includes `scripts/query_catalogue.py`, an offline, read-only command-line query over the admitted Information System Service records and the ISS-owned relationship registry.

The tool does not mutate records, infer new relationships, or fetch live data. The records, registry and pinned target snapshots remain authoritative. Query output is a derived view and includes the source commit pins recorded in the snapshot.

## Requirements

- Python 3
- PyYAML (`python3 -m pip install pyyaml`)

Run commands from the repository root. Use `--root` to query another local checkout.

## Common queries

```bash
# List a small sample as JSON
python3 scripts/query_catalogue.py --limit 10

# Find services in a generic system class
python3 scripts/query_catalogue.py --system-class card-payment-network

# Filter by the four classification dimensions
python3 scripts/query_catalogue.py \
  --service-kind transaction \
  --consumer-class mixed \
  --interaction-pattern request-response \
  --contract-status published

# Separate semantic lifecycle and governance posture
python3 scripts/query_catalogue.py \
  --lifecycle-status active \
  --approval-status proposed

# Find services for a consumer description\npython3 scripts/query_catalogue.py --consumer "internal application"\n\n# Find services provided by a specific component
python3 scripts/query_catalogue.py \
  --provider-id dea:information-system-component-api-gateway

# Find services exposed through an IFI boundary
python3 scripts/query_catalogue.py \
  --interface-id dea:integration-interface-api-gateway-public

# Search service names, descriptions, offerings and consumer descriptions
python3 scripts/query_catalogue.py --text settlement

# Traverse ISS-owned registry edges adjacent to a known component, service or interface
python3 scripts/query_catalogue.py \
  --related-to dea:information-system-component-api-gateway

# Export a stable CSV projection
python3 scripts/query_catalogue.py --format csv --output build/iss-services.csv
```

## Filters

| Option | Matching rule |
|---|---|
| `--id` | Exact canonical ISS identifier |
| `--text` | Case-insensitive substring across ID, name, description, offering and consumers |\n| `--consumer` | Case-insensitive substring within `service_contract.consumers` only |
| `--system-class` | Exact `system-class:` tag value |
| `--service-kind` | Exact `service_kind` value |
| `--consumer-class` | Exact `consumer_class` value |
| `--interaction-pattern` | Exact `interaction_pattern` value |
| `--contract-status` | Exact `service_contract.contract_status` value |
| `--lifecycle-status` | Exact `lifecycle_status` value |
| `--approval-status` | Exact `governance.approval_status` value |
| `--provider-id` | Exact member of `provided_by` |
| `--interface-id` | Exact member of `exposed_via` |
| `--relationship-type` | Service has an ISS registry assertion of this type |
| `--relationship-validity` | Service has an ISS registry assertion with this validity |
| `--related-to` | Service has an ISS registry edge whose source or target is this ID |
| `--limit` | Positive maximum number of returned services, applied after deterministic sorting |
| `--format` | `json` (default) or `csv` |
| `--output` | Write output to a file rather than standard output |

All supplied filters are combined with logical AND. Vocabulary values are exact and case-sensitive; `--text` is case-insensitive. Results are sorted by canonical service ID before a limit is applied.

## Output and authority

JSON output uses schema identifier `dea.iss.query-result.v1`. It includes:

- the query criteria and result counts;
- record paths and complete source record content;
- the four classification values;
- service contract offering, consumers and contract status;
- provider and interface pointers;
- ISS-owned relationship assertions for each returned service;
- ISS, ISC and IFI source pins from `target-id-snapshots.yaml`.

CSV is a flat service-level projection intended for spreadsheet and downstream analysis. Multiple provider or interface pointers are joined with semicolons. The JSON output should be used when full record structure or relationship detail is required.

The query utility does not resolve arbitrary external entities, query sibling catalogues live, or treat a record pointer as a substitute for a relationship assertion. Cross-catalogue target membership is governed by the pinned snapshots and Gate 8. The utility is not an admission, validation or analytical quality gate.

## Interpretation cautions

- `lifecycle_status`, `service_contract.contract_status` and `governance.approval_status` are independent dimensions.
- A classification filter narrows the catalogue; it does not establish service equivalence or duplication.
- `--related-to` traverses only ISS-owned `dea:provides` and `dea:exposes` assertions. It does not traverse ISF, IFI or API registries.
- Query results are non-authoritative projections. Cite the canonical record and relationship files when making governance or architecture decisions.
