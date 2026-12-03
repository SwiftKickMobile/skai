# Artifacts contain no TODOs — design

## Purpose and authority

This standard records the supervisor's decisions for skai#119, made from 2026-11-27 to 2026-12-02. It is a maintainer review input, not a runtime dependency or a new workflow. The wording of the edits is subject to review; this document does not certify it.

## The problem

Every authoring artifact has a section called "Assumptions and TODOs". Nothing reads it, nothing checks a TODO off, and nothing stops promotion while one is open. The UI Map has TODOs of its own in the map file, and two artifacts have a Deferrals section that lists work not being done. All of these record owed work in a place nothing acts on.

TODOs are older than change requests: the section dates from Release 5, before change requests existed. Change management now carries every case a TODO was meant for.

## The decision

Artifacts contain no TODOs. Work owed to another artifact is authored directly or as a change request, and the supervisor always decides which.

| The change is owed to | What carries it |
| --- | --- |
| A document this work was built from | `change-requests.md` rule 8: the supervisor chooses a direct edit or a change request, and the work waits for promotion while that is pending. |
| A document built from this work, existing or still to be written | That document takes this one as an input. Its author reads the decisions recorded here (`recording-inputs.md`, skai#145), and a refresh finds later ones (skai#167). |
| This document, later | An open Discussion item, or a change request against it. |
| Something outside skai | The agent tells the supervisor. It can be written down elsewhere. |

A change request can consist of open Discussion items alone. That is how something known to be needed, and not yet answered, is held.

This change adds no rule. It removes the places where owed work was written down, and the rules above already exist in their own guides. A review that proposes a new rule, section or field to hold owed work is weighed against this.

## What the change must say

1. **The section is `## Assumptions`.** In every guide that names it, "Assumptions and TODOs" becomes "Assumptions". What the section holds is otherwise unchanged in each guide: what the work assumes, notes needing no decision, and whatever else that guide already puts there (a filed request's name, the no-mockups ruling).
2. **No guide tells an agent to write a TODO, or work owed to a later document, into an artifact.** Design authoring's completion step no longer lists "downstream work owed".
3. **Dev specs readiness reads assumptions only.** "No assumption or TODO blocks implementation planning" becomes "No assumption blocks implementation planning", in both dev specs guides.
4. **The UI Map format has no TODOs.** The top-level `todos:` list and the scene flag `todo` leave the schema, the renderer, the viewer and the UI Map guides. The concept is left over from manual UI Map processes: nothing is added to the map unless it is being built, and building never marks a scene as TODO.
5. **The UI Map architecture artifact has no `## Deferrals` section.** Every entry was "tracked by" a map TODO, so it has nothing left to point at. UI Map implementation no longer mentions it.
6. **The dev specs implementation artifact has no `## Deferrals` section** (supervisor, 2026-12-02). The section dates from when the dev specs guide ran from discovery to technical planning: planning discussions covered things that would not be done, and the agent wanted a place to write them down. Those were never obligations. A plan says what is being done. Every in-scope design obligation maps to a task; a handoff is a task with a Disposition, as before.
7. **Progress markers keep the word.** "A progress marker means TODO or pending approval" stays as it is, everywhere it appears. A progress marker tracks progress through a task list and has a formal purpose and procedure (supervisor, 2026-11-30). The in-code `🟡` marker is a progress marker.
8. **The shared gaps guide says how the UI Map carries a gap.** `known-gaps.md` rule 3 said "UI Map and Figma mirrors per their guides". The UI Map has no mirror: its own gaps are Discussion items, and inherited gaps are footnotes in its change list, as `ui-map-architecture-artifacts.md` already says. The map file has no gap field and gets none (supervisor, 2026-12-02; skai#82 closed as obsolete).

## Existing projects

- **Documents written earlier are left as they are**, in open changes and archived ones. The guides carry no migration rule (supervisor, 2026-12-02; this replaces a 2026-11-27 decision to ask about each TODO line).
- **A host's maps lose `todos:` and `todo` at the update, silently** (supervisor, 2026-12-02): no question per entry and no deprecation notice. Existing deployments do not use them in any meaningful way. The release note carries the step; no guide mentions it.

## Out of this change

- Which rules belong in product specs and which in design specs. `Guides/DesignSpecs/design-specs.md` § What Belongs Here already draws that line (supervisor, 2026-12-02).
- Reading the decisions an input records (skai#145, done) and refreshing an artifact's inputs (skai#167).
- A `gap` field in the map file (skai#82, closed).

## Details chosen in drafting

The supervisor decided the points above. These details were chosen by the refiner to make them concrete, and a review may improve them:

- In the artifact skeletons, the renamed line keeps its column alignment.
- Dev specs implementation: the paragraph that defined `## Deferrals` is removed whole. Its sentence "Later deferrals change scope and block for renewed plan approval" is covered by the rule that follows it, that a change to scope is proposed at the implementation-plan gate. Its sentence "Keep handoffs as tasks with a Disposition" is covered by the task format.
- UI Map architecture: where the guide listed "assumptions, TODOs, or non-blocking notes", it lists the other two. The example of an identifier not to quote to the supervisor is `primary_parent` alone.
- The map guide's and the demo's example notes describe the architecture. Three of them described unfinished work ("iOS implementation missing", "Subfolder support planned for v2", "Onboarding flow not yet built") and are replaced, so that no example shows owed work written into a map (round 1 F1; the first draft kept them). The demo map's Mermaid block is regenerated by the renderer.
- The map guide counts three annotation types where it counted four (round 1 F2).
- The README's design authoring summary no longer says the agent "names what the package owes downstream" (round 1 A1).
- Two UI Map placeholder guides label a part of the guide that is not written yet "TODO (deferred)". The label becomes "Not built yet". These are notes about the guide, not about an artifact, and are reworded so that no guide text uses the word outside progress markers.
- The renderer and the schema refuse a map that still has `todos:` or `todo`, as they refuse any unknown field. The update removes them first.
- The viewer's TODO look (a scene's border, the word in the side panel, a row in the help dialog) is removed from the current viewer version in place. A page already rendered from a map with a TODO scene loses that look; no new viewer version is made for it. This is an exception to the versioning rule in `internal/maintain-skai.md`, approved by the supervisor (2026-12-02, after round 1): a new version would mean two more files kept for a feature nobody uses.
- Test fixtures that model an authoring artifact use the new heading.

## Where the rules live

No new home. Each edit is in the guide that owned the old text:

- The section name: product specs authoring and promotion, design specs authoring and promotion, design authoring and promotion, dev specs authoring, UI Map architecture.
- Readiness: both dev specs guides.
- Deferrals: UI Map architecture, UI Map implementation, dev specs implementation.
- The map format: `ui-map-guide.md`, `ui-map-demo.md`, `Bin/ui-map.schema.json`, `Bin/ui-map-render.py`, `Bin/ui-map-viewer.v2.js` and `.css`.
- Gaps in the UI Map: `known-gaps.md` rule 3.
- `README.md`: the UI Map architecture phase description.

## Caps

**Caps (supervisor, 2026-12-02, after round 1's triage; whole-file bytes by `wc -c`; each is the settled size rounded up to the next 10, in place of the cap the guide had):** `product-specs-authoring.md` **19,010** (was 19,040; settled 19,006); `product-specs-promotion.md` **15,530** (was 15,580; 15,525); the design specs set **47,650** (was 47,660; 47,642); `design-authoring.md` **19,000** (was 19,060; 18,995); `design-promotion.md` **13,520** (was 13,550; 13,520); the dev specs pair **31,400** (was 31,810; 31,396); `ui-map-architecture.md` **36,010** (was 37,250; 36,009); `ui-map-implementation.md` **52,480** (was 52,740; 52,477); `ui-map-guide.md` **16,770** (was 17,850; 16,763); `ui-map-swiftui-placeholders.md` **15,070** (was 15,080; 15,070); `ui-map-compose-placeholders.md` **16,360** (was 16,380; 16,356); `known-gaps.md` **3,350** holds (3,347). `ui-map-demo.md` has no cap.
