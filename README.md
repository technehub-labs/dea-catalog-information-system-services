# Information System Services

> An Information System Service (ISS) is a service provided by an information system or software platform to a consumer, expressed as a contract about the exchange of capability, functionality or data.

**OpenDEA entity:** `dea:InformationSystemService` · **Class alias:** `ISS` · **Layer:** L5 · **Building block:** L5-integration · **Canonical catalogue:** this repository

[![View ISS in the Metamodel Explorer](https://img.shields.io/badge/Metamodel%20Explorer-View%20ISS-2C3E50?style=shield)](https://technehub-labs.github.io/metamodel/?entity=ISS)

This repository is the governed catalogue of Information System Service contracts in OpenDEA. It provides a vendor-neutral, evidence-backed view of the services that information systems and software platforms offer to consumers. It is intended to support business understanding, enterprise and solution architecture, integration design, sourcing, portfolio analysis, governance and machine-assisted exploration.

The catalogue describes **what is offered to a consumer and under what contract**. It does not attempt to inventory every application, implementation component, function, endpoint, API specification or deployed runtime.

---

## Start here

Choose the route that best matches the question you are trying to answer.

| If you are... | Start with... | Typical questions |
|---|---|---|
| Business leader, sponsor or capability owner | [Business and service ownership](#business-and-service-ownership) | What services support an outcome? Who consumes them? Where are service dependencies and ownership boundaries? |
| Product, process or business analyst | [Business architecture and analysis](#business-architecture-and-analysis) | Which system services support a process or capability? What does a service offer and to whom? |
| Enterprise, domain or solution architect | [Enterprise and solution architecture](#enterprise-and-solution-architecture) | How do functions, components, services and interfaces relate? Which service contracts can be reused? |
| Integration or API architect / engineer | [Integration and engineering](#integration-and-engineering) | Which interfaces expose a service? What is the distinction between an ISS contract, an interface and an API contract? |
| Procurement, commercial or vendor manager | [Sourcing and commercial analysis](#sourcing-and-commercial-analysis) | What service capability is required independently of vendor product choices? What evidence supports the requirement? |
| Governance, risk or assurance practitioner | [Governance and assurance](#governance-and-assurance-value) | What is admitted, evidenced, approved, active or subject to review? |
| Researcher, learner or catalogue contributor | [Learning and contribution](#10-learning-and-contribution) | How is ISS defined, classified, evidenced, validated and changed? |
| AI agent or machine consumer | [Machine consumption](#9-machine-consumption) | Which files are authoritative? How should identifiers, relationships, provenance and evidence be interpreted? |

**A useful first inspection:** read [the Foundations](./docs/FOUNDATIONS.md), review [the four-axis taxonomy](./docs/TAXONOMY.md), then inspect a representative [service record](./entities/v1-alpha/services/card-payment-network/dea-information-system-service-card-payment-network-authorization-clearing-settlement-transaction-authorization/service.yaml).

## Catalogue at a glance

| Measure | Current repository position |
|---|---|
| Admitted ISS records | **623** |
| Generic system classes represented | **34** |
| Typed relationship edges in the ISS registry | **1,247** |
| Classification axes | **4** |
| Automated catalogue validation gates | **8** |
| Canonical entity | `dea:InformationSystemService` |
| Catalogue status | `populated` |
| OpenDEAM allocation status | `planned` |

The record and edge counts describe different things: records are service catalogue instances; edges are typed relationship assertions. Counts and cross-catalogue observations in this README are a documentation snapshot, not a substitute for inspecting the current source files and CI results.

---

## 1. Understanding Information System Services

### 1.1 The service contract

An Information System Service is a contract offered by an information system or software platform to one or more consumers. The contract states the capability, functionality or data made available and identifies the consumers for whom the offering is intended.

A service is therefore defined by its consumer-facing offer, not by the vendor product, software module, deployment topology or protocol used to fulfil it.

The catalogue applies a practical boundary test:

> Could two materially different implementations fulfil the same service contract?

- **Yes:** the contract can be represented as an Information System Service.
- **No:** the record is likely describing an implementation responsibility or structure and should be examined as an Information System Component (ISC), not as an ISS.

For example, a transaction authorisation contract could be fulfilled by different vendor systems or by a bespoke implementation. The contract remains recognisable even when its implementation changes. The component that performs the authorisation work is a separate architectural concern.

### 1.2 What this catalogue is, and is not

| Concept | What it represents | Where it is governed |
|---|---|---|
| **Information System Service (ISS)** | A consumer-facing service contract: what is offered, to whom and under what terms | **This repository** |
| Information System Function (ISF) | A unit of functional behaviour performed by an information system or component | [System Functions catalogue](https://github.com/technehub-labs/dea-catalog-system-functions) |
| Information System Component (ISC) | An implementation responsibility, structure or execution boundary that provides system behaviour or services | [Application Components catalogue](https://github.com/technehub-labs/dea-catalog-application-components) |
| Integration Interface (IFI) | The interaction boundary through which a service or component is exposed | [Integration Interfaces catalogue](https://github.com/technehub-labs/dea-catalog-integration-interfaces) |
| API (`dea:API`) | A contract artefact specifying an interface, such as its request and response structure | [API Contracts catalogue](https://github.com/technehub-labs/dea-catalog-api-contracts) |
| Integration runtime or platform | Technology that implements or operationalises an integration boundary, such as a gateway, broker, bus or adapter | Implementation and technology architecture; not an ISS record merely by virtue of its role |

These concepts are related but not interchangeable. A service is not a function, a component, an interface or an API specification. An API contract may specify an interface; it does not replace the service contract or become the interface itself.

### 1.3 The four classification axes

Every admitted ISS record is classified on four axes. Classification helps users compare and filter records; it does not replace the canonical identifier or uniquely identify a service.

| Axis | Field | Question answered | Controlled values |
|---|---|---|---|
| Service kind | `service_kind` | What kind of contract is offered? | `authentication`, `data-access`, `transaction`, `notification`, `analytics`, `integration`, `platform-runtime`, `other` |
| Consumer class | `consumer_class` | Who consumes the service? | `internal-application`, `internal-analyst`, `internal-machine`, `external-partner`, `external-customer`, `mixed` |
| Interaction pattern | `interaction_pattern` | How is the exchange shaped? | `request-response`, `event-push`, `event-subscribe`, `streaming`, `batch`, `mixed` |
| Contract maturity | `service_contract.contract_status` | How settled is the service contract? | `draft`, `published`, `deprecated`, `retired` |

The first three axes are promoted to first-class record fields and mirrored in tags. Contract maturity is represented by `service_contract.contract_status`. The controlled terms and their interpretation are maintained in [TAXONOMY.md](./docs/TAXONOMY.md).

**Do not confuse classification with lifecycle or governance.** A record's `lifecycle_status`, its `service_contract.contract_status` and its `governance.approval_status` answer different questions:

- `lifecycle_status` describes the semantic lifecycle of the catalogue record.
- `contract_status` describes the maturity or lifecycle posture of the service contract.
- `approval_status` describes its governance approval posture.

A record can therefore be semantically active and have a published contract while its governance approval remains proposed. These are distinct dimensions and must be interpreted from their own fields, not collapsed into one overall status.

---

## 2. Position in OpenDEA

OpenDEA separates semantic definition, architectural allocation, governed catalogue instances and tools that consume or present those assets. This repository is the canonical instance catalogue for ISS; it does not redefine the entity semantics or own the records of sibling catalogues.

| OpenDEA concern | Responsibility | Authority or asset |
|---|---|---|
| Semantic definition | Defines entity meaning, identity, attributes and relationship semantics | [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) |
| Architecture context and allocation | Establishes the OpenDEA architecture and allocates entities to layers and building blocks | [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) |
| Enterprise concept foundations | Provides the wider enterprise concept framework and semantic context | [dea-metaframework](https://github.com/technehub-labs/dea-metaframework) |
| Governed ISS instances | Maintains admitted service records and the ISS relationship registry | **This repository** |
| Related system catalogues | Maintains functions, components, interfaces and API contract records under their own entity scopes | [ISF](https://github.com/technehub-labs/dea-catalog-system-functions) · [ISC](https://github.com/technehub-labs/dea-catalog-application-components) · [IFI](https://github.com/technehub-labs/dea-catalog-integration-interfaces) · [API](https://github.com/technehub-labs/dea-catalog-api-contracts) |
| Exploration and presentation | Supports browsing and navigation across published OpenDEA assets | [dea-web-viewer](https://github.com/technehub-labs/dea-web-viewer) |
| Governance and portfolio oversight | Coordinates governed catalogue registration and portfolio-level oversight | [dea-governance](https://github.com/technehub-labs/dea-governance) |

### 2.1 Authority boundaries

The following model adapts the authority-boundary view used in the Integration Interface catalogue. It shows where ISS sits without implying that this repository owns upstream semantics or downstream presentation.

```mermaid
flowchart TB
    subgraph SEM["Semantic and architecture authorities"]
        MM["dea-metamodel<br/>Entity semantics and relationships"]
        AF["dea-architecture-framework<br/>OpenDEA allocation and architecture context"]
        MM --> AF
    end

    subgraph CAT["Independently governed catalogues"]
        ISF["ISF<br/>System Functions"]
        ISC["ISC<br/>Application Components"]
        ISS["ISS<br/>Information System Services"]
        IFI["IFI<br/>Integration Interfaces"]
        API["API<br/>API Contracts"]
    end

    subgraph CON["Presentation and machine consumption"]
        VIEW["dea-web-viewer<br/>Browse and explore"]
        AGENT["Tools, analytics and AI agents<br/>Query and analyse governed assets"]
    end

    MM --> ISS
    AF --> ISS
    ISF -.-> ISS
    ISC -->|"provides / implementation context"| ISS
    ISS -->|"exposes"| IFI
    API -.->|"specifies interface"| IFI
    ISS --> VIEW
    IFI --> VIEW
    ISS --> AGENT

    classDef authority fill:#e8f1fb,stroke:#315b85,color:#142b43
    classDef catalogue fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef consumer fill:#f4f0fa,stroke:#735b91,color:#2e2140
    class MM,AF authority
    class ISF,ISC,ISS,IFI,API catalogue
    class VIEW,AGENT consumer
```

The diagram is an orientation model. Its dashed links identify related semantic or contextual relationships; they should not be read as proof that a particular edge is asserted in a catalogue registry. The authoritative representation of each relationship is defined by the relevant metamodel and maintained by its owning catalogue.

### 2.2 Entity allocation and version interpretation

The current machine-readable pointer in [metamodel-pointer.yaml](./metamodel-pointer.yaml) records:

- Entity allocation: `dea:entity-information-system-service`
- Class alias: `ISS`
- Layer: `L5`
- Building block: `L5-integration`
- OpenDEAM root-model allocation version: `v0.9.3`
- Allocation status: `planned`
- Catalogue status: `populated`

The catalogue schema at [information-system-service.schema.json](./schemas/information-system-service.schema.json) identifies its catalogue-instance projection as metamodel version `1.0.0`. These are separate version references in separate artefacts. Do not interpret the schema's `metamodel_version` field as the OpenDEAM pointer version, or infer that the populated catalogue changes the root allocation status. The pointer is generated from the architecture authority and must not be edited manually.

The repository was registered as the canonical ISS catalogue home on 2026-12-06 under the CR-IS-CAT-03F / metamodel CR-MET-023 sequence. The ISS repository name matches its allocated canonical name; the related ISF, ISC and IFI repository names still have allocation-versus-actual-name reconciliation recorded in [FOUNDATIONS.md](./docs/FOUNDATIONS.md).

---

## 3. How enterprise needs relate to information system services

An ISS contract is meaningful in the context of the enterprise outcomes and activities it supports. Business capabilities, processes, information needs and stakeholder outcomes provide the context for identifying service requirements. The service catalogue then describes the system-facing offer that can support those needs.

```mermaid
flowchart TB
    OUT["Enterprise outcomes and value"]
    CAP["Business capabilities"]
    PROC["Business processes and activities"]
    NEED["Information and interaction needs"]
    FUNC["Information System Functions<br/>ISF: functional behaviour"]
    SERVICE["Information System Services<br/>ISS: consumer-facing contracts"]
    COMP["Information System Components<br/>ISC: implementation responsibility"]
    INTERFACE["Integration Interfaces<br/>IFI: interaction boundaries"]
    API["API contracts<br/>API: interface specification"]

    OUT --> CAP
    CAP --> PROC
    PROC --> NEED
    NEED --> FUNC
    FUNC --> SERVICE
    COMP -->|"provides"| SERVICE
    SERVICE -->|"exposes"| INTERFACE
    API -.->|"specifies"| INTERFACE

    classDef business fill:#f4f0fa,stroke:#735b91,color:#2e2140
    classDef system fill:#eaf5ed,stroke:#3e7550,color:#173522
    class OUT,CAP,PROC,NEED business
    class FUNC,SERVICE,COMP,INTERFACE,API system
```

This is a conceptual trace, not a prescribed one-to-one transformation or a claim that every business process has a corresponding service record. A business need may be supported by multiple functions and services; a service may support multiple processes, capabilities or consumer groups. The actual relationships must be established through governed evidence and the relevant catalogue records.

### 3.1 A practical service realisation view

The next diagram focuses on the distinctions that matter when moving from an identified service need to an implementable and consumable system service.

```mermaid
flowchart LR
    CON["Consumer<br/>business, application,<br/>partner or machine"]
    CONTRACT["ISS service contract<br/>offering, consumers,<br/>contract maturity"]
    COMPONENT["ISC component<br/>responsibility and<br/>execution structure"]
    INTERFACE["IFI interaction boundary<br/>protocol and interaction<br/>characteristics"]
    API["API contract<br/>request/response<br/>or message specification"]
    RUNTIME["Integration runtime<br/>gateway, broker, adapter<br/>or platform"]

    CON -->|"consumes"| CONTRACT
    COMPONENT -->|"provides"| CONTRACT
    CONTRACT -->|"exposes"| INTERFACE
    API -.->|"specifies"| INTERFACE
    RUNTIME -.->|"operationalises"| INTERFACE

    classDef contract fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef implementation fill:#e8f1fb,stroke:#315b85,color:#142b43
    classDef context fill:#f4f0fa,stroke:#735b91,color:#2e2140
    class CONTRACT contract
    class COMPONENT,INTERFACE,API,RUNTIME implementation
    class CON context
```

The solid service-to-interface and component-to-interface exposure relationships are represented in the Integration Interface catalogue's relationship registry. The API-to-interface relationship is separately governed by the API catalogue and metamodel. A runtime platform is implementation context, not an interface entity merely because it hosts or routes an interaction.

### 3.2 Relationship vocabulary

The ISS entity uses the following relationship vocabulary. Connections are asserted in the relationship registry rather than duplicated as inline relationship state on the record.

| Relationship | ISS role | Interpretation |
|---|---|---|
| `dea:specializes` | Source | Specialisation to Core `dea:Service`; platform-service specialisation is conditional on the record genuinely representing a software-platform service |
| `dea:provides` | Source and target | A component or another service may provide an ISS; a service may itself provide another service |
| `dea:uses` | Target | A component or process may consume an ISS |
| `dea:exposes` | Source | An ISS exposes an Integration Interface as an accessible interaction boundary |

A relationship being present in the vocabulary does not imply that every possible relationship has been asserted or populated. See [the ISS relationship registry](./relationships/v1-alpha/relationships.yaml) and the metamodel for the authoritative semantics.

---

## 4. Catalogue relationships and current cross-catalogue position

OpenDEA catalogues are separate governed assets. This repository owns the ISS records and ISS relationship registry; sibling catalogues own their respective entities and relationship assertions.

| Catalogue | Entity / alias | Actual repository | Relationship to ISS |
|---|---|---|---|
| System Functions | Information System Function / ISF | [dea-catalog-system-functions](https://github.com/technehub-labs/dea-catalog-system-functions) | Functional behaviour provides context for the service offer |
| Application Components | Information System Component / ISC | [dea-catalog-application-components](https://github.com/technehub-labs/dea-catalog-application-components) | Components provide or implement services |
| **Information System Services** | **InformationSystemService / ISS** | **This repository** | **Canonical service contract catalogue** |
| Integration Interfaces | IntegrationInterface / IFI | [dea-catalog-integration-interfaces](https://github.com/technehub-labs/dea-catalog-integration-interfaces) | Services expose interfaces through `dea:exposes` |
| API Contracts | API / API | [dea-catalog-api-contracts](https://github.com/technehub-labs/dea-catalog-api-contracts) | API contracts specify interfaces through the separately governed `dea:specifies` relationship |

### 4.1 Integration Interfaces: an important update

The ISS documentation was originally written while the Integration Interface catalogue was empty. That is no longer the current repository landscape.

The current [Integration Interfaces catalogue](https://github.com/technehub-labs/dea-catalog-integration-interfaces) contains **627 admitted interface records** and **627 asserted `dea:exposes` edges**. Its population composition is documented in [CR-IS-CAT-04B](https://github.com/technehub-labs/dea-catalog-integration-interfaces/blob/main/change-requests/CR-IS-CAT-04B-population.md):

- **622** interfaces were deterministically derived from ISS service exposures.
- **Five** legacy anchors were retained to preserve existing ISF and ISC registry references. The API Gateway Public Interface anchor is also one of the 623 ISS-declared exposure targets, so it does not add a 628th unique record.
- The five anchors are `identity-api`, `api-gateway-public`, `identity-broker-public`, `employee-portal-internal` and `agent-orchestrator-internal`.

The relationship breakdown is **624 service-originating** and **3 component-originating** edges. The 624 service edges comprise the 623 ISS-declared exposure targets plus one additional legacy edge: `dea:information-system-service-identity-service → dea:integration-interface-identity-api`. That second Identity Service boundary is retained because the ISF registry already references it (`rel:identity-service-exposes-identity-api`). It is owned by the IFI catalogue and is not an omitted ISS record pointer. The three component-originating anchors preserve ISC references.

#### ISS-side resolution

Under [CR-IS-CAT-03G](./change-requests/CR-IS-CAT-03G-ifi-reference-resolution.md), this repository now vendors **627 IFI target IDs** from IFI commit `66d826baa0e4d43c36081be0c4601da797716867`. All **623** ISS `exposed_via` targets resolve against that pinned snapshot. The ISS relationship registry contains 623 service-originating `dea:exposes` assertions, and the reference-integrity gate checks that those assertions agree with the record pointers. The 623 entries in [forward-declarations.yaml](./docs/is-semantic-architecture/forward-declarations.yaml) remain as historical provenance; they are no longer active forward references.

See [Cross-Catalogue Reference Status](./docs/CROSS-CATALOGUE-REFERENCE-STATUS.md) for the pinned commits, counts, relationship-set reconciliation and legacy-anchor treatment. The IFI catalogue's [Conceptual Models](https://github.com/technehub-labs/dea-catalog-integration-interfaces/blob/main/docs/CONCEPTUAL-MODEL.md) remain a useful companion for understanding authority boundaries and relationship semantics.

### 4.2 API Contracts: a distinct entity and responsibility

The [API Contracts catalogue](https://github.com/technehub-labs/dea-catalog-api-contracts) defines `dea:API` as a contract artefact specifying the request/response shape of an interface. It is not the service itself and it is not the Integration Interface entity.

The API catalogue has **627 canonical API records**, admitted under [CR-API-CAT-02](https://github.com/technehub-labs/dea-catalog-api-contracts/blob/main/change-requests/CR-API-CAT-02-initial-api-contract-population.md), with its [CATALOG.yaml](https://github.com/technehub-labs/dea-catalog-api-contracts/blob/main/CATALOG.yaml) reporting 627 canonical entities. Each API record carries its own `specifies` relationship assertion to the corresponding interface. The API population is distinct from the 627 IFI records: the two catalogues describe different entities with different identifier namespaces and record structures.

**Documentation observation:** the API catalogue README still contains pre-population wording that says its population is gated. Its CATALOG and CR-API-CAT-02 establish the populated state; the README should be reconciled by that catalogue's owner.

### 4.3 Repository naming and identity

Use canonical entity and record identifiers for semantic resolution. Do not infer entity identity from a repository slug. [FOUNDATIONS.md](./docs/FOUNDATIONS.md) records the difference between OpenDEAM allocated repository names and the actual repositories currently holding the IS-family catalogues. ISS already matches its allocated repository name; some sibling catalogues retain repository-name transition work. This is repository governance context, not a reason to alter their identifiers or ownership from this catalogue.

---

## 5. What the catalogue enables

The catalogue makes service offerings visible independently of vendor product choices and implementation details. Its value is not simply the number of records; it is the ability to compare, trace and govern service contracts using common semantic definitions and evidence.

### Business and operating model value

- **Service visibility:** establish what system services are offered to business, application, partner and machine consumers.
- **Capability and process alignment:** connect business needs to the system-facing services that support them, where those relationships are evidenced.
- **Ownership and accountability:** identify the named consumer, provider references, functional owner, steward and governance posture carried by records.
- **Service dependency understanding:** examine service-to-service and service-to-component relationships where asserted.
- **Portfolio rationalisation:** compare equivalent service offerings across system classes and identify potential overlap for further investigation.
- **Sourcing neutrality:** express requirements as vendor-neutral service contracts before evaluating products or suppliers.
- **Change assessment:** identify service and interface relationships that may require review when a service, component or integration boundary changes.

### Architecture and engineering value

- **Architecture discovery:** locate existing service contracts and understand their position relative to functions, components and interfaces.
- **Solution design:** assess whether an existing service contract can be reused or whether a new service boundary is justified.
- **Integration design:** trace services to their exposed interfaces without treating the interface as the service.
- **Contract alignment:** keep the service offer, interaction boundary and API specification conceptually distinct.
- **Reference integrity:** resolve canonical identifiers against pinned catalogue snapshots and inspect typed relationship assertions.
- **Repeatable analysis:** use structured YAML, JSON Schema, taxonomy and relationship data as inputs to scripts and machine consumers.

### Governance and assurance value

- **Evidence-led admission:** every admitted record carries a semantic basis, admitting change request and corroborating references.
- **Vendor neutrality:** vendor systems corroborate industry practice; they are not canonical service identities.
- **Controlled classification:** four closed classification axes support consistent comparison and validation.
- **Provenance:** records retain change-request and authorship metadata.
- **Quality controls:** eight automated validation gates detect structural, semantic, evidence and reference-integrity defects.

The catalogue is an architectural reference. It is not a live service registry, runtime observability platform, endpoint monitor, security certification, procurement approval or proof that a service is deployed and available.

---

## 6. Personas and practical use pathways

The following personas are role groupings, not a requirement that every organisation use these exact job titles. One person may occupy several roles. The catalogue is useful when each role starts from its decision or analysis question and follows the relevant governed records.

### 6.1 Business and commercial personas

#### Business and service ownership

- Enterprise executive or business sponsor
- Business capability owner
- Business service owner
- Product owner or product manager
- Business operations manager

**Typical use:** understand which system services support an outcome or capability, who consumes them, and where service ownership or dependency questions require attention.

#### Business architecture and analysis

- Business architect
- Business process architect
- Business analyst
- Process owner
- Business transformation lead

**Typical use:** trace business process and information needs to candidate system functions and service contracts; identify gaps or duplication for further validation.

#### Sourcing and commercial analysis

- Procurement or strategic sourcing manager
- Vendor management manager
- Commercial analyst
- Contract and supplier manager
- Technology investment analyst

**Typical use:** define vendor-neutral service requirements, compare market offerings against a stable service contract, and separate the required service from a supplier's implementation approach.

### 6.2 Technical personas

#### Enterprise and solution architecture

- Enterprise architect
- Domain architect
- Solution architect
- Application architect
- Information systems architect

**Typical use:** understand the service catalogue as an architectural layer, trace service-to-component and service-to-interface relationships, and assess reuse or change impact.

#### Integration and engineering

- Integration architect
- API architect
- Integration engineer
- Software engineer
- Systems integration specialist

**Typical use:** identify service contracts and exposed interfaces, preserve the distinction between service, interface and API specification, and use canonical identifiers when designing integrations.

#### Platform and operations

- Platform architect
- Cloud architect
- Infrastructure architect
- Site reliability engineer
- IT operations manager

**Typical use:** understand the service contracts that platform capabilities support and identify implementation or runtime evidence needed beyond the catalogue.

#### Information architecture and catalogue engineering

- Information architect
- Data architect
- Enterprise information modeller
- Architecture governance lead
- Catalogue steward or semantic modeller

**Typical use:** interpret schema and taxonomy, validate cross-catalogue references, maintain evidence and provenance, and propose governed changes.

### 6.3 AI agents and machine consumers

Potential machine-consumer roles include:

- Enterprise architecture assistant
- Service discovery and classification agent
- Architecture dependency analysis agent
- Procurement and requirements analysis agent
- Integration design assistant
- Catalogue quality and governance agent

An agent should cite the source record and relationship assertion supporting each conclusion. It must not convert inferred relationships, vendor corroboration or stale forward declarations into asserted facts.

### 6.4 Common use journeys

| Journey | Starting question | Catalogue path | Expected output |
|---|---|---|---|
| Service discovery | What services are available for this system class or consumer need? | System-class index → service record → contract and consumers | Shortlist of relevant service contracts |
| Business alignment | Which system services support this process or capability? | Business context → ISF → ISS, with evidence for each link | Traceable service-support view |
| Architecture design | How is a service implemented and exposed? | ISS → provider reference / ISC → IFI exposure record | Service realisation and interaction-boundary view |
| Procurement and sourcing | What service contract should a supplier fulfil? | Offering, consumers, service kind, interaction pattern and evidence | Vendor-neutral service requirement |
| Portfolio rationalisation | Where might equivalent or overlapping services exist? | Filter by system class, offering and four classification axes | Candidate overlap analysis for human validation |
| Governance and assurance | Can this record be relied upon for a decision? | Lifecycle, contract maturity, approval, evidence, provenance and CI | Evidence-based assurance assessment |

---

## 7. Exploring the catalogue

### 7.1 Repository navigation

The repository is organised around governed records, supporting documentation, schemas, relationship assertions and validation controls.

```text
dea-catalog-information-system-services/
├── metamodel-pointer.yaml
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── FOUNDATIONS.md
│   ├── TAXONOMY.md
│   ├── RECORD-STANDARD.md
│   └── is-semantic-architecture/
│       ├── target-id-snapshots.yaml
│       └── forward-declarations.yaml
├── schemas/
│   └── information-system-service.schema.json
├── entities/v1-alpha/services/
│   └── <system-class>/
│       ├── index.yaml
│       └── <service-record>/
│           └── service.yaml
├── relationships/v1-alpha/
│   └── relationships.yaml
├── change-requests/
└── .github/workflows/
    └── validate-catalogue.yml
```

The system-class directory and its `index.yaml` provide navigation. The individual `service.yaml` file is the authoritative record. The relationship registry is the authoritative source for typed relationship connections; a record's reference fields should be interpreted together with the registry and its provenance.

### 7.2 Read a service record

A record should be interpreted as a connected set of concerns:

| Field or group | What it tells you |
|---|---|
| `id`, `type`, `name`, `description` | Canonical identity and vendor-neutral service meaning |
| `version`, `lifecycle_status` | Record version and semantic lifecycle posture |
| `service_kind`, `consumer_class`, `interaction_pattern` | Three first-class classification axes |
| `service_contract.offering` | Capability, functionality or data made available |
| `service_contract.consumers` | Named consumer class or group for the offering |
| `service_contract.contract_status` | Contract maturity |
| `provided_by` | Canonical provider component or service references |
| `exposed_via` | Integration Interface identifiers referenced by the service |
| `external_references` | Vendor-system corroboration; not canonical identity |
| `governance` | Functional ownership, stewardship, approval and source/evidence |
| `metadata` | Change-request and record provenance |

The complete field and evidence requirements are defined by [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md) and enforced through the catalogue validation scripts.

### 7.3 Worked example: Transaction Authorization Service

The [Transaction Authorization Service](./entities/v1-alpha/services/card-payment-network/dea-information-system-service-card-payment-network-authorization-clearing-settlement-transaction-authorization/service.yaml) illustrates how the catalogue expresses an offering without making a vendor product its identity.

| Concern | Example interpretation |
|---|---|
| Canonical identity | `dea:information-system-service-card-payment-network-authorization-clearing-settlement-transaction-authorization` |
| Service kind | `transaction` |
| Consumer class | `mixed` |
| Interaction pattern | `request-response` |
| Contract maturity | `published` |
| Lifecycle | `active` |
| Provider | A canonical Application Component reference |
| Exposure | An Integration Interface reference |
| Vendor evidence | Three distinct vendor-system references |
| Governance | Approval status is recorded separately from lifecycle and contract maturity |

This example demonstrates why the status dimensions must remain separate. It also demonstrates vendor neutrality: the vendor references corroborate that materially different implementations can fulfil the contract; none becomes the canonical ISS identifier.

### 7.4 Record admission and evidence

An ISS record is admitted only when it satisfies the catalogue's semantic and evidence requirements. In summary:

1. It passes the substitutability test: materially different implementations can fulfil the same contract.
2. It names at least one consumer in `service_contract.consumers`.
3. It identifies at least one canonical provider reference, subject to the repository's reference-resolution policy.
4. It has a canonical `dea:information-system-service-<slug>` identifier.
5. It declares a valid lifecycle state and one value on each classification axis.
6. It cites the metamodel clause and admitting change request.
7. It contains corroboration from at least three distinct vendor systems.

Vendor corroboration is evidence that the service contract reflects industry practice. It does not establish a vendor product as a canonical OpenDEA entity. Read the full [ISS Record Standard](./docs/RECORD-STANDARD.md) before proposing or relying on a record.

### 7.5 Relationship interpretation

The ISS catalogue keeps record references and relationship assertions distinct. For example, `provided_by` and `exposed_via` identify related catalogue entities on the record; the typed relationship registry carries the connection assertion and its provenance.

When tracing a relationship:

1. Start from the canonical ISS identifier.
2. Inspect the relevant record fields.
3. Locate the corresponding typed edge in `relationships/v1-alpha/relationships.yaml`.
4. Check relationship type, direction, target identifier, validity and provenance.
5. Resolve the target against the appropriate pinned snapshot or current owning catalogue.
6. Record whether the link is asserted, forward-declared, inferred for analysis or unresolved.

Do not infer a relationship merely because two record names appear similar or because a relationship type exists in the metamodel vocabulary.

---

## 8. Classification and admission model

The following model adapts the classification-and-assurance view from the Integration Interface catalogue to the ISS admission rules.

```mermaid
flowchart TB
    CAND["Candidate service offering"]
    TEST{"Can materially different<br/>implementations fulfil<br/>the same contract?"}
    CON{"Are one or more<br/>consumers identified?"}
    CLASS["Classify the service<br/>on all four axes"]
    PROVIDER["Identify provider<br/>and canonical references"]
    EVID["Record semantic basis,<br/>admitting CR and evidence"]
    VEND["Corroborate with at least<br/>3 distinct vendor systems"]
    VALID["Run schema, taxonomy,<br/>evidence and reference gates"]
    ADMIT["Admitted ISS record"]
    EDGE["Typed relationships<br/>maintained in registry"]
    REJECT["Re-scope or retain as<br/>a candidate; do not admit"]

    CAND --> TEST
    TEST -->|"No"| REJECT
    TEST -->|"Yes"| CON
    CON -->|"No"| REJECT
    CON -->|"Yes"| CLASS
    CLASS --> PROVIDER --> EVID --> VEND --> VALID --> ADMIT --> EDGE

    classDef decision fill:#fff5e6,stroke:#9b6a25,color:#51370d
    classDef accepted fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef rejected fill:#fbecec,stroke:#9c4545,color:#4b2020
    class TEST,CON decision
    class ADMIT,EDGE accepted
    class REJECT rejected
```

The four axes classify the service contract; they do not establish its identity. Two records may share a classification tuple and remain distinct because their provider set or offering differs. Duplicate detection and taxonomy interpretation are specified in [TAXONOMY.md](./docs/TAXONOMY.md).

---

## 9. Machine consumption

The catalogue is designed for deterministic inspection and machine processing. It is a repository-backed data source, not a hosted query API.

### 9.1 Machine-readable assets

| Asset | Machine-consumer purpose |
|---|---|
| `metamodel-pointer.yaml` | Resolve the entity allocation and catalogue registration context |
| `schemas/information-system-service.schema.json` | Validate catalogue record structure |
| `entities/v1-alpha/services/**/service.yaml` | Read admitted service instances |
| `entities/v1-alpha/services/**/index.yaml` | Navigate records by system class |
| `relationships/v1-alpha/relationships.yaml` | Traverse typed relationship assertions |
| `docs/TAXONOMY.md` | Interpret controlled classification vocabularies |
| `docs/RECORD-STANDARD.md` | Interpret evidence and record requirements |
| `docs/CROSS-CATALOGUE-REFERENCE-STATUS.md` | Inspect pinned ISC/IFI target snapshots, reconciled exposure pairs and legacy-anchor exceptions |
| `docs/is-semantic-architecture/target-id-snapshots.yaml` | Resolve ISC provider and IFI exposure references reproducibly against pinned target IDs |
| `docs/is-semantic-architecture/forward-declarations.yaml` | Inspect historical declarations; snapshot membership determines whether each target remains forward-declared or is now resolved |

### 9.2 Rules for AI agents and automated tools

A machine consumer should:

- Treat the record `id` as canonical identity and preserve its namespace.
- Read the individual `service.yaml` record; use indexes for navigation, not as a substitute for record content.
- Validate classification values against the controlled taxonomy.
- Preserve lifecycle, contract maturity, approval status, evidence and provenance as separate fields.
- Resolve cross-catalogue references against a pinned snapshot or an explicitly identified current source.
- Read typed relationships from the relationship registry and preserve direction, type and provenance.
- Distinguish asserted relationships from forward declarations, conceptual relationships and analytical inferences.
- Treat external vendor references as corroborating evidence only.
- Avoid claiming runtime deployment, availability, endpoint behaviour, security posture or operational performance unless supported by separate authoritative evidence.

For generated analysis, report the source commit or snapshot pin, selection criteria, matching canonical IDs, relationship evidence and known coverage limitations. This makes the result reproducible and reviewable.

---

## 10. Learning and contribution

### 10.1 Recommended learning sequence

1. **Understand the entity:** read the definition and the service-versus-component substitutability test in this README.
2. **Understand the architecture:** inspect the [Metamodel Explorer](https://technehub-labs.github.io/metamodel/?entity=ISS) and the [OpenDEA architecture framework](https://github.com/technehub-labs/dea-architecture-framework).
3. **Understand the method:** read [FOUNDATIONS.md](./docs/FOUNDATIONS.md) and its decision-points register.
4. **Understand classification:** read [TAXONOMY.md](./docs/TAXONOMY.md).
5. **Understand admission:** read [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md).
6. **Inspect real instances:** review a system-class index, a service record and its relationship assertions.
7. **Trace the wider architecture:** follow the service's provider into ISC and its exposed interface into IFI; consult the API catalogue for the separate API contract responsibility.
8. **Understand change control:** review the relevant [change requests](./change-requests/README.md) and the validation workflow before proposing changes.

### 10.2 Repository structure and documentation

| Path | Purpose |
|---|---|
| [`metamodel-pointer.yaml`](./metamodel-pointer.yaml) | Generated pointer to the OpenDEAM entity allocation and catalogue registration; do not edit manually |
| [`docs/FOUNDATIONS.md`](./docs/FOUNDATIONS.md) | Scope, admission method, rationale, cross-catalogue policy and decision register |
| [`docs/TAXONOMY.md`](./docs/TAXONOMY.md) | Four classification axes, controlled terms and duplicate interpretation |
| [`docs/RECORD-STANDARD.md`](./docs/RECORD-STANDARD.md) | Record fields, evidence bar and provenance requirements |
| [`docs/CROSS-CATALOGUE-REFERENCE-STATUS.md`](./docs/CROSS-CATALOGUE-REFERENCE-STATUS.md) | Pinned ISC/IFI reference state, population reconciliation and legacy-anchor exceptions |
| `docs/is-semantic-architecture/` | Pinned target snapshots and forward-declaration records |
| `schemas/` | Catalogue-instance JSON Schema projection |
| `entities/v1-alpha/services/` | Admitted service records and system-class indexes |
| `relationships/v1-alpha/` | Typed relationship registry |
| `change-requests/` | Governed changes and decisions |
| `.github/workflows/` | Automated catalogue validation |

### 10.3 Governance and change control

Changes to this catalogue are made through explicit change requests. The authority to change an artefact depends on its role.

| Artefact or concern | Change authority |
|---|---|
| Entity semantics, identity and canonical allocation | OpenDEA metamodel and architecture governance |
| `metamodel-pointer.yaml` | Generated from the authoritative OpenDEAM allocation; do not edit manually |
| Catalogue schema projection | This repository, through a CR aligned to the normative metamodel |
| Taxonomy and admission method | This repository, through a CR |
| ISS records and relationship registry | This repository, through a CR and the admission/validation requirements |
| Sibling catalogue records and relationships | The owning sibling repository |
| Viewer and other consuming projections | The relevant presentation or tool repository; projections do not supersede source authority |

The repository's registration as the canonical `dea:InformationSystemService` catalogue home was recorded on 2026-12-06. The registration resolves the earlier dual-home concern by assigning the 623 ISS records to this repository while the platform-services home retains its separate `dea:PlatformService` specialisation. See [CR-IS-CAT-03F](./change-requests/CR-IS-CAT-03F-registration.md) and the [change-request index](./change-requests/README.md).

For a proposed catalogue change:

1. Identify the semantic or data-quality problem and the authority responsible for it.
2. State the change request, scope, impact and evidence.
3. Check the normative metamodel, taxonomy and record standard.
4. Update records and relationship assertions only in their owning catalogue.
5. Run the relevant local validation scripts and submit the change for CI.
6. Reconcile pinned references and dependent catalogues where the change affects cross-catalogue identity or relationships.

### 10.4 Automated validation

The repository's `validate-catalogue` workflow runs eight gates:

| Gate | Validation concern |
|---|---|
| 1 | YAML and JSON parsing |
| 2 | Metamodel pointer presence and internal consistency |
| 3 | Schema projection and record conformance |
| 4 | D-004 and D-005 writing rules |
| 5 | Records directory and population posture |
| 6 | Four-axis taxonomy and classification consistency |
| 7 | Record evidence requirements |
| 8 | Cross-catalogue reference integrity |

The workflow is defined in [validate-catalogue.yml](./.github/workflows/validate-catalogue.yml). Run the same scripts locally before submitting a change:

```bash
python3 scripts/check_parse.py
python3 scripts/check_pointer.py
python3 scripts/check_schema_projection.py
python3 scripts/check_writing_rules.py
python3 scripts/check_record_posture.py
python3 scripts/check_record_taxonomy.py
python3 scripts/check_record_evidence.py
python3 scripts/check_reference_integrity.py
```

A local pass is useful evidence, but the pull request's CI run is the authoritative validation of the proposed commit.

---

## 11. Related OpenDEA assets

| Asset | Why it matters to ISS |
|---|---|
| [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) | Normative definition of InformationSystemService and its relationships |
| [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) | OpenDEAM architecture context and entity allocation |
| [dea-metaframework](https://github.com/technehub-labs/dea-metaframework) | Enterprise concept framework and semantic foundations |
| [dea-catalog-system-functions](https://github.com/technehub-labs/dea-catalog-system-functions) | Functional behaviour related to service offerings |
| [dea-catalog-application-components](https://github.com/technehub-labs/dea-catalog-application-components) | Components that provide or implement services |
| [dea-catalog-integration-interfaces](https://github.com/technehub-labs/dea-catalog-integration-interfaces) | Interaction boundaries exposed by services and components |
| [dea-catalog-api-contracts](https://github.com/technehub-labs/dea-catalog-api-contracts) | API contract artefacts that specify interfaces |
| [dea-web-viewer](https://github.com/technehub-labs/dea-web-viewer) | Exploration and presentation of OpenDEA assets |
| [dea-governance](https://github.com/technehub-labs/dea-governance) | Catalogue registration and governance coordination |

## 11. Read-only service discovery

The repository provides an offline query utility for repeatable discovery across the 623 admitted service records. It supports exact classification and status filters, provider and interface lookup, text search, one-hop traversal of ISS-owned relationship assertions, and deterministic JSON or CSV output.

Start with the [ISS Query Guide](./docs/QUERY-GUIDE.md). The utility is a read-only projection: service records, the relationship registry and pinned ISC/IFI snapshots remain authoritative. It does not perform live sibling-catalogue queries or infer relationships.

## 12. Glossary

| Term | Meaning in this catalogue |
|---|---|
| **Service contract** | The consumer-facing offer describing capability, functionality or data made available and the terms of exchange |
| **Substitutability test** | The test of whether materially different implementations could fulfil the same contract |
| **Consumer** | The application, analyst, machine, partner, customer or other party identified as consuming the service |
| **Provider** | The canonical component or service identified as providing the ISS |
| **Integration Interface (IFI)** | The interaction boundary exposed by a service or component |
| **API contract** | The contract artefact that specifies an interface, not the service or interface entity itself |
| **Canonical identifier** | The stable OpenDEA identifier used to identify an entity or record independently of vendor naming |
| **Forward declaration** | A governed reference to a target not yet present in the pinned target snapshot, with its target catalogue and owning CR identified |
| **Relationship registry** | The catalogue asset that carries typed relationship assertions and their governance context |
| **Vendor corroboration** | External references from distinct vendor systems used as evidence that a service contract is real industry practice |

---

**Catalogue identity:** `dea:InformationSystemService`  
**Class alias:** `ISS`  
**Canonical repository:** [technehub-labs/dea-catalog-information-system-services](https://github.com/technehub-labs/dea-catalog-information-system-services)  
**Current catalogue status:** Populated; 623 admitted records
