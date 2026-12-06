# CR-IS-CAT-03F: Registration as the dea:InformationSystemService Catalog Home

| Field | Value |
|---|---|
| CR id | CR-IS-CAT-03F |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-catalog-information-system-services (README.md, change-requests/) |
| Metamodel | dea-metamodel CR-MET-023 (companion) |
| Related | CR-IS-CAT-03A..03E, CR-022F (dual-home finding  -  re-allocation resolution), dea-governance CR-023 (register v13, ordered after CR-MET-023) |

## Objective

Record this repository's registration as the canonical
`dea:InformationSystemService` catalogue home, completing the CR-022F
dual-home resolution by re-allocation: the metamodel `catalog_repo`
pointer moves here from `dea-catalog-platform-services` in CR-MET-023
(merges first  -  R1 ordering), and the dea-governance portfolio register
(row: entities `[dea:InformationSystemService]`, populated/623,
`index: bespoke`) updates in dea-governance CR-023 after it.

## Content

- README registration statement (§ below the status header).
- No record, layout, gate, or schema changes: the bespoke eight-gate
  layout stays exactly as landed by CR-IS-CAT-03A..03E; the portfolio
  register row carries `index: bespoke` (CR-013 v12 row convention).
- The metamodel-pointer pin stays `OpenDEAM v0.7.0` until the next
  root-model fan-out regenerates it (never hand-edited, per this
  repository's GOVERNANCE); the pin is informational  -  this repository
  has no validate-allocation id-gate workflow.

## The duplication question (closed)

The 2026-12-05 census settled the CR-022F "duplication" concern: this
catalogue's 623 `dea:information-system-service-*` records share no id
namespace with `dea-catalog-platform-services`' `dea:platform-service-*`
records (zero cross-grep hits) and are complementary by design (this
catalogue positions platform-service as a conditional specialisation  - 
README §"What this catalogue is not"). The homes are therefore split,
not merged: ISS holds the interaction-boundary services; platform-services
keeps the PlatformService specialisation.

## Acceptance criteria

1. README carries the registration statement.
2. All eight gates still green (no record or layout change).
3. CI green (validate-catalogue).

## NOT-List

- Does NOT edit records, indices, relationships, forward declarations or
  the metamodel pointer file.
- Does NOT add a CATALOG.yaml kit index (bespoke row convention).
- Does NOT land the register row (dea-governance CR-023; ordered).
