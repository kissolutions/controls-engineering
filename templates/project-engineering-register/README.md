# Project Engineering Register (PER) — official blank master

**Current blank master:** [PROJECT_PER_v1.6.xlsx](PROJECT_PER_v1.6.xlsx) (2026-12-01). Usage is shown in the worked example [`../examples/PROJECT_PER_v1.6_EXAMPLE.xlsx`](../examples/PROJECT_PER_v1.6_EXAMPLE.xlsx). Earlier releases remain for history, **not** as initializers; older ones may carry guide text or prior content for that reason.

Before beginning a project, copy the master file to project-controlled storage and create a project revision. Never record project scope, client names, network/serial data, customer documents, personal links, prices or source extracts in this public framework. Engineering acceptance, progress and baselines are not granted by using a template.

The blank master contains **18 sheets**, comprising the Charter and the 17 operational sheets, retaining revised dashboards, separate WORK PACKAGES / WP PROGRESS, the independent PUNCH LIST / ISSUES / RFI REGISTER and traceability registers. The retired hidden `RFI LEGACY` worksheet and two synthetic test tabs are **not** included. Their [QA cases](tests/PER_v1.2_QA.md) and [optional project consistency script](../../scripts/check_project_per.py) remain in this framework, rather than project copies. The `REGISTRY GUIDE` documents the generic data contract.

**Validate:** `python scripts/validate_blank_per.py` (checks the current blank; requires `openpyxl`) and `python scripts/check_template_references.py`. See [changelog](CHANGELOG.md) and [manifest](PROJECT_PER_v1.6_manifest.json).

The CHARTER sheet carries project identity, contacts, code basis and controls-specific scope prompts, including existing systems, power/network interfaces, organization standards and commissioning boundaries. Custom project rows can be added. Detailed scope and evidence records continue in SCOPES and RECORDS.

[Microsoft Excel for web smoke review](tests/PER_v1.6_EXCEL_WEB_QA.md) passed on 2026-12-03. Desktop Excel review, print pagination and a real-project pilot remain pending.
