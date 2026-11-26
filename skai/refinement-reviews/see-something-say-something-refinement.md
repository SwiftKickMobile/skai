# See something, say something — refinement working document

Pass for skai#120, started 2026-11-26. Design spec: `see-something-say-something-design.md`. Reviews run on Codex 6.1 Sol at high effort (supervisor's choice). Tier: lightweight.

## Round 1 (proposal, not scored)

Proposal: 27 edits (E1–E27). Verdict: do not apply unchanged; the two sentences and most deletions are sound. Edits E6, E7, E9, E13–E22, E25–E27 endorsed; E1–E5, E8, E10–E12, E23, E24 amended.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 The maintainer rules pick guides by "works from more than one source", which also fits the test and debugging guides | accept the problem, reject the fix | Which guides · process-flow § Blocked gates, § Sub-bullet labels; gated-workflows; guide-authoring sanity scan | The reviewer's list of guide names is rejected (supervisor, 2026-11-26: house style names no guides). The house style defines by property which guides carry a sentence and which form; the definition awaits the supervisor. The scan also checks one copy, right form, right place | The gap pointer rule; the blocked-gate template; no sentence in excluded guides |
| F2 "Only when…" filters in four Discussion guides still let the agent decide a conflict itself | accept | The rule · design specs authoring § What Earns an Item; dev specs authoring § Discussion items; UI Map architecture and implementation § Discussion | Put the sentence before each filter and scope the filter to other choices | Immaterial ordinary choices still take a default; clear mechanical findings still skip Discussion |
| F3 `validate` prints a fault in an untouched base file as a `note:` and exits 0, so no check "fails" (verified in `Bin/spec-tool.py`) | accept | The rule (a conflict that was already there) · both spec promotion readiness intros; product specs authoring pre-gate pass; design-specs.md; spec-file-shape.md `validate` row; spec-tool.py usage text | Guides say to read every diagnostic, `note:` lines included; the shape guide and tool text describe the label, not what blocks | The tool's exit status and classification; scope of inspection |
| F4 A readiness failure on unchanged content in a held file returns the package to authoring without asking | log only | Two routes · both spec promotion guides § Gates, readiness | none | — |
| A1 Both promotion Purposes still say a base defect starts a package against the base | accept | What changes (old statements deleted) · both spec promotion guides § Purpose | Delete the clause | Package defects still return to authoring |
| A2 Dev specs implementation hands a design conflict to authoring in the same response, with no stop of its own, against E20 | ruled: leave the guide out | Which guides (dev specs implementation: stop form) · dev specs implementation § Gates and the stop list | See below | Returns to authoring for other design problems |

F4 rationale: the return to authoring is itself a blocked gate the supervisor reads and can redirect, and authoring is where the Discussion is. No wrong action is taught.

A2: the guide's existing route already puts a design conflict in front of the supervisor, as an item in authoring's Discussion. Adding the stop form gives it two routes; the reviewer's repair adds a second stop before the transfer. Options: leave this guide out of the change until it gains its own Discussion (skai#146, skai#147 rewrite this exact handoff), or add the stop form with the reviewer's exception. Recommendation: leave it out. **Ruling (supervisor, 2026-11-26): leave the guide out; note posted on skai#147.** E20 and E21 are withdrawn.

The reviewer measured the proposal and its recommended shape on a temporary copy; caps are proposed once the house-style definition is settled, from a measurement of the settled shape.


## Settled shape (2026-11-26, after the supervisor's rulings)

- House style defines by property which guides carry a conflict sentence, with no guide names (supervisor): a guide whose work builds on more than one source, and whose job is not to decide between them. A guide with a Discussion section takes the Discussion form; any other takes the stop form.
- Dev specs implementation is out (E20, E21 withdrawn); it meets the definition and is a known exception until skai#147.
- F2: the Discussion sentence goes before each "only when" filter in design specs authoring, dev specs authoring and both UI Map guides, and each filter is scoped to other choices.
- F3: the guides say to read every diagnostic, `note:` lines included (product specs authoring's pre-gate pass, both spec promotion readiness screens, `design-specs.md` § Verification Checks). The tool's usage text drops "settled when that file is next touched". `spec-file-shape.md` is left as it is: its `validate` row describes the tool's output accurately, and the guides now say what to do with a note (log only for that part).
- A1: both spec promotion Purposes drop the "start a package against the base" clause.
- Review-driven additions are paid for in the same guide: product specs authoring (drops "the tool's"), UI Map architecture ("only if **both**"), UI Map implementation ("is clear", "needs no discussion first").

Measured with `wc -c` on a temporary copy (before → proposal as written → settled):

| File | Before | Proposal | Settled |
|---|---:|---:|---:|
| `Guides/Core/process-flow.md` | 21,524 | 22,192 | 22,334 |
| `Guides/Core/change-requests.md` | 4,219 | 4,142 | 4,142 |
| `Guides/ProductSpecs/product-specs-authoring.md` | 18,920 | 19,040 | 19,040 |
| `Guides/ProductSpecs/product-specs-promotion.md` | 15,619 | 15,563 | 15,570 |
| `Guides/ProductSpecs/product-specs-catalog.md` | 10,459 | 10,305 | 10,305 |
| `Guides/DesignSpecs/design-specs.md` | 15,099 | 14,751 | 14,798 |
| `Guides/DesignSpecs/design-specs-authoring.md` | 16,078 | 16,206 | 16,217 |
| `Guides/DesignSpecs/design-specs-promotion.md` | 11,941 | 11,915 | 11,913 |
| Design specs set (with `design-specs-artifacts.md`, 4,664) | 47,782 | 47,536 | 47,592 |
| `Guides/Design/design-authoring.md` | 18,857 | 19,053 | 19,053 |
| `Guides/Design/design-promotion.md` | 13,347 | 13,545 | 13,545 |
| `Guides/DevSpecs/dev-specs-authoring.md` | 15,122 | 15,318 | 15,239 |
| Dev specs pair (with `dev-specs-implementation.md`, 16,568) | 31,690 | 31,886 | 31,807 |
| `Guides/UIMap/ui-map-architecture.md` | 37,047 | 37,244 | 37,244 |
| `Guides/UIMap/ui-map-implementation.md` | 52,535 | 52,731 | 52,731 |
| `internal/maintenance/gated-workflows.md` (no cap) | 15,082 | 15,426 | 15,479 |
| `internal/maintenance/guide-authoring.md` (no cap) | 11,695 | 11,964 | 11,948 |

Process-flow's settled text is 142 bytes over the proposal: the definition by property replaces the proposal's shorter selection wording. `ui-map-implementation.md` stood 65 bytes over its recorded cap (52,470) before this pass. Caps: approved by the supervisor 2026-11-26 and recorded in the design spec; process-flow capped at 22,000 and tightened to 21,942 (the Why under Gate persistence, a repeated first-planned-gate sentence, three explanations under Structured discussion items, two blank lines; no rule or example removed).


## Applied (2026-11-26)

Clusters, each followed by its self-check (adjacent contradiction, stale old-behavior text, rule moved from its point of use, rule weakened):

1. House style: `process-flow.md` (both sentences, the definition by property, tightening to the 22,000 cap), `gated-workflows.md` (two bullets), `guide-authoring.md` (one scan bullet). Self-check: clean; the fragment "With a Discussion section, the form in…" was rewritten as a full sentence.
2. Discussion form: product specs, design specs, design and dev specs authoring, both UI Map guides. Self-check found one more filter of F2's kind in UI Map architecture's Drafting ("seeding Discussion only for the choices that meet the bar above"), reworded to "only as the rules above say".
3. Stop form and old-rule deletions: both spec promotion guides, design promotion, `product-specs-catalog.md`, `design-specs.md`, `change-requests.md`, the tool's usage text. Self-check found the old rule in two skill descriptions (`Templates/skills/skai-design-specs-promotion/SKILL.md`, `Templates/skills/skai-product-specs-promotion/SKILL.md`: "a defect in the base starts a package against it"); the clause is removed from both (A1's class).

### Workflow model before editing

- The six Discussion guides: draft, raise items in the package's Discussion, end each response with the blocked Discussion gate while non-gap items are open, then the planned gate. The artifact is the package's Discussion and Decision Log; the markers are the `D` items, cleared by the supervisor's decision on each. Blockers: open items, and the standard blocked line for anything unexpected. Walked before editing: a normal run, a missing tool (standard blocked line), an unclear product intent (an item), `auto` (never passes the blocked Discussion gate).
- The three promotion guides: readiness screen, checks with evidence, write, supervisor review, archive. The artifact is the package's checks section. Blockers: a readiness or check failure returns the package to authoring; collisions and unreachable references take the standard blocked line. Walked: a normal run, an unreachable reference, a wording question, `auto` (never passes a blocked gate).

### Simulation after editing

| Case | Result |
|---|---|
| Normal, authoring: sources agree | Unchanged: items resolved, then the planned Discussion gate. |
| Blocked, authoring: code and design disagree mid-draft | An item with what was found and a recommendation; drafting continues; the response ends `⏳ GATE: Blocked: <N> open items in Discussion. …` in the guide's own wording. The supervisor's decision checks the item and adds its Decision line. |
| Blocked, promotion: `validate` prints a `note:` on an untouched base file | The agent reads the note, picks no side, and ends `⏳ GATE: Blocked: <reason>. Resolve and say "next" to continue.` The supervisor says how to proceed; "next" resumes at readiness. |
| `auto` | Passes planned gates only; the Discussion gate and the promotion blocked gate both hold. The pre-gate pass still runs under `auto`. |

No issues found in simulation, for each of the nine guides. No gate line, marker or artifact changed.

### Sanity scan

- `Managed-Updated-At` earlier than the edit: 0 occurrences (each edited managed file reads 2026-11-26; the two skill templates and the maintainer references carry no header).
- Conflict sentence: one copy of the Discussion form in each of the six Discussion guides, one copy of the stop form in each of the three promotion guides, both in process-flow, none elsewhere (`grep -c "Do not pick a side"`).
- Gap pointer sentence still in all six Discussion guides (`grep known-gaps.md`): 6 of 6.
- "human" or "checkpoint" in added lines: 0 occurrences (`git diff -U0`, added lines).
- Gate lines added or changed: 0 (design promotion's blocked line is unchanged within its edited paragraph).
- Leftover old rule ("against the base", "never blocks", "against it", "next touched") in Guides, Policies, Templates, internal, Install, README, Bin: 0 occurrences teaching the old rule after the two skill descriptions were fixed.
- Tool claim: `validate` prints an untouched-base diagnostic with a `note:` prefix and leaves the exit status alone (`Bin/spec-tool.py`, usage text and `i.note`). The spec tool test passes (147 tests, 8 skipped).

### Sizes after applying (`wc -c`)

`process-flow.md` 21,959 (cap 22,000) · `change-requests.md` 4,142 (4,150) · `product-specs-authoring.md` 19,040 (19,040) · `product-specs-promotion.md` 15,570 (15,580) · `product-specs-catalog.md` 10,305 (10,310) · `design-specs.md` 14,798 (14,800) · design specs set 47,592 (47,600) · `design-authoring.md` 19,053 (19,060) · `design-promotion.md` 13,545 (13,550) · dev specs pair 31,807 (31,810) · `ui-map-architecture.md` 37,227 (37,250) · `ui-map-implementation.md` 52,731 (52,740) · `gated-workflows.md` 15,479 · `guide-authoring.md` 11,948.


## Round 2 (2026-11-26, applied text, Codex 6.1 Sol at high effort) — series A

Report: `skai/working-docs/skai-plan/reviews-120/r2-out.md` (host repository, not committed). Verdict: the rule is installed, with one verbatim sentence in each of the nine guides, but text around it still assumes a failure is repaired or tolerated.

| Defect | Triage | Standard / owner | Fix | Must not change |
|---|---|---|---|---|
| R2-1 (F1, F2, appendix A1): text near the sentence still tells the agent to repair, return or pass over a failure without regard to whether the task changed the content: the pre-gate "Fix the artifact" lines in product specs and design specs authoring; the return-to-authoring bullets and readiness paragraphs in the three promotion guides; the product specs promotion example that carries "1 note outside it" through to a successful write; two README summaries | accept, except design authoring's two "Fix each…" lines (logged) | What changes in the guides: one route; old statements deleted | Narrow the repair lines to changed content; open the three return-to-authoring bullets with "Except for conflicts above"; point both readiness paragraphs to *Gates*; the example reports 0 diagnostics; delete the two README clauses | Package defects still return to authoring with their own gate line; requested edits, pending outcomes and open request parts keep their routes; the example still shows a `C4` failure |
| R2-2 (F3): in UI Map implementation the sentence can be read to cover every difference between the code and the target map, which is the work itself | accept | Review question 5 (the difference the workflow exists to make) | The paragraph's opening sentence sends ordinary deviations to *Finding disposition*; the standard sentence follows unchanged | A real conflict between the map and another input still earns an item |
| R2-3 (F4): the house style says "beside" the rule for what earns an item; the guides follow a stronger rule (before any filter, the filter covers other choices) that no reference states and the scan cannot check | accept | What changes in the guides (filters) · process-flow owns placement | State the placement in process-flow and `gated-workflows.md`; the scan checks a filter that shuts out the sentence's cases | The definition by property; one copy per guide; the stop form's placement |

R2-1 overturns round 1's F4, which was logged with the reasoning that the return to authoring is a blocked gate the supervisor reads. On its second sighting the reasoning does not hold: that gate's line says the agent is reopening the package to fix it, which picks a side. Design authoring's two lines are logged: its structure and package checks run on drawings the task made, and the line that follows already sends a disagreement between inputs and a drawing to Discussion.

**Score**

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| r2 | 8.75 | 3 | 0 | 3 | 0 | 0 |

> F1+F2 one defect (the reviewer's root cause), heaviest F2, so the row is divergent · off-normal · verified = 3.75 · F3 divergent · normal · speculative = 2.5 · F4 divergent · normal · speculative = 2.5 · appendix A1 (README) is outside the binding target, routed to its owner and fixed there with R2-1, not counted

Two of the three rows (R2-2, R2-3) come from round 1's own repairs, so the pass moves to the structured tier.

### Invariants

- **P1 One route.** Within a guide, every instruction that applies to a conflict between sources, or to a failing check on content the task did not change, leads where the guide's conflict sentence leads.
- **P2 Nothing teaches the old rule.** No rule, example, summary or description tells the agent to repair, return, pass over or tolerate such a conflict on its own.
- **P3 The sentence comes first.** Where a guide filters what earns a Discussion item, the sentence precedes the filter and the filter covers other choices.
- **P4 The work itself is not a conflict.** The sentence does not capture a failing check on the task's own work or the difference the workflow exists to make.
- **P5 The house style is complete.** Whatever the guides must do with the sentence (which guides, which form, where, in what order) is stated in process-flow, and the maintainer references and the scan follow it.

R2-1 violates P1 and P2. R2-2 violates P4. R2-3 violates P5 (and leaves P3 unenforced for future guides).

### Ownership

| Content | Owner | Derivative surfaces |
|---|---|---|
| The two sentences, which guides carry one, form and placement | `Guides/Core/process-flow.md` § Blocked gates, § Sub-bullet labels | `gated-workflows.md` (two bullets), `guide-authoring.md` (scan bullet), the nine guides' inlined copies, the design spec |
| What a guide does with a failure in content its task changed | Each guide's own checks | Its `## Gates` bullets, readiness paragraphs, examples; the README's workflow summaries; the skill descriptions |
| What `validate` prints and how it exits | `Bin/spec-tool.py` | `spec-file-shape.md`, the guides' "read every diagnostic" clauses, evidence examples |

Sync check for the inlined copies: `grep -c "Do not pick a side"` over `Guides/` (one per carrying guide, two in process-flow).

### Impact maps

- **R2-1 (P1, P2).** Dependents found by `grep -n -i "return to authoring\|returns to authoring\|returns the package\|Fix the artifact\|Fix each\|reopening the package"` over the nine guides, and by a sweep for the old rule's other wordings ("is the problem", "base defect", "defect in the base", "starts a package", "note outside", "readiness's 1 note") over Guides, Policies, Templates, internal, Install, README and Bin: the lines listed in the row, `design-authoring.md:244` (logged) and `design-promotion.md:19,56` (redesign and gap mirrors: other subjects, unchanged). Must not change: the gate lines themselves.
- **R2-2 (P4).** The class is a guide whose work is to make one thing conform to a source. Only UI Map implementation is one among the nine: the others produce a package from sources and change no source. Must not change: *Finding disposition*, the map as the target.
- **R2-3 (P5).** Owner first: process-flow § Sub-bullet labels; then `gated-workflows.md`'s conflicts bullet and the scan bullet. Dependents: the six Discussion guides already follow the order (round 1's F2).

### Round 2 repairs applied (2026-11-26)

One cluster per defect, owner first, then each dependent from the impact map re-checked. Self-check: clean; process-flow went 9 bytes over its cap with R2-3's first wording and was reworded to fit.

Checks after: sizes by `wc -c` — `process-flow.md` 21,989 (22,000) · `product-specs-authoring.md` 19,026 (19,040) · `product-specs-promotion.md` 15,535 (15,580) · `design-specs-authoring.md` 16,216 · `design-specs-promotion.md` 11,916 · design specs set 47,594 (47,600) · `design-promotion.md` 13,540 (13,550) · `ui-map-implementation.md` 52,720 (52,740) · `gated-workflows.md` 15,529 · `guide-authoring.md` 11,992 · `README.md` 60,766 (no cap); the others unchanged. Sentence copies: one per carrying guide, two in process-flow. Old-rule sweep (the impact map's patterns): 0 occurrences. Spec tool test: passes. No gate line changed; the simulations above hold, and the promotion blocked case now has one route (P1).

## Round 3 (2026-11-26, applied text, Codex 6.1 Sol at high effort) — series A

Report: `skai/working-docs/skai-plan/reviews-120/r3-out.md`. Verdict: all nine guides carry the right form once and the main routes work; two residual defects reported.

| Defect | Triage | Standard / owner | Fix | Must not change |
|---|---|---|---|---|
| R3-1 (F1): UI Map architecture restates its item filter in two later places without "other" (Route kind; the pre-gate check under Provisional preview), so a conflict below the materiality bar can be settled without an item. P3 violated | accept for UI Map architecture; the design authoring part is rejected | What changes in the guides (filters) | Both restatements become a pointer to the Discussion rules above | Choices without a conflict keep the unforced-and-material bar and the conventional default |
| R3-2 (F2): two README promotion summaries say a failing check returns the package to authoring, without the conflict exception | log only | — | None | — |

R3-1 is round 1's F2 again in two places the first repair missed: the search that found line 192 ("bar above") also printed both, and only one was fixed. Rejected part: design authoring's "Design iteration (layout, spacing, copy, the look) … need no new item". Iteration is the agent's and the supervisor's work on the drawings, not a disagreement between sources, and "Other design iteration" would say a conflict is a kind of iteration. R3-2 rationale: the README summaries are for a person choosing a skill and state the common route; the agent running promotion reads the guide, which carries the exception. The summaries no longer state the deleted rule (round 2's A1).

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| r2 | 8.75 | 3 | 0 | 3 | 0 | 0 |
| r3 | 2.5 | 1 | 0 | 1 | 0 | 1 |

> F1 divergent · normal · speculative = 2.5 (its design authoring part rejected within the row) · F2 logged, noise

The one live row is again a miss in an earlier repair of this pass; the structured tier stays on.

**Impact map, R3-1 (P3).** Owner: UI Map architecture's "When a choice becomes a discussion item". Dependents, by `grep -n -i "discussion item only\|item only when\|only when the choice\|raise.\{0,40\}only\|no discussion item\|need no new item\|needs no item\|bar above\|that bar"` over the six Discussion guides: `ui-map-architecture.md` Route kind and Provisional preview (fixed); line 182 "another choice that meets that bar" (about splitting items, unchanged); `design-authoring.md:153` (rejected, above) and `:212` (a case an app-wide design covers: another subject); `product-specs-authoring.md:169` (promotion findings returned to authoring, which conflicts no longer are); `dev-specs-authoring.md:179` (already "by the rules above"). The search now returns a consistent set.

Applied; `ui-map-architecture.md` 36,990 bytes (cap 37,250). Other sizes unchanged. One copy of the sentence per carrying guide.

## Round 4 (2026-11-26, applied text, Codex 6.1 Sol at high effort) — series A

Report: `skai/working-docs/skai-plan/reviews-120/r4-out.md`. No in-scope defects, no recommended edits; tool claims verified against `Bin/spec-tool.py`; all eight walks coherent. A fresh round over the current text with nothing to apply: the stop rule is met.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| r2 | 8.75 | 3 | 0 | 3 | 0 | 0 |
| r3 | 2.5 | 1 | 0 | 1 | 0 | 1 |
| r4 | 0 | 0 | 0 | 0 | 0 | 0 |

> no findings

## Closure

| Finding | State | Evidence |
|---|---|---|
| r1 F1 (guides picked by a loose test) | closed | process-flow § Blocked gates defines the guides by property; r4 walk 8 |
| r1 F2 (filters shut out the sentence) | closed | The sentence precedes each filter in four guides; UI Map architecture's two restatements fixed in r3; r4 walks 3, 4 |
| r1 F3 (`validate` notes read as a pass) | closed | Four guides say to read every diagnostic, `note:` lines included; r4 verified the tool's behavior. `spec-file-shape.md` part logged: its row describes the tool's output accurately |
| r1 F4 / r2 F1 (repair and return instructions) | closed | "Except for conflicts above" in three promotion guides; "Fix failures in changed content" in two authoring guides; r4 walks 2, 6. Design authoring's two lines logged (checks on the task's own drawings) |
| r1 A1, r2 A1 (leftover copies of the old rule) | closed | Old-rule sweep returns 0 occurrences across Guides, Policies, Templates, internal, Install, README and Bin |
| r1 A2 (dev specs implementation) | deferred | Supervisor: left out until skai#147; note on the ticket |
| r2 F2 (example carries a note through) | closed | Both evidence lines report 0 diagnostics |
| r2 F3 (code-to-map differences) | closed | Discussion opens with the pointer to *Finding disposition*; r4 walk 5 |
| r2 F4 (placement not in the house style) | closed | process-flow § Sub-bullet labels, `gated-workflows.md`, the scan bullet; r4 walk 8 |
| r3 F1 (restated filters) | closed for UI Map architecture; rejected for design authoring | r4 walk 4. Rejected part: design iteration is not a conflict between sources |
| r3 F2 (README summaries) | logged | Summaries for a person state the common route; the guides carry the exception |

Net size, before → after (`wc -c`): `process-flow.md` 21,524 → 21,989 · `change-requests.md` 4,219 → 4,142 · `product-specs-authoring.md` 18,920 → 19,026 · `product-specs-promotion.md` 15,619 → 15,535 · `product-specs-catalog.md` 10,459 → 10,305 · `design-specs.md` 15,099 → 14,798 · `design-specs-authoring.md` 16,078 → 16,216 · `design-specs-promotion.md` 11,941 → 11,916 · `design-authoring.md` 18,857 → 19,053 · `design-promotion.md` 13,347 → 13,540 · `dev-specs-authoring.md` 15,122 → 15,239 · `ui-map-architecture.md` 37,047 → 36,990 · `ui-map-implementation.md` 52,535 → 52,720 · `gated-workflows.md` 15,082 → 15,529 · `guide-authoring.md` 11,695 → 11,992. All within the caps in the design spec.

