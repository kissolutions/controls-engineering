# Controls Engineering — Agent Entry Point

Applies to Claude, ChatGPT, Codex and other agents using this repository.

## Authority and purpose

Read the parent [KIS Systems Engineering Framework v1.0](https://github.com/kissolutions/knowledgebase_wikijs/blob/main/governance-and-doctrine/systems-engineering-framework-v1.md) and [repository boundaries](docs/governance-and-doctrine/repository-boundary.md) before design work.

This package owns **controls engineering**. It does not generate controller code; `kissolutions/bas-logic-gen` owns implementation logic, patterns, archetypes and platform bindings. The engineering-to-logic boundary is a reviewed, versioned handoff; never silently update an issued engineering input in response to programming convenience.

The initial lifecycle documents are **proposals for pilot review**, not automatic authority to reclassify an existing project's records or rewrite approved designs. Preserve existing project decisions and source IDs during migration.

## First-pass workflow

1. Identify project storage and authoritative working registers. Register contract/client sources, versions and excluded materials; identify vendor documentation separately.
2. Extract and reconcile contractual scope, responsibilities and interfaces before asserting what KIS will build.
3. Independently enumerate systems, equipment assemblies, devices, points, dependencies and existing/new work actions from the source; preserve prior project markups/workbooks as prior-work evidence.
4. Verify completeness against sources through a separate review pass. Record unresolved source conflicts, omissions and unknowns with owner and `resolve_by`.
5. Present a consolidated M1/M2 owner-review package. Approved attributes/geometry are protected; do not infer universal acceptance from a milestone or snapshot.
6. Derive requirements and narrative, then develop design architecture and coordinated outputs. Distinguish source-prescribed behavior from proposed and externally approved changes.
7. Generate downstream schedules, diagrams, and programming handoff from authoritative project records, preserving version and traceability.

## Non-negotiable controls

- Do not fabricate devices, points, equipment, capacities, code applicability, sequences or scope obligations to make a gate pass.
- Do not call an unreviewed inference a source fact, or treat silence in one document as confirmed absence.
- An existing device within a modeled system can be interface-only or outside implementation scope. Scope is a separate dimension from modeled existence.
- Distinguish **System** (functional context), **Equipment** (physical assembly), **Device** (physical article), **Point** (signal), **Interface** (boundary crossing) and optional **Component** (mechanical/functional constituent).
- Physical containment / Parent ID, served-by dependencies, network connectivity and contract responsibility are separate relationships.
- Keep internal IDs stable. Source tags, displayed labels, annotations and vendor models are different identifiers.
- Null/unresolved does not mean zero, none, excluded, or accepted. Preserve both conflicting source values and revisions.
- Never edit a generated view as an alternate source of truth. Owner corrections must return into the explicitly designated canonical project records.
- Record human acceptance, snapshots and configuration baselines separately. An accepted location may be held while other equipment attributes remain provisional.
- Independent review checks source completeness; programmatic validators check only stated input data conditions.
- No client documents, sensitive project data, credentials or client markups in this repository; keep approved anonymized/synthetic precedents only.

## Organization profile, client conventions and rule catalog

At project intake, before step 1 of the first-pass workflow:

1. **Declare the organization profile and version** for the project (for example `klutch 0.1`) and record it in the PER SOURCES. Read [Organization Standards Profiles](docs/org-standards/README.md) for the precedence order and override rules, then the declared profile (Klutch: [`docs/org-standards/klutch/README.md`](docs/org-standards/klutch/README.md)).
2. **Activate client conventions** that apply (for example [UTMB](docs/org-standards/klutch/client-conventions/utmb.md)) and record them in the PER SOURCES. Register the owner's point naming standard as a source.
3. **Run the profile's intake checklist** (Klutch: [`intake-checklist.md`](docs/org-standards/klutch/intake-checklist.md)).
4. **Validate with the rule catalog**, not by re-reading prose: [framework rules](docs/engineering-data/rule-catalog/framework-rules.yaml) plus the profile's rules (Klutch: [`rules.yaml`](docs/org-standards/klutch/rules.yaml)). Run the rules for the current issue stage (DT-STAGE; a new project starts at `intake`), report every rule as pass / fail / n/a / not performed, and group findings by root cause ([catalog README](docs/engineering-data/rule-catalog/README.md)).
5. **Execution profile:** the package is built to run on a fast model; tasks marked for a deeper model are flagged to the PE before they start ([agent execution profile](docs/governance-and-doctrine/agent-execution-profile-proposal.md)).

Identifier ownership: the PER owns systems, scopes, sources, issues and decisions; the EDP owns equipment, devices, points and their approved names ([identifier consistency validation](docs/engineering-data/identifier-consistency-validation.md)). Start new registers from the blank templates; see `templates/examples/` for a worked example of the cross-references.

## Relevant pages

- [Lifecycle](docs/design-playbooks/controls-engineering-lifecycle.md)
- [M1 Source & Scope](docs/design-playbooks/processes/m1-source-scope-intake.md)
- [M2 Inventory & Reconciliation](docs/design-playbooks/processes/m2-engineering-inventory.md)
- [Canonical model](docs/ontology/canonical-model/README.md)
- [Logic handoff](docs/interfaces/engineering-to-logic-handoff.md)
- [Legacy migration](docs/governance-and-doctrine/legacy-bas-playbook-migration.md)

Treat all M1–M6 labels in these initial files as **provisional mappings**, pending pilot/owner review. Do not overwrite the independently versioned legacy controls stages in bas-logic-gen.

## Official workbook initialization

Before opening a new project PER or engineering inventory, retrieve the versioned templates from this repository (rather than reconstructing the workbook structure):

- `templates/project-engineering-register/PROJECT_PER_v1.5.xlsx` — canonical project-level register / PM-PE work management views (changes: `templates/project-engineering-register/CHANGELOG.md`).
- `templates/equipment-device-points/Equipment_Device_Points_Template_v1.2.xlsx` — independent EQUIPMENT / DEVICE LIST / IO LIST deliverable (includes Disposition, power and conductors, six fail-behavior columns, and 4-20 mA use class; changes: `templates/equipment-device-points/CHANGELOG.md`).

Instantiate copies in authorized project storage and identify those copies as authoritative for that project. Never write live project data back into the framework templates. Relate inventory rows to PER scopes, work packages, source records and engineering dispositions through stable IDs; unresolved relationships remain unverified, not invented. Project-specific progress, issues, and acceptance do not flow from the generic template.

## Architecture / plant takeoff guardrails

When sizing PLC, remote I/O, networks or gateways, separate the **signal source**, **physical termination**, **I/O resource**, **logic owner**, **enclosure**, and **Work Package**. Counts must distinguish hardwired base, excluded, conditional and network points. Never conflate backup CPU, network redundancy, hot backup and certified redundant-controller capabilities. See [`docs/engineering-data/point-allocation-and-counting-proposal.md`](docs/engineering-data/point-allocation-and-counting-proposal.md) and draft plant patterns in [`docs/design-playbooks/patterns/`](docs/design-playbooks/patterns/).

## Training syllabus and scenario-specific course generation

When an engineer asks for a training course, field-preparation brief, workshop or lunch-and-learn, follow the **[KIS Course Assembly Contract](training/COURSE-ASSEMBLY-CONTRACT.md)** before building an HTML page. For MODBUS-001, read the **[canonical modular syllabus](training/courses/modbus-001/SYLLABUS.md)**; that syllabus owns learning outcomes, mandatory conceptual floor, block IDs and labs.

- Extract audience, reason for training, system/equipment, known/unknown issues, available time, delivery format, authorized tests and desired proficiency from the user's natural request. Do not require a long structured intake form.
- Select and reorganize syllabus learning blocks, playbook steps, calculators, lab activities and assessments; preserve stable IDs and a coverage matrix. Keep unassessed competencies explicit.
- Check technical claims against canonical Knowledgebase methods, domain playbooks and manufacturer documents for the exact models and revisions. Do not fabricate field facts, supported registers, gateway routes or hardware capacities.
- Make a scenario-specific **derived** course variant, ideally portable/mobile-capable HTML when requested; version its profile, source snapshot, scope, assessment and generation record.
- Keep project/client information and field evidence in approved private project storage. Only generic sanitized teaching examples belong in this public repository.
- **Never modify the frozen v0.2 HTML baseline** to regenerate a variant. The v0.3 Modbus course demo is separate: a partial vertical slice, not a complete or accepted course (remaining work and syllabus coverage are in `training/courses/modbus-001/README.md`).
