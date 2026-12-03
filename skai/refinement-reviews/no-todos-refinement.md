# Artifacts contain no TODOs — refinement working document

Pass for skai#119, started 2026-12-02. Design spec: `no-todos-design.md`. Reviews run on Codex 6.1 Sol at high effort (the supervisor's choice in the skai#120 pass, reused). Tier: lightweight.

The UI Map tools (`Bin/ui-map.schema.json`, `Bin/ui-map-render.py`, `Bin/ui-map-viewer.v2.js` and `.css`) change with the guides and are covered by their tests, not by the review rounds (supervisor, 2026-12-02).

## Proposal

Sixteen documents, every edit a removal or a shorter replacement:

- The section name, "Assumptions and TODOs" to "Assumptions": product specs authoring and promotion, design specs authoring and promotion, design authoring and promotion, dev specs authoring, UI Map architecture.
- Readiness reads assumptions only: both dev specs guides.
- No `## Deferrals`: UI Map architecture (skeleton, completion line, reopen rule, the "produce these together" list, the entry format), UI Map implementation (one sentence), dev specs implementation (skeleton, the mapping rule, the section's paragraph, the change rule, the plan gate's list).
- No `todos:` or `todo` in the map format: `ui-map-guide.md`, `ui-map-demo.md` (YAML, regenerated Mermaid block, one note).
- `known-gaps.md` rule 3; the README's UI Map architecture phase; the label "TODO (deferred)" in the two placeholder guides.

Checked on a copy before round 1: the ui-map-render tests (13 and 13, one new case: a map with `todos:` or `todo` is refused), the spec-tool test (159 run, 8 skipped) and the design-tool test (7) pass; the schema parses; a search of the guides for "TODO" leaves only progress-marker sentences.

## Round 1 (proposal, not scored)

Verdict: not ready as written. Endorsed: the heading renames, the readiness changes, both Deferrals removals, the gaps wording, the placeholder labels and the README's target sentence. Amended: the map guide and the demo.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 Three example notes still show unfinished work written into a map ("iOS implementation missing", "Subfolder support planned for v2", "Onboarding flow not yet built"), so the removed flag's use moves to `note:` | accept | What the change must say 2 and 4; Details chosen in drafting · `ui-map-guide.md` § Annotations, `ui-map-demo.md` YAML and Mermaid block | Replace the three notes with notes about the architecture, in the reviewer's wording; regenerate the Mermaid block. 6 bytes back in the map guide | Notes stay optional annotations, container-attached notes included; no convention about what a note may say |
| F2 The map guide says "Four annotation types" and three are left | accept | What the change must say 4 · `ui-map-guide.md` § Annotations | "Three annotation types" | `note` and `notes` stay one type |
| A1 (outside the binding sentence) The README's design authoring summary still says the agent "names what the package owes downstream" | accept | What the change must say 2 · `README.md` Usage, design authoring Completion | Delete the clause. 40 bytes | The reconciliation and the supervisor's choice of a direct edit or a request |

F1 departs from the first draft, which kept the notes on the ground of making the smallest edit. The reviewer is right that an example is copied: with the flag gone, a note saying "not yet built" is the same record in another field.

Open question the reviewer raised, for the supervisor: removing the viewer's TODO look from the current viewer version in place, which the standard already lists as needing approval.

### Cap proposal

Measured on a copy with the proposal and the three amendments applied (`wc -c`). The proposed cap is the settled size rounded up to the next 10.

| Guide | Before | Settled | Change | Old cap | Proposed cap |
|---|---:|---:|---:|---:|---:|
| `product-specs-authoring.md` | 19,036 | 19,006 | -30 | 19,040 | 19,010 |
| `product-specs-promotion.md` | 15,535 | 15,525 | -10 | 15,580 | 15,530 |
| the design specs set | 47,658 | 47,642 | -16 | 47,660 | 47,650 |
| `design-authoring.md` | 19,051 | 18,995 | -56 | 19,060 | 19,000 |
| `design-promotion.md` | 13,540 | 13,520 | -20 | 13,550 | 13,520 |
| the dev specs pair | 31,794 | 31,396 | -398 | 31,810 | 31,400 |
| `ui-map-architecture.md` | 37,034 | 36,009 | -1,025 | 37,250 | 36,010 |
| `ui-map-implementation.md` | 52,703 | 52,477 | -226 | 52,740 | 52,480 |
| `ui-map-guide.md` | 17,692 | 16,763 | -929 | 17,850 | 16,770 |
| `ui-map-swiftui-placeholders.md` | 15,072 | 15,070 | -2 | 15,080 | 15,070 |
| `ui-map-compose-placeholders.md` | 16,377 | 16,356 | -21 | 16,380 | 16,360 |
| `known-gaps.md` | 3,350 | 3,347 | -3 | 3,350 | 3,350 |

`ui-map-demo.md` has no cap and goes from 12,989 to 12,471.

On the copy, with everything above applied: the ui-map-render tests, the design-tool test and the spec-tool test pass.

### Supervisor rulings (2026-12-02)

1. The caps are approved as proposed.
2. The viewer's TODO look is removed from the current viewer version in place.
3. The SKAI Figma file is updated where it shows a TODO design.

## Applied (2026-12-02)

The proposal with round 1's three amendments, the tool changes and the bookkeeping (release documents, dated notes in six design standards) are applied to the files.

Checks after applying:

- Tests: ui-map-render 13 and 13, design-tool 7, spec-tool 159 run with 8 skipped, input-path 16; all pass.
- `Managed-Updated-At`: every changed guide under `Guides/` reads 2026-12-02 (`git status --short Guides`, each header read by script): 0 stale.
- Standard sentences: the count of `writing-style.md`, `Do not pick a side`, `recording-inputs.md` and `known-gaps.md` in each changed guide equals its count at HEAD: 0 changed.
- `## Decision Log` is still the last skeleton line in UI Map architecture, dev specs authoring and design authoring.
- Leftovers: `Assumptions and TODOs`, `Assumptions/TODOs`, `Deferrals`, `todos:`, `todo: true`, `owes downstream` across `Guides`, `README.md`, the UI Map schema, renderer and current viewer, `internal/maintain-skai.md`, `internal/maintenance` and `Templates`: 0 occurrences.
- "TODO" left in `Guides` and `README.md` outside progress-marker sentences: four lines in `unit-test-planning-guide.md` (176, 500, 538, 554), all the in-code stub convention of that guide, kept per requirement 7.
- Gates: no `⏳ GATE:` line changed (the diff touches none).
- Sizes by `wc -c`, each within its new cap: product specs authoring 19,006 (19,010) · product specs promotion 15,525 (15,530) · design specs set 47,642 (47,650) · design authoring 18,995 (19,000) · design promotion 13,520 (13,520) · dev specs pair 31,396 (31,400) · UI Map architecture 36,009 (36,010) · UI Map implementation 52,477 (52,480) · map guide 16,763 (16,770) · SwiftUI placeholders 15,070 (15,070) · Compose placeholders 16,356 (16,360) · known gaps 3,347 (3,350).

## Round 2 (applied text)

Verdict: accept the applied removal. No finding within the change. Tool claims were checked by reading the schema, the renderer and the viewer.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| A1 (outside the change) On an ordinary reopen, `ui-map-architecture.md` says to mark `## Map Changes` `Pending re-derivation.` and never says to remove the line at completion; only a request fold does. The renderer skips its entry check while the line is there, and implementation readiness refuses a list that still has it | outside the binding target: routed to the UI Map guides' findings log | none in this standard · `ui-map-architecture.md` § Map Changes, "Produce these together" item 1 | none in this pass | — |

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| r2 | 0 | 0 | 0 | 0 | 0 | 0 |

> No finding in the change · A1 predates the change and sits outside the binding passages, routed to `ui-map-system-findings.md`, neither scored nor noise

A1 was checked against the guide: the marker is added at line 218 and at a fold (line 342), and removed only at a fold (line 348). It is a real gap in that guide and is left for a pass on the UI Map guides, since this pass removes TODOs and repairs nothing else.

## Closure (2026-12-02)

Round 2 was a fresh round over the applied text and left nothing to apply in the binding target, so the pass ends by the stop rule's first case.

| Finding | State | Evidence |
|---|---|---|
| r1 F1 example notes describe unfinished work | closed | The three notes are replaced; round 2 found no example that parks unfinished work |
| r1 F2 "Four annotation types" | closed | "Three annotation types"; round 2 found the count agrees |
| r1 A1 README names work owed downstream | closed | The clause is deleted; round 2 found the README summaries agree |
| r1 open question, viewer changed in place | closed by ruling | Supervisor, 2026-12-02 |
| r2 A1 pending re-derivation line never removed on an ordinary reopen | routed | Outside this change; logged in `ui-map-system-findings.md` |

Net size: every edited guide is shorter; sizes and caps are under Applied.
