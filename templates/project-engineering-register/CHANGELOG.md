# v1.6 — Project Charter

2026-12-03. Adds a blank CHARTER sheet with controls-specific project context and interfaces. Retains the 17 existing operational sheets, their 14,503 formulas, 29 validation rules and existing progress functions. Updates the current worked example and version references. Engine recalculation and structural checks passed. Microsoft Excel for web smoke review passed on 2026-12-03; see [review evidence](tests/PER_v1.6_EXCEL_WEB_QA.md). Desktop Excel review remains pending.

# PROJECT_PER template changelog

Blank workbook template for the Project Engineering Register (PER). Copy it into authorized project storage before use; never enter project data in this repository copy.

## v1.5 — 2026-12-01 (proposed)

Adds TAB (test, adjust and balance) and Cx (commissioning) as separate progress columns. Sheets and existing data validations unchanged; formulas 14,127 preserved, 14,503 total.

- `WP PROGRESS`: new `TAB % Complete` (K) and `Cx % Complete` (L) after PreComm, each a 0–1 percentage with the usual `--` (not used) and blank (not entered) conventions. New derived flags `TAB Complete?` (U) and `Cx Complete?` (V).
- `Internal Progress Gates Complete?` (now Y) tests eight columns (O:V). TAB and Cx therefore gate commissioning and closeout, and `--` excludes them for a work package that has neither.
- `DASHBOARD`: new `TAB Completed` (J) and `Cx Completed` (K). `SCOPE DASHBOARD`: new `TAB %` (N) and `Cx %` (O), equal-weight averages over work packages by Primary Scope.
- TAB and Cx are columns, not work packages, so one project can tab and commission several systems or scopes individually. `Site Acceptance Test Complete?` stays Yes/No: commissioned and all punch lists closed.
- Worked example reissued as `templates/examples/PROJECT_PER_v1.5_EXAMPLE.xlsx`. Workbook title and `REGISTRY GUIDE` read v1.5.
- Upgrading a v1.4 project copy: inserted columns shift references, so copy values into a fresh v1.5 instead of inserting by hand, and keep `--` for work packages that do not use TAB or Cx. New cells start blank (not entered), not 0.
- Origin: field pilot (proposal P25 in the Knowledgebase project log); no project data included.

## v1.4 — 2026-12-01 (proposed)

Structure, 17 sheets, 14,127 formulas and data validations unchanged from v1.3 apart from one dropdown value.

- `SOURCES` Source Class adds `Proposal`: lower-confidence evidence of what was offered (see the M1 playbook).
- Workbook title and `REGISTRY GUIDE` now read v1.4 (v1.3 still showed v1.2 in both).
- Worked example reissued as `templates/examples/PROJECT_PER_v1.4_EXAMPLE.xlsx`; its proposal source is classed `Proposal`.
- `scripts/check_template_references.py` fails when a current page points at an earlier template.

## v1.3 — 2026-11-30 (proposed, PR #7)

Blank master with all non-structural content removed; structure, 17 sheets, 14,127 formulas and data validations unchanged from v1.2.

- PUNCH LIST: default "Open" status and age-bucket helper values (1) removed from blank rows. The only remaining value is the B3 numbering seed.
- REGISTRY GUIDE: reduced to a pointer. Usage guidance now lives in the worked example `templates/examples/PROJECT_PER_v1.2_EXAMPLE.xlsx` (same structure).
- Older releases remain for history and keep their guide text (owner decision).

**Correction, 2026-12-01 (same file name; checksum in the manifest updated)**
- `ISSUES` was saved with a filter (status and two work package IDs) that hid 190 of the rows from 5 to 200, and opened scrolled to row 24, so new issues did not show. Filter criteria cleared, rows shown, view reset to row 5. The same correction applies to `templates/examples/PROJECT_PER_v1.2_EXAMPLE.xlsx`. Cells, formulas, styles and validations are unchanged.
- Project copies made before this correction: clear the `ISSUES` filter (Data, Clear) and scroll to the top.
- `scripts/validate_blank_per.py` now checks v1.3 by default and fails on hidden sheets, rows or columns, saved filter criteria, or a view scrolled away from the first data row. Earlier releases are unchanged history and may fail these checks.

## v1.2 — 2026-10-23

Owner-requested blank template promoted from a revised working workbook. **Project-specific data was removed prior to commit.** The **17-sheet distributed master** preserves all 17 operational worksheet formulas, dashboard/column changes, cell formatting conventions, and 29 data-validation rules from the sanitized submitted workbook: **14,127 formulas and 19,147 styled cells**. The REGISTRY GUIDE was rewritten generically. The hidden duplicate `RFI LEGACY` (1,571 formulas) and auxiliary `SB1 FORMULA TESTS` (81 formulas) / `SB2 CHECKS` (16 formulas) were removed following owner review. None of the 17 operational sheets depended on them. Their testing intent is documented in [v1.2 QA](tests/PER_v1.2_QA.md) with optional standalone checks. A first 20-sheet v1.2 draft was briefly committed before this same-day correction; the published v1.2 binary and SHA-256 manifest now reflect the 17-sheet file. The v1.1 workbook remains historical. Run `scripts/validate_blank_per.py` on any release. Template acceptance does not establish project engineering acceptance or live Excel recalculation.

## v1.1 — 2026-10-22

Structure revision, owner-accepted after a pilot on a live project (pilot data not included). Minor version: the register contract, ID schemes and record tabs are unchanged; the work package and progress views changed.

**Work package definition and progress are separate tabs**
- `WORK PACKAGES` now holds definition only and owns WP IDs: ID, package code, boundary, hidden legacy selector, priority, parent WP, primary/additional scope, responsible team or person, method, deliverable, dependencies, progress columns in use, tracking basis, references, review state, notes, and a derived check that each WP has exactly one progress row.
- New `WP PROGRESS` tab holds entered progress, one row per WP ID chosen from `WORK PACKAGES` (dropdown on named range `ValidWorkPackageIDs`): percentages, C&E, program changes, SAT, vendor checks, Blocked (X) and comments. Package code, scope, priority, completion, gate and open punch/RFI/issue counts are formulas.
- `DASHBOARD` and `BLOCKED ITEMS REPORT` read `WP PROGRESS`; blank progress now displays blank instead of 0.

**Progress value convention**
- Number 0–1 = progress; `--` = column not used for this WP; blank = not entered; any other text shows `CHECK`.
- "Completed?" columns keep `--` as `--` (v1.0 showed text as "Yes" because text compares greater than numbers).
- Internal gate is complete when every column the WP uses is complete; shows `No` (was `--`) when not complete, `--` when the WP uses no columns.

**Scope progress is derived**
- `SCOPE PROGRESS` tab removed. `SCOPE DASHBOARD` derives per-column scope progress as the equal-weight average over WPs whose Primary Scope is that scope (blank and `--` excluded), plus WPs gate complete and a blocked-WP count. The scope Blocked? (X) remains human-managed.

**Scope work actions**
- New `SCOPES` column R `Work Actions` carries the M1 action vocabulary (furnish, install, remove, replace, modify, rewire, reprogram, integrate, monitor, test, document, coordinate). Warning-style dropdown: pick one or type several separated by `; `. Blank = not yet established.
- Removed the action-list dropdown that v1.0 had on `SCOPES` column C (Functional / Drawing Boundary, a free-text field).

**Other**
- `RFI REGISTER` Primary WP dropdown uses `ValidWorkPackageIDs` (survives Excel round trips).
- `REGISTRY GUIDE` rewritten as generic guidance, including when to split work packages and the rule for verbatim names (file, folder, document title and drawing-label quotes are copied exactly).
- New check tabs: `WP CHECKS` (structure checks and a sample roll-up test) and `WP FORMULA TESTS` (sample cases for the completion and gate formulas). Sample data only.
- All example and legacy content removed from data rows, saved filters and document properties; v1.1 is blank.

## v1.0

First owner-accepted structure baseline.
