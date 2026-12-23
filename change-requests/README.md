# Change requests

Every change to this catalogue lands through a change request. One CR per PR, with deviations documented in the CRs themselves.

| CR | Scope | State |
|---|---|---|
| `CR-IS-CAT-03A` | Foundation: method, pointer, schema projection, CI. No records. | implemented |
| `CR-IS-CAT-03B` | Taxonomy: ratify the four classification axes; promote three to first-class fields | implemented |
| `CR-IS-CAT-03C` | Documentation standard: per-record template and evidence checklist | implemented |
| `CR-IS-CAT-03D` | Population: admit 623 records; resolve ISC forward reference `isc-rel-006` | implemented |
| `CR-IS-CAT-03E` | Integration: relationship registry, forward declarations and initial reference-integrity gate | implemented |
| `CR-IS-CAT-03F` | Registration as the canonical `dea:InformationSystemService` catalogue home | landed |
| `CR-IS-CAT-03G` | Resolve ISS-to-IFI references against a pinned IFI snapshot; verify record pointers against ISS exposure assertions | implemented |
| `CR-IS-CAT-03H` | Deterministic read-only ISS discovery and relationship query interface | proposed |
| [CR-IS-CAT-03I](./CR-IS-CAT-03I-opendeam-projection-receiver.md) | OpenDEAM allocation projection receiver | landed |
| [CR-IS-CAT-03J](./CR-IS-CAT-03J-opendeam-validator-alignment.md) | Align ISS allocation validation to OpenDEAM v0.9.3 | proposed |
| [CR-IS-CAT-04A](./CR-IS-CAT-04A-cr024-adoption.md) | Confirm authoritative ISS declarations, identity, lifecycle/admission semantics and immutable adoption pin for CR-024 | proposed |

The 03B through 03E wave landed as one PR (the population wave) rather than four sequential PRs. The deviation from the one-CR-per-PR convention is documented in those CRs: the taxonomy, record standard and population gates only have meaning against a populated tree, and the four CRs were sliced so each one's gates fail without the next one's content. CR-03F landed as a separate registration change. CR-03G landed in PR #4 as a separate reference-resolution change and does not alter catalogue records. CR-03H establishes read-only discovery over the admitted ISS population. CR-03I installed the validated root-model projection receiver and its first v0.9.3 projection was merged in PR #7; CR-03J separately aligns catalogue-side stale-pin validation. CR-04A records the ISS owner confirmation required by the central CR-024 adoption register; it does not itself assert consumer-validator acceptance.

## Documents

- [CR-IS-CAT-03A: Information System Service Catalogue Foundation](./CR-IS-CAT-03A-information-system-services-foundation.md)
- [CR-IS-CAT-03B: ISS Record Taxonomy](./CR-IS-CAT-03B-taxonomy.md)
- [CR-IS-CAT-03C: ISS Record Standard](./CR-IS-CAT-03C-record-standard.md)
- [CR-IS-CAT-03D: ISS Catalogue Population](./CR-IS-CAT-03D-population.md)
- [CR-IS-CAT-03E: ISS Cross-Catalogue Integration](./CR-IS-CAT-03E-cross-catalogue.md)
- [CR-IS-CAT-03F: Registration as the ISS Catalogue Home](./CR-IS-CAT-03F-registration.md)
- [CR-IS-CAT-03G: IFI Reference Resolution](./CR-IS-CAT-03G-ifi-reference-resolution.md)
- [CR-IS-CAT-03H: Read-only ISS Query Interface](./CR-IS-CAT-03H-read-only-query.md)
- [CR-IS-CAT-03I: OpenDEAM Allocation Projection Receiver](./CR-IS-CAT-03I-opendeam-projection-receiver.md)
- [CR-IS-CAT-03J: OpenDEAM v0.9.3 Validator Alignment](./CR-IS-CAT-03J-opendeam-validator-alignment.md)
- [CR-IS-CAT-04A: CR-024 Adoption and Authoritative Service Declaration](./CR-IS-CAT-04A-cr024-adoption.md)
