# Cross-Catalogue Reference Status

**Scope:** ISS provider and exposure references, their owning relationship assertions and the current IFI/API catalogue boundaries.

**Reconciliation change:** [CR-IS-CAT-03G](../change-requests/CR-IS-CAT-03G-ifi-reference-resolution.md)

## 1. Pinned source state

The ISS reference-integrity gate resolves external identifiers from checked-in snapshots. It does not query sibling repositories at validation time.

| Target catalogue | Canonical entity | Repository | Pinned commit | IDs |
|---|---|---|---|---:|
| Application Components (ISC) | `dea:InformationSystemComponent` | [dea-catalog-application-components](https://github.com/technehub-labs/dea-catalog-application-components) | `1530a667a9eace490fa3344d9afa32fabfb93e64` | 276 |
| Integration Interfaces (IFI) | `dea:IntegrationInterface` | [dea-catalog-integration-interfaces](https://github.com/technehub-labs/dea-catalog-integration-interfaces) | `66d826baa0e4d43c36081be0c4601da797716867` | 627 |

The snapshot file is [target-id-snapshots.yaml](./is-semantic-architecture/target-id-snapshots.yaml). The ISC snapshot remains pinned to the existing CR-IS-CAT-03E target state. The IFI snapshot was generated from the interface records at the IFI commit shown above. The IFI tree contains 627 `interface.yaml` records; its relationship registry contains 627 unique target IDs, and its own validation gates establish that those relationship targets exist in the catalogue.

## 2. ISS reference and assertion counts

| Measure | Count | Authority |
|---|---:|---|
| ISS service records | 623 | `entities/v1-alpha/services/**/service.yaml` |
| ISS `exposed_via` pointers | 623 | ISS service records |
| ISS service-originating `dea:exposes` assertions | 623 | ISS relationship registry |
| Unique ISS exposure targets | 623 | ISS relationship registry |
| IFI interface records | 627 | IFI entity records |
| IFI service-originating `dea:exposes` assertions | 624 | IFI relationship registry |
| IFI component-originating `dea:exposes` assertions | 3 | IFI relationship registry |
| IFI total `dea:exposes` assertions | 627 | IFI relationship registry |

The comparison of the ISS and IFI relationship registries found:

- Every one of the 623 ISS source/target exposure pairs is present in the IFI service-originating edge set.
- Every ISS exposure target is present in the IFI target-ID set.
- All 623 ISS service sources occur in the IFI service-originating edge set.
- IFI has one additional service-originating edge for the legacy `identity-api` interface.

The 623 ISS edges are not 624 because the IFI catalogue preserves an additional legacy relationship required by a sibling registry. The IFI catalogue is allowed to retain that separately governed boundary.

## 3. IFI population composition and legacy anchors

IFI [CR-IS-CAT-04B](https://github.com/technehub-labs/dea-catalog-integration-interfaces/blob/main/change-requests/CR-IS-CAT-04B-population.md) records the population as 622 deterministically derived interface records plus five legacy anchors. The API Gateway Public Interface is one of the legacy anchors and also one of the ISS-declared exposures, so the unique record count is 627, not 628.

| Legacy anchor | Binding | Reason retained |
|---|---|---|
| `dea:integration-interface-identity-api` | Identity Service (ISS) | Existing ISF registry reference `rel:identity-service-exposes-identity-api`; a second interface boundary for the service |
| `dea:integration-interface-api-gateway-public` | API Gateway Service (ISS) | Existing ISC registry reference `isc-rel-007`; also the ISS-declared exposure target |
| `dea:integration-interface-identity-broker-public` | Identity Broker (ISC) | Existing ISC registry reference `isc-rel-014` |
| `dea:integration-interface-employee-portal-internal` | Employee Portal (ISC) | Existing ISC registry reference `isc-rel-102` |
| `dea:integration-interface-agent-orchestrator-internal` | Agent Orchestrator (ISC) | Existing ISC registry reference `isc-rel-203` |

The extra service-originating IFI edge is:

```text
dea:information-system-service-identity-service
  --dea:exposes-->
dea:integration-interface-identity-api
```

The Identity Service ISS record's `exposed_via` pointer remains `dea:integration-interface-identity-service`. The `identity-api` anchor is preserved because the ISF registry references it. The IFI catalogue owns this additional boundary and its assertion. CR-IS-CAT-03G does not alter that ownership or duplicate the pointer in the ISS record.

## 4. API contract catalogue status

The API Contracts catalogue is a separate entity home for `dea:API`, not a second IFI catalogue.

- [CATALOG.yaml](https://github.com/technehub-labs/dea-catalog-api-contracts/blob/main/CATALOG.yaml) reports 627 canonical API entities.
- [CR-API-CAT-02](https://github.com/technehub-labs/dea-catalog-api-contracts/blob/main/change-requests/CR-API-CAT-02-initial-api-contract-population.md) records one canonical API contract per pinned IFI record, with a `specifies` relationship assertion.
- API and IFI records have different entity identities, identifier namespaces and record structures.

The API repository README still contains pre-population wording that describes population as gated. This is a documentation inconsistency in the API repository; its CATALOG and population CR establish the populated state. No API artefacts are changed by this ISS CR.

## 5. Forward-declaration register interpretation

The [forward-declarations.yaml](./is-semantic-architecture/forward-declarations.yaml) file contains 623 entries originally declared under CR-IS-CAT-03E while IFI was empty at the 2026-11-11 slice. The entries remain for traceability and retain their original owning CR, CR-IS-CAT-04B.

After CR-IS-CAT-03G:

- all 623 targets are present in the pinned IFI snapshot;
- all 623 are resolved;
- zero entries remain active forward declarations;
- no entry is deleted merely because its target has since landed.

The reference-integrity gate gives snapshot membership precedence over historical declaration membership. A future target that is absent from the snapshot may still be treated as a forward reference only when the declaration names the correct target catalogue and owning CR.

## 6. Gate behaviour

Gate 8 validates:

1. every `provided_by` target against the pinned ISC snapshot;
2. every `exposed_via` target against the pinned IFI snapshot or a valid active forward declaration;
3. every ISS record `exposed_via` pointer against an ISS-owned `dea:exposes` assertion;
4. every ISS-owned service exposure assertion against a corresponding record pointer;
5. every ISS exposure source against an admitted ISS record;
6. both required ISS anchor records.

The gate does not import or copy the IFI relationship registry into ISS. It verifies target existence and ISS-side pointer/assertion consistency while preserving each catalogue's ownership boundary.

## 7. Regeneration

From a workspace containing local checkouts of both sibling catalogues, regenerate the snapshot with explicit paths and commit pins:

```bash
python3 scripts/build_target_snapshots.py \
  --isc-path ../dea-catalog-application-components \
  --ifi-path ../dea-catalog-integration-interfaces \
  --isc-pin 1530a667a9eace490fa3344d9afa32fabfb93e64 \
  --ifi-pin 66d826baa0e4d43c36081be0c4601da797716867
```

Review the complete snapshot diff and the resulting Gate 8 report. Never replace pinned resolution with live network lookups in CI.
