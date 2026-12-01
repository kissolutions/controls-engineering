# Modbus 001 — Communications Fundamentals & Network Engineering

**Status:** v0.3.0 academic vertical slice finalized and merged 2026-12-01 at the owner's direction. It is a partial course: the complete course is not built, no subject-matter-expert content review is recorded, and the demo does not yet meet the syllabus acceptance criteria for a ready-to-use variant.

> **Curriculum authority:** [MODBUS-001 canonical syllabus v0.2.0 (draft)](SYLLABUS.md). This README tracks the course implementation; `course.json` is a delivery manifest, not an independent course curriculum. Audience/scenario variants derive from the syllabus under the [Course Assembly Contract](../../COURSE-ASSEMBLY-CONTRACT.md).

**Engine reference:** [frozen v0.2](../../engine/baselines/v0.2/index.html).

## Try the course

[Standalone v0.3 HTML demo](../../engine/prototypes/v0.3/modbus-001.html) — save/open locally in a browser. No server or external JS dependencies required.

[Course manifest](course.json) — stable IDs, learning order, domains, authoring status and canonical-source references.

## Course authoring files

```text
course.json                   # chapter map, status and source references
lessons/
  01-00-overview.html         # start / learning objectives
  01-01-modbus-fundamentals.html
  01-02-rs485-physical.html
  01-03-registers-addressing.html
  01-04-tcp-rtu-gateways.html
  01-05-polling-budget.html
scenarios/
  modbus-paths.json            # progressive RTU-to-TCP architectures
  rs485-termination.json       # correct / missing / extra termination
```

The HTML lesson stubs contain *only* markup; reusable interactions live in `training/engine/src/`. Each independent lesson uses `id="learn-<course.json id>"` and can be selected from the course sidebar.

To rebuild: `python training/tools/build_modbus_001.py`.

## Status by section

| Course section | v0.3 result | Remaining work |
|---|---|---|
| 01 Academic | Six dedicated lessons; interactive communication-path and termination stages; register address translator | Engineer review; deeper exercises and chapter quiz integration |
| 02 Playbooks | Original 8-step troubleshooting simulator retained from v0.2 | Convert to independent step stubs; implement complete 10-step network design |
| 03 Calculators | Existing inline performance, retry and RS-485 unit-load tools | Extract common calculator component and validate all method variants |
| 04 Knowledge checks | Original four domain checks | Tagged reusable question bank, chapter and domain filters, completion criteria |

## Coverage against syllabus 0.2.0

The v0.3 lessons were written before syllabus 0.2.0 was expanded. This is a text screening of the built demo (2026-12-01), not an instructional review or a learner assessment.

| Floor ID | Screening result | Where / what is missing |
|---|---|---|
| CF-01 | Present | Lessons 01.1, 01.2 |
| CF-02 | Partial | Lesson 01.3 covers FC03/FC04, offsets and quantity; coils and discrete inputs are not taught |
| CF-03 | Present (brief) | Lesson 01.2; playbook step 4 |
| CF-04 | Present | Lessons 01.1, 01.5 |
| CF-05 | Present | Lessons 01.1, 01.4; playbook step 1 |
| CF-06 | Partial | Playbook step 6 and lesson 01.4 mention the codes; no lesson states that a timeout is not an exception |
| CF-07 | Present | Lesson 01.5; polling calculator |
| CF-08 | Partial | Lesson 01.2 safety note and playbook step 8 (as-left); no as-found preservation step, unsafe-write warning or second-serial-master warning |

Not built: syllabus labs (LAB-00 to LAB-07), playbook steps D01–D10 and T00–T06 as separate units, and the tagged question bank. The demo's 8-step troubleshooting flow is carried over from v0.2 and does not follow the T00–T06 numbering; the canonical troubleshooting playbook starts with preserving the as-found state, which the demo omits.

## Technical authority

Canonical sources:
- [Modbus RTU](https://github.com/kissolutions/knowledgebase_wikijs/blob/main/communications/modbus-rtu.md)
- [Modbus TCP](https://github.com/kissolutions/knowledgebase_wikijs/blob/main/communications/modbus-tcp.md)
- [Network Design Playbook](https://github.com/kissolutions/controls-engineering/blob/main/docs/design-playbooks/patterns/modbus-rtu-network-design.md)
- [Troubleshooting Playbook](https://github.com/kissolutions/controls-engineering/blob/main/docs/design-playbooks/patterns/modbus-communications-troubleshooting.md)
- [Network Performance Method](https://github.com/kissolutions/knowledgebase_wikijs/blob/main/engineering/calculators/communications/modbus-rtu-network-performance.md)
- [Timeout/Retry Method](https://github.com/kissolutions/knowledgebase_wikijs/blob/main/engineering/calculators/communications/modbus-rtu-timeout-retry-impact.md)
- [RS-485 Electrical Loading Method](https://github.com/kissolutions/knowledgebase_wikijs/blob/main/engineering/calculators/communications/rs485-electrical-loading.md)

**Do not** duplicate manufacturer node limits, create new acceptance standards, or treat simulated conditions as commissioning evidence. The full course will require a domain SME review. Knowledgebase source pins in `course.json` were not re-verified at finalization; the two controls-engineering pins matched the files on 2026-12-01.
