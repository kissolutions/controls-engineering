# Klutch Standards Profile — Changelog

## 0.1 (draft, 2026-11-25)
- Profile created. Document model drafted from the owner's description of the standard drawing set; precedence override record defined in the org-standards README.
- Naming page drafted (device tags vs signal names, owner naming standard, prefix conventions, software point rule, panel and controller tags).
- Narrative format drafted: Overview, Requirements, Operating modes, system sections, Setpoints, Alarms; table columns adopted for trial.
- Validation gates drafted (device representation, completeness, valves, dampers, names, drawing sync, issue checks). UTMB client conventions page added.
- Panel and hardware page drafted: separate 120 VAC fuses for the 24 VDC supply and the 24 VAC transformer, fused 24 VAC terminal distribution; dedicated 24 VAC transformer for damper actuators and the damper proving circuit; relay suppression; KMC rules.
- KMC CAN 4–20 mA problem documented; CR-FP rules (KMC1 relay output, starts open, released after EIO boot confirmation) and validation checks added.
- Critical rule: 4–20 mA packing priority on KMC1 (controlling inputs first, across all systems on the controller; monitoring-only overflow to CAN behind its own switched field power, optional CR-FP2).
- Added device selection (EQ Library, ranges, HPO cards), issues and RFIs, intake checklist (door switches), terminal allocation handoff; validation for ranges, fail states (DEVICE tab final answer) and intake items.
- Revision numbering page: MAJOR.MINOR.BUILD.
- Applied outside review (2026-11-26): structured fail behavior columns; DOOR-SW disposition before issue; jumper purpose and class; analog valve feedback as a default with approved exceptions; damper 50% as a default; removed scope keeps history; legend rule; production default; release manifest; CR-FP marked provisional with evidence and open sequence questions; grounding topology scoped; ABB configuration and controller-removed test; monitoring-only defined.
- Rule catalog v0.1: Klutch rules.yaml with four decision tables; framework rule catalog with DT-SCOPE and DT-NAME.
- EDP scope for panel parts: engineered panel components in the EDP; consumables BOM only (DT-DEVICE, FW-ID-04 exemption, KL-SYNC-01 scope).
- File naming: project key = Klutch job number + project name (SharePoint label); one PER and EDP per project; DWG working files at MAJOR only.
- UTMB client conventions: fire stat separated from `_FIRE` (fire stat is the fire alarm system's device, with no Klutch point); fire alarm work package tracks both (2026-12-01).
- Rule catalog correction: quoted values that stopped both rule files loading or silently cut text short (including KL-DEV-03); added a catalog validator and CI check (2026-12-01).
- EDP Disposition adds Replace and Demolish (EDP template v1.2); PER Source Class adds Proposal (PER template v1.4); template references brought to current versions (2026-12-01).
- Rule catalog: new `intake` stage, first in DT-STAGE, with framework rules FW-INT-01 to 08 and KL-INT-03/04; KL-DEV-03 tightened so the cited open item must name the row and the missing field (2026-12-01).
- Names: KL-NAME-01 (EDP Source Document Tag on device and point rows is the P&ID device box / BOM table tag, never a signal name) and KL-NAME-02 (signal names agree across P&ID, wiring and EDP; SCADA name = prefix + signal name); naming and validation pages point to them (2026-12-01).
- Naming: equipment-context shorthand on the P&ID (a bubble inside an equipment box may omit the equipment segment, e.g. `_SS` in the VSD box for `_VSD_SS`); KL-NAME-02 applies it (2026-12-01).
