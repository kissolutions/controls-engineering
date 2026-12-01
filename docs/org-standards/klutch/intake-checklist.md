---
title: Klutch Project Intake Checklist
page_type: governance
page_status: draft
profile_id: klutch
profile_version: 0.1
---

# Klutch Project Intake Checklist

Questions to settle at project intake, before design. Look for the answer in the proposal, the vendor submittals and the client's documents first; raise an Issue only when the answer is not already there.

| Item | Applies to | Rule |
|---|---|---|
| Door switches | Every air handler | AHUs have access doors. Reserve a DOOR-SW input (on the safety relay) during preliminary design. It needs a disposition before issue: device confirmed, or confirmed absent. If intake answers the question immediately, no reservation is needed. |
| Owner point naming standard | Every project | Register it as a source (see [Naming](naming.md)). |
| Owner standards and unwritten expectations | Every project | Check the client conventions pages (for example [UTMB](client-conventions/utmb.md)). |

*(Further intake items to be added from project experience.)*

The `intake` stage of the [rule catalog](rules.yaml) checks this list (KL-INT-03 naming standard, KL-INT-04 door switch; client conventions under framework rule FW-INT-08).

## Reserved safety inputs

A reserved safety input that has no device yet is jumpered so the system can run. The jumper is shown on the drawings with its purpose and removal condition, and is recorded as an open item until the device is installed or confirmed not to exist. Distinguish an **unused provision** (no device expected) from a **required safety device that is missing** (the jumper defeats a required safety and needs owner acknowledgment).
