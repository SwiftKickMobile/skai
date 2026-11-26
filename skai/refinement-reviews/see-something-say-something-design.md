# See something, say something — design

## Purpose and authority

This standard records the supervisor's requested change for skai#120, as narrowed on 2026-11-26. It is a maintainer review input, not a runtime dependency or a new workflow. The wording choices in the edited guides are subject to review; this document does not certify them.

## The rule

An agent working a skai workflow never settles these two things itself. The supervisor decides.

- **A conflict.** Two sources disagree on something the work depends on. A source is anything the agent reads: specs, designs, engineering documents, code, tests, tool output, the running product, the supervisor's instructions.
- **A conflict that was already there.** A check fails on something the work builds on and this task did not change. The agent knows only that the check and the content disagree, not which of them is wrong, so this is a conflict too.

The agent says what it found and what it recommends. It does not pick a side and carry on, and it does not leave a note the supervisor is not asked to answer.

## Two routes

How the problem reaches the supervisor depends on the workflow:

- **A workflow with a Discussion** raises it as a Discussion item with a recommendation. Drafting continues, and the supervisor rules at the Discussion gate, which stays blocked while the item is open. The Discussion exists so the supervisor answers decisions together, so this route is not an immediate stop.
- **A workflow without a Discussion** stops at a blocked gate and says what it found.

A guide's own blocked gate for inputs too contradictory or incomplete to draft from stays.

## Leaf guides and the supervisor

The supervisor is a role: a person, or an agent given that authority. The guides this change touches are leaf workflows. They hand the decision up and say nothing about how it is answered. Whether the supervisor decides at once, records a gap, escalates, or queues the matter for a person belongs to whatever instructs the supervisor. That keeps the leaf rule unconditional, and leaves stopping or carrying on to the design of the layer above.

## The two standard sentences

House style: owned by `Guides/Core/process-flow.md`, carried by the maintainer references, and inlined verbatim in each guide that needs one.

Stop form (wording approved by the supervisor, 2026-11-26):

> Sources that conflict on something the work depends on are a blocker, as is a failing check on something this task did not change. Do not pick a side; STOP at a blocked gate, saying what you found.

Discussion form:

> Sources that conflict on something the work depends on earn a Discussion item, as does a failing check on something this task did not change. Do not pick a side; say what you found and recommend.

Both use general words (sources, the work, a check) and name no kind of document.

## Which guides

A guide carries a conflict sentence when its work builds on more than one source and its job is not to decide between them (supervisor, 2026-11-26). With a Discussion section it carries the Discussion form; otherwise the stop form. The house-style reference states this property and names no guides: a style that is properly defined does not need a list of the guides it applies to. Today the property picks out these guides:

| Guide | Form |
|---|---|
| `Guides/ProductSpecs/product-specs-authoring.md` | Discussion |
| `Guides/DesignSpecs/design-specs-authoring.md` | Discussion |
| `Guides/Design/design-authoring.md` | Discussion |
| `Guides/DevSpecs/dev-specs-authoring.md` | Discussion |
| `Guides/UIMap/ui-map-architecture.md` | Discussion |
| `Guides/UIMap/ui-map-implementation.md` | Discussion |
| `Guides/ProductSpecs/product-specs-promotion.md` | Stop |
| `Guides/DesignSpecs/design-specs-promotion.md` | Stop |
| `Guides/Design/design-promotion.md` | Stop |

No other guide carries a sentence: the unit test guides and the debugging guides (deciding which side is wrong is their job, under their own evidence rules), and Configure SKAI, Update Installation, Ticket filing and Dev retro (they do not work from several sources).

## What changes in the guides

- Each of the nine guides carries its form once, at the point of use: the stop form beside the unexpected-blocker sentence in `## Gates`, the Discussion form beside the rule for what earns a Discussion item.
- Local wording that says the same thing is replaced by the sentence, so there is one phrasing. Instructions specific to a guide stay: how to establish the intended contract, bringing one item rather than one per instance, a workflow's own blocked gates.
- The guides used to tell the agent to pass over a conflict already in unchanged content and to start a package against the base by itself. Those statements are deleted, not reworded: the standard sentences cover the case, and one guide then has one route (supervisor, 2026-11-26). They are in both spec promotion guides, `Guides/ProductSpecs/product-specs-catalog.md`, `Guides/DesignSpecs/design-specs.md`, design specs authoring's audit step and `Guides/Core/change-requests.md` rule 3; those passages are part of the review target.
- Where a guide has a filter for what earns a Discussion item ("only when…"), the sentence comes before it and the filter covers other choices.
- The spec tool's `validate` prints a diagnostic on an untouched base file as a `note:` and does not fail. That is a failing check on something the task did not change, so the guides that run `validate` say to read every diagnostic, `note:` lines included. The tool's behavior does not change.
- No guide says how such a conflict is resolved. A separate fix, when the supervisor asks for one, is an ordinary new change package.
- Dev specs implementation is left out of this change (supervisor, 2026-11-26). The stop form would contradict its hand-off of design problems to Dev Specs Authoring, which skai#147 replaces with a Discussion section; it takes the Discussion form then. A note is on skai#147.

## Decided against

- **No policy.** A policy for this was drafted and dropped (supervisor, 2026-11-26): every observed case arose inside a workflow, the route differs by workflow, and an always-loaded rule risked stopping ordinary coding sessions.
- **No reference to a policy from a guide.**
- **Ambiguity, missing references and invalid data in general are out.** `Policies/universal-stop-conditions.md` already covers ambiguity that needs product intent and required artifacts that are unavailable. A reference left in a document on purpose, to a file that was never promoted, must not stop work.
- **A failing check on the task's own work is out.** Fixing it is the work.
- **No gate mechanics in policies.** Policies keep their plain "STOP and ask" wording.

## Constraints

- No new gate, Discussion kind, sub-bullet label, artifact field or checklist.
- Size: the supervisor authorized raising each affected cap by what the text above costs as written (2026-11-26). Anything a review adds beyond that is paid for by trims in the same guide.
- **Caps (supervisor, 2026-11-26, after round 1's triage; whole-file bytes by `wc -c`, settled size in brackets):** `process-flow.md` **22,000** (was 21,550; 21,524 before; the supervisor set it below the settled 22,334 so that explanatory wording is tightened to fit; 21,942 after tightening); `product-specs-authoring.md` **19,040** (was 18,920; 19,040); `design-authoring.md` **19,060** (was 18,900; 19,053); `design-promotion.md` **13,550** (was 13,350; 13,545); the dev specs pair **31,810** (was 31,700; 31,807); `ui-map-architecture.md` **37,250** (was 37,050; 37,244); `ui-map-implementation.md` **52,740** (was 52,470, which the guide already exceeded at 52,535; 52,731); `product-specs-promotion.md` **15,580** (was 15,620; 15,570); `product-specs-catalog.md` **10,310** (was 10,500; 10,305); the design specs set **47,600** (was 47,800; 47,592); `design-specs.md` **14,800** (was 15,100; 14,798); `change-requests.md` **4,150** (was 4,220; 4,142). `spec-file-shape.md` is unchanged. The two maintainer references have no cap.
- No commit, release cut or GitHub issue change is requested by the review.

## Review acceptance questions

1. Does each of the nine guides tell a fresh agent, at the point where it would meet a conflict, what to do with it, in the form that fits the workflow?
2. Is there one phrasing, with no leftover local wording that teaches something else?
3. Does any remaining text still let an agent pick a side, or pass over a conflict that was already there?
4. Does the Discussion route keep drafting uninterrupted?
5. Could either sentence stop work that should continue: a failing check on the task's own work, a conflict on something the work does not depend on, or the difference the workflow exists to make (a package and its base, a design and the code that implements it, a map and the code being brought to it)?
6. Is the added size proportionate?
