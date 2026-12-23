# CR-IS-CAT-04A: CR-024 Adoption and Authoritative Service Declaration

**Status:** proposed for merge; owner confirmation recorded in this change request  
**Owner confirmer:** Emmanuel A. Otchere (`emmanuel-a-otchere`), catalogue owner/maintainer  
**Confirmation date:** 2026-12-23  
**Adoption basis:** CR-024 cross-catalogue referential-integrity declaration contract  
**Issue:** [#9](https://github.com/technehub-labs/dea-catalog-information-system-services/issues/9)

## 1. Purpose

This change request records the Information System Services (ISS) catalogue owner's confirmation of the authoritative record declaration surface, canonical identity, lifecycle and governance admission semantics, and immutable source revision required for CR-024 adoption.

It is an adoption declaration. It does not alter ISS entity semantics, rewrite catalogue records, change relationship ownership, or introduce runtime catalogue lookups.

## 2. Authoritative declaration surface

The catalogue owner confirms:

- **Authoritative records:** every individual `service.yaml` matching `entities/v1-alpha/services/*/*/service.yaml`.
- **Grouping indexes:** `entities/v1-alpha/services/*/index.yaml` are navigation/grouping projections. Their `service_ids` are not full entity declarations and must not be used as a substitute for the service records.
- **No additional record surface:** no other repository path is an authoritative ISS entity-record declaration surface for CR-024.

The record directory layout is versioned. Consumers must not broaden the glob to unrelated files or treat indexes, schemas, relationship registries, documentation, or generated projections as ISS entity records.

## 3. Canonical identity

The canonical entity identifier is the top-level `id` field in each authoritative `service.yaml` record.

The catalogue-specific identifier form is:

```text
dea:information-system-service-<lowercase-hyphenated-slug>
```

The identifier is stable catalogue identity, not a record version, vendor identifier, display name, or filesystem path. The JSON Schema projection enforces the namespace pattern. Grouping indexes may repeat IDs for navigation but do not own identity.

## 4. Lifecycle and referenceability

The authoritative lifecycle field is `lifecycle_status`. Its controlled vocabulary is inherited from the metamodel and constrained by the ISS schema:

| Lifecycle value | CR-024 referenceability |
|---|---|
| `proposed` | Not referenceable. Candidate declaration only. |
| `planned` | Not referenceable. Planned does not mean admitted for consumption. |
| `active` | Eligible for new references only when `governance.approval_status` is `approved` and the record passes the applicable catalogue admission and conformance gates. |
| `deprecated` | Not eligible for new references. Existing references may be retained only for controlled migration/transition and must not be treated as approval for new adoption. |
| `retired` | Not referenceable. Existing references must be treated as invalid for continued use and remediated under the consumer's migration process. |

Lifecycle state and referenceability are not interchangeable. The lifecycle value establishes the maximum permitted use; it does not itself prove governance approval or conformance.

## 5. Governance approval and precedence

The authoritative governance field is `governance.approval_status`, with the schema-controlled values `proposed`, `under_review`, and `approved`.

The owner confirms the following admission rule:

1. `approved` is a necessary condition for a new CR-024 reference.
2. `proposed` and `under_review` prohibit new references, regardless of lifecycle state.
3. Approval does not override lifecycle restrictions. An approved `proposed`, `planned`, `deprecated`, or `retired` record is not thereby eligible for new references.
4. New referenceability therefore requires the conjunction: `lifecycle_status == active`, `governance.approval_status == approved`, and successful applicable catalogue admission/conformance checks.
5. For continued use, `deprecated` signals migration rather than new adoption; `retired` prohibits continued use. A later change in lifecycle or approval does not rewrite the historical state of an immutable snapshot.

This is deliberately a conjunctive rule: lifecycle imposes the lifecycle ceiling; governance approval supplies the separate admission decision. Neither field substitutes for the other.

## 6. Historical pin and current approved revision

The repository has no published GitHub Release at the time of this confirmation. The schema's `metamodel_version: 1.0.0` is a schema-projection version, not a catalogue release and must not be represented as one.

The owner confirms the following immutable Git revision as the initial CR-024 adoption snapshot and historical pin:

- Repository: `technehub-labs/dea-catalog-information-system-services`
- Branch observed: `main`
- Commit: `d06806e6fe2d1083bb90f9727368528476668bc2`
- Commit URL: https://github.com/technehub-labs/dea-catalog-information-system-services/commit/d06806e6fe2d1083bb90f9727368528476668bc2
- Confirmation date: 2026-12-23

This is an immutable source snapshot, not a claim that a named release tag exists. Consumers must pin the full commit SHA. The approved revision is not a floating branch name. A later approved revision requires a new explicit owner confirmation and updated adoption evidence; it must not silently replace this historical pin.

## 7. Relationship and temporal boundaries

CR-024 consumers validate against immutable catalogue snapshots. This declaration does not authorise runtime lookups, reverse links, catalogue back-references, or mutation of ISS records by consuming catalogues.

Historical resolution remains as-of-pin. A later upstream change does not retroactively alter the rooted identity or historical resolution of an embedded reference. It may trigger reassessment of continued use under the applicable XREF signals and CR-025 temporal semantics.

ISS continues to own its service records and its own relationship assertions. Sibling catalogues retain authority over their records and relationship registries.

## 8. Evidence and verification

The declaration is grounded in these repository assets:

- `entities/v1-alpha/services/**/service.yaml` — authoritative ISS records.
- `entities/v1-alpha/services/*/index.yaml` — grouping/navigation indexes.
- `schemas/information-system-service.schema.json` — identifier, lifecycle and approval enumerations.
- `docs/RECORD-STANDARD.md` — record evidence and admission requirements.
- `docs/CROSS-CATALOGUE-REFERENCE-STATUS.md` — immutable ISC/IFI target snapshots and reference-integrity policy.
- `d06806e6fe2d1083bb90f9727368528476668bc2` — confirmed immutable ISS source snapshot.

The catalogue's own CI remains authoritative for validating changes to this declaration. This CR does not assert that a consumer-side validator has accepted the declaration; that acceptance must be recorded by the CR-024 governance/adoption process.

## 9. Decision

The ISS catalogue owner confirms the declaration surface and semantics above for CR-024 adoption. The initial historical pin is the full commit SHA stated in section 6. This CR records the owner confirmation as repository-governed evidence; operational adoption remains subject to the central CR-024 adoption register and consumer-validator acceptance.
