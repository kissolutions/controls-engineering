# Templates — blank masters and examples (proposed policy)

**Status:** proposal for owner review. Nothing has been moved yet.

Every template ships in two forms:

| Form | Purpose | Content |
|---|---|---|
| **Blank master** (`<NAME>_vX.Y.xlsx`) | Copied into project storage to start a project | Headers, formulas, guides and validation only. No project rows. The blank-template check must pass. |
| **Example** (`examples/<NAME>_vX.Y_EXAMPLE.xlsx`) | Shows a person how the system is used and cross-referenced | A small, sanitized data set (a few systems, devices, points, issues, RFIs and change log rows) with the IDs linked across tabs. No client names, addresses, IPs, pricing or private links. |

Rules:

- The blank master is never seeded with example rows "to be deleted"; the example file carries that guidance instead.
- The example is built from a real project's structure but sanitized or synthetic, since this repository is public.
- Example and blank master share a version number; a template change updates both.

Examples (built 2026-11-26 from a sanitized single air handler retrofit):

- `examples/PROJECT_PER_v1.2_EXAMPLE.xlsx`: 2 systems (one in scope, one interface-only), 2 scopes, 3 work packages, 5 sources, 4 records, 2 issues, 3 RFIs (one answered, one open, one notification), 6 links, 3 change log entries using MAJOR.MINOR.BUILD, 1 baseline. Every record, issue and RFI cites the scopes, systems and work packages it affects.
- `examples/Equipment_Device_Points_Template_v1.1_EXAMPLE.xlsx`: 2 equipment items (the AHU and its DDC panel), 13 devices (including engineered panel components: enclosure, power supply, transformer, relays), 9 points. Shows source tags vs signal names vs SCADA names, the v1.1 fail-behavior columns (including a valve whose normal-stop, power-loss and signal-loss positions differ), a reserved safety input, an interface-only device with no point, and points cross-referenced to PER scopes, work packages, records and RFIs.
- All values are illustrative; names, owner and site are fictional.

Current state:

- `project-engineering-register/PROJECT_PER_v1.3.xlsx` is the blank master: no values except the punch list numbering seed; the registry guide points to the example.
- Older PER releases (v1.0 to v1.2) are kept for history and may carry guide text or prior content; they are not initializers (owner decision 2026-11-30).
- `equipment-device-points/Equipment_Device_Points_Template_v1.1.xlsx` is blank apart from its template guide; v1.0 is kept for history.
