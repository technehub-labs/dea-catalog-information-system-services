# CR-IS-CAT-03I: OpenDEAM allocation projection receiver

| Field | Value |
|---|---|
| **CR** | CR-IS-CAT-03I |
| **Title** | Install validated OpenDEAM allocation projection receiver |
| **Status** | Proposed (this PR) |
| **Repository** | `technehub-labs/dea-catalog-information-system-services` |
| **Date** | 2026-12-15 |
| **Depends on** | OpenDEAM v0.9.3; canonical projector in `dea-architecture-framework`; fan-out contract tracked by `dea-architecture-framework#38` |
| **Canonical data changes** | None |

## 1. Purpose

Install the repository-generic receiver for root-model allocation projection. OpenDEAM remains the authority for the ISS allocation and lifecycle; this catalogue remains authoritative for its identity, service records, relationship assertions, evidence, catalogue status and generated catalogue assets.

## 2. Receiver contract

The receiver accepts only the `opendeam-allocation-projection` repository-dispatch event and validates:

- target repository identity, including owner;
- root-model version and matching version tag;
- exact checked-out root-model commit SHA;
- entity IDs against the complete ISS allocation registered in that root-model revision;
- deterministic SHA-256 event identity.

It checks out the exact root-model commit and invokes the canonical `scripts/project_catalogue_allocation.py` projector from that checkout. It does not duplicate projection logic.

## 3. Change scope and preservation

The automation may open a pull request changing only `metamodel-pointer.yaml`. It must preserve catalogue-owned identity, description, links, service records, relationship assertions, evidence, catalogue status and other non-allocation metadata.

The receiver must not modify `CATALOG.yaml`, service records, relationship registries, cross-catalogue snapshots, schema projections or the independent OpenDEA metamodel release metadata.

## 4. Validation and rollout

A dedicated projection-contract workflow tests valid, stale, misdirected, incomplete, foreign and tampered events. Tests also assert the exact ISS allocation identity and repository normalisation.

After this receiver is merged, replay the registered OpenDEAM v0.9.3 event. Review and merge the generated pointer-only projection separately. Validator alignment and any required dependency metadata are a subsequent, separate change; this CR does not imply that the existing catalogue validation workflow already performs root-model release validation.

No release fan-out is considered complete until the receiver outcome and resulting catalogue projection are verified.
