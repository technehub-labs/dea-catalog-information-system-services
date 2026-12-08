# CR-IS-CAT-03H: Read-only ISS discovery and query interface

| Field | Value |
|---|---|
| **CR id** | CR-IS-CAT-03H |
| **Title** | Deterministic read-only service discovery and relationship query |
| **Status** | Proposed |
| **Date** | 2026-12-08 |
| **Repository** | `technehub-labs/dea-catalog-information-system-services` |
| **Owner** | ISS catalogue |
| **Related** | CR-IS-CAT-03B, CR-IS-CAT-03E, CR-IS-CAT-03G |

## 1. Objective

Provide business, architecture, engineering, governance and machine consumers with a repeatable way to discover and filter the admitted ISS population without manually parsing hundreds of YAML records.

The query interface is a read-only local utility. It must preserve the authority of the canonical service records, the ISS relationship registry and the pinned ISC/IFI target snapshots.

## 2. Scope

1. Add `scripts/query_catalogue.py` with deterministic JSON and CSV output.
2. Support exact filters for system class, the four taxonomy axes, lifecycle and governance status, provider and interface pointers, and relationship attributes, plus text matching against consumer descriptions.
3. Support case-insensitive text search over service identity and contract-facing text, plus a dedicated consumer-description filter.
4. Support one-hop traversal of ISS-owned `dea:provides` and `dea:exposes` assertions from a known related identifier.
5. Include source record paths, full record content in JSON, matching ISS relationships and source pins in the result envelope.
6. Document command usage, filter semantics, output fields and interpretation limits.
7. Add CI syntax and smoke checks without live network access.

## 3. Authority and semantic constraints

- The service record remains authoritative for service attributes and pointer fields.
- The ISS relationship registry remains authoritative for ISS-owned typed relationship assertions.
- ISC and IFI target snapshots remain the pinned membership evidence for cross-catalogue identifiers.
- The query tool does not modify source records, infer missing relationships, reconcile sibling registries or perform live lookups.
- `lifecycle_status`, `service_contract.contract_status` and `governance.approval_status` remain separate dimensions.
- `--related-to` traverses only ISS-owned registry edges. Multi-catalogue traversal and API contract joins are not part of this CR.
- Query output is a non-authoritative projection, not an admission or quality gate.

## 4. Acceptance criteria

1. Queries run offline from a local repository checkout.
2. Results are sorted by canonical ISS ID and JSON keys are serialized deterministically.
3. Multiple filters combine with logical AND; vocabulary filters use exact matching.
4. JSON output includes query criteria, counts, source pins, full service records and matching ISS relationship assertions.
5. CSV output has a stable, documented column order and represents multi-valued pointers deterministically.
6. A limit is validated as positive and applied after deterministic sorting.
7. Invalid/missing inputs produce a non-zero exit and a concise error on standard error.
8. CI compiles the utility and executes JSON and CSV smoke queries.
9. Existing eight validation gates remain unchanged in purpose and pass.

## 5. Implementation

The query CLI is implemented in `scripts/query_catalogue.py`. Usage and filter semantics are documented in [Query Guide](../docs/QUERY-GUIDE.md).

## 6. Out of scope

- Catalogue analytics, distribution profiles, anomaly detection or duplicate adjudication.
- Changes to admitted ISS records or relationship assertions.
- Live queries to ISC, IFI, ISF or API repositories.
- Cross-registry graph traversal or API contract joins.
- A web interface or persistent search index.

## 7. Follow-on

Tranche 4 may establish a reproducible analytical profile over the same authoritative sources. Tranche 5 may then address cross-catalogue traceability, preserving each catalogue's ownership of its records and assertions.
