# CR-IS-CAT-03J: Align ISS allocation validation to OpenDEAM v0.9.3

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-03J |
| **Title** | Align ISS allocation validator to OpenDEAM v0.9.3 |
| **Status** | Proposed (this PR) |
| **Repository** | `technehub-labs/dea-catalog-information-system-services` |
| **Date** | 2026-12-15 |
| **Depends on** | CR-IS-CAT-03I; OpenDEAM v0.9.3 |
| **Canonical data changes** | None |

## 1. Purpose

Make the ISS catalogue's existing allocation consistency gate enforce the currently approved OpenDEAM root-model release. The projection receiver and canonical projector establish how the pointer is generated; this change ensures catalogue CI rejects a stale pointer even when its entity identity and repository metadata remain internally consistent.

## 2. Validation contract

Gate 2 in `scripts/check_pointer.py` must require:

- `metamodel.version: v0.9.3`;
- entity ID `dea:entity-information-system-service`;
- class alias `ISS`;
- repository `technehub-labs/dea-catalog-information-system-services`;
- the existing canonical rename posture.

The version check is exact, not merely semantic-version syntax validation. A later OpenDEAM release therefore requires a deliberate validator update alongside the corresponding projection and review.

Unit tests cover acceptance of v0.9.3 and rejection of stale or missing root-model version values. The projection-contract workflow runs these tests alongside the receiver event-contract suite. The catalogue workflow continues to execute Gate 2 on every pull request and push.

## 3. Version boundary

This CR governs only the OpenDEAM root-model allocation pin in `metamodel-pointer.yaml`.

The independent OpenDEA metamodel/catalogue schema version remains `1.0.0`. It is not changed, inferred from the root-model version, or used as a substitute for the allocation pin.

## 4. Preservation

No service records, relationship assertions, cross-catalogue snapshots, schema projections, evidence, `CATALOG.yaml`, or catalogue status are changed. The pointer remains generated exclusively by the canonical OpenDEAM projector; this CR changes validation, not allocation data.

## 5. Release discipline

When the root model advances, update the approved expected version through a separate reviewed change, verify the generated pointer, and retain an explicit distinction between root-model release identity and the independent OpenDEA metamodel release.
