# Project Engineering Register (PER) — official blank master

**Latest structural template:** [PROJECT_PER_v1.3.xlsx](PROJECT_PER_v1.3.xlsx) (2026-11-30): same 17-sheet structure as v1.2 with every non-structural value removed (punch list default values cleared; registry guide reduced to a pointer). Usage is shown in the worked example [`../examples/PROJECT_PER_v1.2_EXAMPLE.xlsx`](../examples/PROJECT_PER_v1.2_EXAMPLE.xlsx). Previous releases (v1.2, v1.1, v1.0) remain for history, **not** as initializers; older ones may carry guide text or prior content for that reason.

Before beginning a project, copy the master file to project-controlled storage and create a project revision. Never record project scope, client names, network/serial data, customer documents, personal links, prices or source extracts in this public framework. Engineering acceptance, progress and baselines are not granted by using a template.

v1.2 contains **17 operational sheets**, retaining revised dashboards, separate WORK PACKAGES / WP PROGRESS, the independent PUNCH LIST / ISSUES / RFI REGISTER and traceability registers. The retired hidden `RFI LEGACY` worksheet and two synthetic test tabs are **not** included. Their [QA cases](tests/PER_v1.2_QA.md) and [optional project consistency script](../../scripts/check_project_per.py) remain in this framework, rather than project copies. The `REGISTRY GUIDE` documents the generic data contract.

**Validate:** `python scripts/validate_blank_per.py templates/project-engineering-register/PROJECT_PER_v1.3.xlsx` (requires `openpyxl`). See [changelog](CHANGELOG.md) and [manifest](PROJECT_PER_v1.3_manifest.json).
