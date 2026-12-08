# CR-IS-CAT-03G: Resolve ISS references to the populated Integration Interface catalogue

| Field | Value |
|---|---|
| **CR id** | CR-IS-CAT-03G |
| **Title** | Pinned IFI target resolution and ISS exposure-pointer conformance |
| **Status** | Implemented (merged in PR #4) |
| **Date** | 2026-12-08 |
| **Repository** | `technehub-labs/dea-catalog-information-system-services` |
| **Owner** | ISS catalogue |
| **Related** | CR-IS-CAT-03E, IFI CR-IS-CAT-04B, IFI CR-IS-CAT-04C, API CR-API-CAT-02 |

## 1. Objective

Complete the ISS-side reconciliation that became necessary after the Integration Interface (IFI) catalogue was populated under CR-IS-CAT-04B. The ISS repository must resolve its `exposed_via` identifiers against a reproducible, pinned IFI target-ID snapshot rather than continue treating every IFI target as a forward declaration.

The change also strengthens Gate 8 so the ISS record pointers and the ISS-owned `dea:exposes` assertions cannot drift apart.

## 2. Evidence baseline

The reconciliation was performed against:

| Source | Pinned commit | Verified content |
|---|---|---|
| ISS source repository | `4dd10a8b0394eeb74c150de79b7941224de0bbc6` | 623 ISS records and the ISS relationship registry |
| Application Components (ISC) | `1530a667a9eace490fa3344d9afa32fabfb93e64` | 276 provider target IDs |
| Integration Interfaces (IFI) | `66d826baa0e4d43c36081be0c4601da797716867` | 627 interface records and 627 exposure assertions |
| API Contracts | `16ee57035065ae50e48fec5b7d8d66e75acdabb4` | CR-API-CAT-02 population; CATALOG reports 627 canonical API records |

### 2.1 ISS-to-IFI relationship reconciliation

A comparison of the two exposure registries establishes:

- 623 ISS records declare an `exposed_via` target.
- The ISS relationship registry contains 623 service-originating `dea:exposes` assertions.
- Those 623 ISS source/target pairs are present in the IFI relationship registry.
- All 623 ISS exposure target IDs exist in the IFI target-ID set.
- The IFI registry contains 624 service-originating exposure assertions and 3 component-originating assertions.

The additional IFI service edge is:

`dea:information-system-service-identity-service → dea:integration-interface-identity-api`

This is not an unresolved ISS exposure. IFI CR-IS-CAT-04B identifies `identity-api` as a legacy anchor retained for the pre-existing ISF registry assertion `rel:identity-service-exposes-identity-api`. The interface is a second boundary bound to the Identity Service. It remains an IFI-owned legacy anchor and is not added to the ISS record's `exposed_via` list by this CR.

### 2.2 IFI population composition

IFI CR-IS-CAT-04B records 627 unique interface records comprising 622 deterministically derived records and five legacy anchors. The API Gateway Public Interface anchor overlaps one of the 623 ISS-declared exposures. The other legacy anchors preserve existing ISF/ISC references:

- `identity-api`: additional service-bound legacy anchor for the ISF registry.
- `api-gateway-public`: service-bound anchor that is also an ISS-declared exposure.
- `identity-broker-public`, `employee-portal-internal`, `agent-orchestrator-internal`: three component-bound anchors.

This explains the 624 service-originating and 3 component-originating IFI edges without forcing a one-record/one-interface assumption.

### 2.3 API catalogue status observation

The API Contracts repository's CATALOG reports 627 canonical API records, and CR-API-CAT-02 records their population as one API record per pinned IFI boundary. Each API record carries a `specifies` relationship assertion. The API README still contains pre-population wording that says the population is gated; this is a documentation inconsistency in the API repository and is not modified by this ISS CR.

## 3. Scope

1. Extend `scripts/build_target_snapshots.py` to generate both ISC and IFI target-ID snapshots from local checkouts and explicit commit pins.
2. Add the 627 IFI target IDs to `docs/is-semantic-architecture/target-id-snapshots.yaml`, pinned at the IFI commit above.
3. Extend `scripts/check_reference_integrity.py` so `provided_by` resolves against ISC and `exposed_via` resolves against IFI.
4. Treat a target already present in the pinned IFI snapshot as resolved even when it remains listed in the historical forward-declarations register.
5. Check that each ISS record `exposed_via` pointer has a matching ISS-owned `dea:exposes` registry assertion, and that each such registry assertion has a matching record pointer.
6. Retain the historical 623 forward-declaration entries with an explicit resolution status and pin.
7. Update FOUNDATIONS, RECORD-STANDARD, README and repository change-request navigation to reflect the resolved state.
8. Add a cross-catalogue reference-status report with the source pins, set comparison, population composition and legacy-anchor treatment.

## 4. Out of scope

- No changes to the 623 ISS service records.
- No changes to the ISS relationship registry.
- No changes to IFI records or IFI relationship assertions.
- No changes to the ISC catalogue or its target identifiers.
- No changes to API records, API relationships or the API repository README.
- No changes to OpenDEAM entity allocation, metamodel semantics or repository ownership.
- No attempt to add the IFI-owned `identity-api` legacy anchor to the ISS record's `exposed_via` field.

## 5. Acceptance criteria

1. The snapshot contains 276 ISC IDs and 627 IFI IDs, each associated with an exact 40-character commit pin.
2. Gate 8 reports all ISS provider references resolved against ISC and all 623 ISS `exposed_via` targets resolved against IFI.
3. Gate 8 reports zero active forward declarations and zero unresolved references for the current pinned snapshot.
4. The 623 ISS record pointers and 623 ISS-owned service-originating `dea:exposes` assertions agree in both directions.
5. The two required ISS anchor records remain present.
6. Historical forward declarations remain traceable to their original owning CR and are not misreported as unresolved.
7. The IFI-owned `identity-api` legacy anchor is documented as an explicit exception, not treated as a missing ISS pointer.
8. All eight catalogue CI gates pass.

## 6. Implementation notes

The snapshot is generated locally using:

```bash
python3 scripts/build_target_snapshots.py \
  --isc-path ../dea-catalog-application-components \
  --ifi-path ../dea-catalog-integration-interfaces \
  --isc-pin 1530a667a9eace490fa3344d9afa32fabfb93e64 \
  --ifi-pin 66d826baa0e4d43c36081be0c4601da797716867
```

Gate 8 remains offline and deterministic. It reads the checked-in snapshot and never performs a live lookup during CI.

## 7. Follow-on work

This CR closes the immediate stale-reference state. It does not establish a general multi-catalogue conformance framework. A later tranche may add repeatable query and analytical outputs for ISS, then assess service coverage and relationship quality across ISF, ISC, ISS, IFI and API using each catalogue's own authoritative records and assertions.
