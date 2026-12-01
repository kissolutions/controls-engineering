# Equipment / Device / Points template changelog

Blank workbook template. Copy it into authorized project storage before use; never enter project data in this repository copy.

## v1.2 — 2026-12-01 (proposed)

No column or formula changes from v1.1.

- `Disposition` on EQUIPMENT, DEVICE LIST and IO LIST adds `Replace` (existing item removed and replaced) and `Demolish` (existing item removed only). Full list: Active, Reserved, Interface only, Replace, Demolish, Removed, Superseded.
- TEMPLATE GUIDE defines each value; the worked example is reissued as v1.2.
- v1.1 project copies that used `Superseded` for existing items being taken out should move those rows to `Replace` or `Demolish` at their next revision.

## v1.1 — 2026-11-30 (proposed, PR #7)

Columns appended after the last existing column on each tab; no existing column moved, so v1.0 formulas, references and the 200 template formulas are unchanged.

- **EQUIPMENT:** `Disposition` (Active, Reserved, Interface only, Removed, Superseded).
- **DEVICE LIST:** `Disposition`; `Power Source`; `Conductor Count`; six fail-behavior columns (`Fail: Normal Stop Position`, `Fail: Loss of Actuator Power`, `Fail: Loss of Command Signal`, `Fail: Controller Failure`, `Fail: Expansion Comms Loss`, `Fail: HAND / Manual Operation`); `Fail Determination Status` (Finalized, Open, Undetermined, n/a); `Fail Evidence`.
- **IO LIST:** `Disposition`; `4-20 mA Use Class` (Controlling, Monitoring-only, n/a).
- TEMPLATE GUIDE rows added for each.

Reason: seeded-defect validation runs (2026-11-26/27) showed agents falling back to free-text notes for fail behavior, power / conductors and 4-20 mA class, and the rule catalog needs a disposition to separate removed scope from current scope.

## v1.0

Initial owner-accepted blank template.
