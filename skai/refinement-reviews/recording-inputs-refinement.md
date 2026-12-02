# Recording inputs — refinement working document

Pass for skai#145, started 2026-12-01. Design spec: `recording-inputs-design.md`. Reviews run on Codex 6.1 Sol at high effort (the supervisor's choice in the skai#120 pass, reused). Tier: lightweight.

## Round 1 (proposal, not scored)

Proposal: 15 edits (E1–E15), the new guide in full as E1. A first run was stopped after five minutes because the supervisor chose a table for `## Inputs` while it ran; the round was rerun on the table form.

Verdict: not ready as drafted. The three-column table, the per-row commit and the command for it are sound. E5, E9, E13, E14 and E15 endorsed; E1–E4, E6–E8 and E10–E12 amended.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 In six guides the pointer sentence sits after the instruction to read inputs, though it says to read the guide first | accept | Where the rules live · E2–E4, E6–E8, E10–E12 | Move the one sentence before each guide's first instruction to read inputs. The house style and the sanity scan state that placement | Exactly one sentence per guide; each guide's own list of which inputs it needs; E9's place |
| F2 Saving a snapshot writes outside what four guides allow ("Edit only the package and drafts", "writes only its authoring artifact") | accept | External inputs · product specs authoring l.16, design specs authoring l.14, design authoring l.16, dev specs authoring l.276 | Each write-boundary sentence also names input snapshots | Canon, sibling artifacts and other project documents stay read-only |
| F3 "A source outside the repository" also fits a shared spec repository or a submodule, which are ordinary inputs | accept | What an input is · E1 rule 5 | Rule 5 opens: a source not held in any repository the project works in | A submodule or sibling-repository input keeps its own path and commit |
| F4 A snapshot's name depends on which URL arrived first (`/a/b` against `/a_b`); the hash ignores a fragment and the `Source:` line does not; the image name can use the stem before the suffix; "save over it" is unconditional | supervisor decision for the collision; the rest accepted | External inputs, Details chosen in drafting · E1 rule 5 | Accepted: name and `Source:` use the URL without its fragment; the folder is the lowercase host; images use the file's final stem. The collision rule awaits the supervisor (below) | The domain folder, the readable path, the short hash, the real URL at the top, no query in the name |
| F5 "Text as fetched" does not say which rendering: two agents can save different text for one unchanged source | supervisor decision | External inputs · E1 rule 5 | See below | No summaries, no source version, no refresh procedure |
| F6 A saved image is a separate file, so the row for the snapshot does not record it; image numbers are undefined | accept | External inputs · E1 rules 1 and 5 | Each saved image gets its own row, and is numbered by its position among all the source's images | The agent chooses which images matter; other images stay as the text has them |
| F7 E1 says nothing labels supervisor input, but four change-item formats have a `Supervisor input` source (design authoring l.261, product specs artifacts l.62, UI Map architecture artifacts l.49, design system changes l.46) | accept the problem, reject the fix; supervisor decision | What an input is · E1 rule 6 | See below | The four formats, settled in their own passes |
| F8 Two unrelated handed-over files with one name map to one file | log only | External inputs · E1 rule 5 | none | — |

F7's Goal point (rule 6 does not repeat "one or two sentences"): log only. Each workflow's skeleton bounds its Goal, and rule 6 names Goal as one of four places, not as where supervisor input goes.

F8 rationale: first sighting, a rare path, and a newer file handed over under the same name is the common case, which the overwrite serves. The reviewer recommends no rule.

Open tension the reviewer noted, logged: two artifacts can rely on different images of one page, so the second one's image link changes the shared snapshot.

### Supervisor decisions

1. **F4, name collisions.** Two different URLs on one domain can flatten to one name. The draft appended the hash "when the file holds a different URL", which makes a name depend on arrival order. Options: always append the hash, which is one rule with no conditions and no collisions, but departs from the ruling that the hash is used only for a query or a cut path; or keep that ruling, drop the draft's clause, and stop for the supervisor when a file already holds a different URL. Recommendation: always append. **Ruling (supervisor, 2026-12-01): always append the hash of the full URL; `/` still maps to `_` for the readable part.** **Ruling (supervisor, 2026-12-01): the naming is done by a tool; an agent does not perform a deterministic task by hand.**
2. **F5, how a snapshot was fetched.** Options: a second header line naming the tool or method, reused on every later fetch; or nothing, accepting diffs that are not changes when two agents fetch differently. Recommendation: the header line. **Ruling (supervisor, 2026-12-01): add the line, since it reduces diffs that are not changes.**
3. **F7, the supervisor-input label.** The design spec records "nothing labels it as supervisor input" as decided, and the guides contradict it. Options: drop that statement, so the rule is only that supervisor input has no row under `## Inputs`; or remove the `Supervisor input` source from the four formats. Recommendation: drop the statement. **Ruling (supervisor, 2026-12-01): drop it.**

## Settled shape (2026-12-01, after the supervisor's rulings)

- F1: the sentence sits before each guide's first instruction to read inputs: before the numbered list of Initiation in product specs and design specs authoring, before "On the signal:" in design authoring, first in dev specs authoring's reading paragraph, first under dev specs implementation's § Inputs and initiation, first under UI Map implementation's `## Inputs`. UI Map architecture keeps E9's place. The house style and the sanity scan state "once, before its first instruction to read those inputs".
- F2: the four write-boundary sentences also name input snapshots.
- F3: rule 5 opens "a source held in no repository the project works in".
- F4, F5 and the supervisor's ruling that a deterministic task is a tool's: `Bin/input-path.py` prints a snapshot's path for a URL. The hash is always appended; scheme and host are lowercased; the fragment is dropped. The snapshot's second line is `Fetched with:`. The tool reads the project config, so snapshots sit in the project's change packages folder, `skai/inputs/` beside `changes/` and `promoted/`. Its test, `internal/tests/tools/input-path/test.py`, passes (8 tests). The hash is plain SHA-1 of the URL, computed by the tool; `git hash-object` is no longer used.
- F6: each saved image gets a row of its own and is numbered by its position among all the source's images.
- F7: rule 6 is "What the supervisor tells you has no row"; the labelling statement is gone and the four change-item formats are untouched.
- Registration: the manifest gains the guide and the tool; the README gains an Inputs line in seven skills' lists; both release documents gain entries.

The settled edits are one script, `skai/working-docs/skai-plan/reviews-145/apply-145.py` in the host, run on a temporary copy to measure and on the checkout to apply.

A first cap table, built from the untightened shape, was withdrawn (supervisor, 2026-12-01): compress first, and raise a cap only where tightening cannot absorb the addition. skai#169 asks the refinement guide to say so.

### Compressed shape (2026-12-01)

- The new guide went from 3,902 to 3,520 bytes: tighter wording in every rule, the design-package example row removed (rule 3 states it), and the snapshot header example removed (rule 5 states it). No rule dropped.
- The standard sentence ends "read it before reading inputs", 6 bytes shorter.
- Each existing guide pays for its addition with wording-only trims in the same guide, found by one reader per guide and checked by the refiner: 13 in `process-flow.md`, 16 in product specs authoring, 17 in design specs authoring, 12 in design authoring, 9 in UI Map implementation, 17 across the dev specs pair. Each removes filler, a repeated article, or a clause the neighbouring sentence already states; none removes a rule, a condition or an example. They are the `TRIMS` table in `apply-145.py`.
- Trims proposed and not taken: dropping the label "bounded auto" from process-flow, which four guides still use; in design specs authoring, moving "by product name" between sections, turning "is not the author's to edit" into an implied prohibition, and dropping "reserve Discussion for supervisor input" from Purpose; un-linking a second mention of the artifacts guide in product specs authoring; two "genuinely" in UI Map implementation.

Measured with `wc -c` on a temporary copy, trims and edits applied:

| File | Before | After | Cap | Result |
|---|---:|---:|---:|---|
| `Guides/Core/recording-inputs.md` (new) | — | 3,520 | 3,520 (new) | fits |
| `Guides/Core/process-flow.md` | 21,989 | 21,974 | 22,000 | fits |
| `Guides/ProductSpecs/product-specs-authoring.md` | 19,026 | 19,036 | 19,040 | fits |
| `Guides/Design/design-authoring.md` | 19,053 | 19,051 | 19,060 | fits |
| `Guides/UIMap/ui-map-architecture.md` | 36,990 | 37,045 | 37,250 | fits |
| `Guides/UIMap/ui-map-implementation.md` | 52,720 | 52,720 | 52,740 | fits |
| Dev specs pair (authoring 15,222; implementation 16,575) | 31,807 | 31,797 | 31,810 | fits |
| Design specs set (authoring 16,280; three others unchanged) | 47,594 | 47,658 | 47,660 (was 47,600) | fits |

Design specs authoring's addition is 123 bytes and its wording-only trims reach 59. The set's other three guides were not searched, because this change does not touch them. Supervisor, 2026-12-01: the new guide's cap is 3,520 and the set's cap is raised to 47,660. Both are recorded in the design spec.

## Applied (2026-12-01)

`apply-145.py` run on the checkout after the caps were approved. Not committed.

Sizes by `wc -c`: `recording-inputs.md` 3,520 (cap 3,520) · `process-flow.md` 21,974 (22,000) · `product-specs-authoring.md` 19,036 (19,040) · `design-authoring.md` 19,051 (19,060) · `ui-map-architecture.md` 37,045 (37,250) · `ui-map-implementation.md` 52,720 (52,740) · dev specs pair 31,797 (31,810) · design specs set 47,658 (47,660).

Sanity scan, the checks that apply to this change:

- `Managed-Updated-At`: every edited managed file reads 2026-12-01 (script over `git status --short`; the three maintainer references, README and release documents have no managed header).
- Inputs pointer sentence: verbatim once in `process-flow.md` § Recording inputs and once in each of the seven guides (script counting the sentence per file under `Guides/`). No other guide carries it. Other guides that mention `## Inputs`: the three promotion guides (decided: none), `dev-retro.md` (a guide heading, not an artifact section), `product-specs-baseline.md` and `ui-map-implementation-artifacts.md` (sub-guides of guides that carry it).
- Other standard sentences after the trims: every line containing `writing-style.md`, `known-gaps.md` or `Do not pick a side` compared with `HEAD`. One line differs, in product specs authoring, where a trim changed "your own authorized choices" to "your authorized choices" after the conflict sentence; the sentence itself is verbatim.
- `\bhuman`: 0 in the new guide and 0 in added lines (`git diff -U0`).
- Links: the new guide's three links are in its example and point at LumenNotes paths; README carries the Inputs line in seven skills' lists.
- Tool claims: the guide's command, working directory, printed path and `files/` folder match `Bin/input-path.py` (read against the code). `input-path` test 8 of 8; `spec-tool` test 147 run, 8 skipped, OK; the manifest parses.
- Gated-workflow and marker checks: not applicable, the new guide has no gates and no edit touches a gate, marker or Discussion rule.

## Round 2 (applied text)

Verdict: usable for ordinary repository inputs, not yet reliable for snapshots.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 Two URLs with one name and one 8-character hash share a path (the reviewer produced a pair), and rule 5 says to save over the file; the tool's docstring claims this cannot happen | accept the defect; the reviewer's fix (a longer hash, and a rule to check the file's `Source:` before saving) replaced | External inputs, Details chosen in drafting · `Bin/input-path.py` | The tool refuses a path whose file starts with another URL's `Source:` line, and its docstring says what the hash does and does not guarantee. No guide rule, no longer hash | The always-appended hash, 8 characters, no query in the name, a path that does not depend on arrival order |
| F2 The example's base row links only the authoring artifact, which does not cover the package's drafts; "linked as your workflow says" points at nothing | accept | The record · rules 1 and 4, the example | Rule 1: a base package is the first row, as its authoring artifact. Rule 4: a change package is a row for its authoring artifact and one for each other path in it you rely on. The example shows both rows | One link and one commit per row; base first; `spec-tool.py` unchanged |
| F3 "that `inputs/` folder" is never defined for a handed-over file, and the config can move it | accept; "shared and never archived" not added to the runtime guide | External inputs · rule 5 | The tool prints a handed-over file's path (`--file`); the guide gives that command | One shared folder; the accepted replacement of a same-named file |
| F4 The guide's `Source:` line drops only the fragment; the tool also trims and lowercases scheme and host | accept | Details chosen in drafting · rule 5, the tool | The tool prints the `Source:` line after the path; the guide says so and no longer describes the URL's form | Path case and query kept |
| F5 `Fetched with:` can be filled with a connector's name alone, which a later fetch cannot repeat | accept | External inputs · rule 5 | "the command or connector call that returned the text, arguments included" | No timestamps, no source version, no refresh rule |
| F6 The pointer sentence follows earlier instructions to load SKAI's own guides (content rules, formats, the writing style, a platform guide) | reject | Where the rules live · seven guides | none | — |
| F7 UI Map architecture still sends fully specified input, and a reopen's new input, to `## Inputs` as prose | accept | What changes in the guides · `ui-map-architecture.md` § Discussion | "`## Inputs`," removed from the list of places; the reopen bullet reads "where they apply" | Fully specified input still drafts no Discussion item |
| F8 The tool drops an IPv6 host's brackets from the URL, and accepts `..` as a host, which puts the path outside `inputs/` | accept | Details chosen in drafting · `Bin/input-path.py` `canonical` | Brackets kept; the host folder's other characters become `-`; a host with no letter or digit is refused | Lowercased host, ports, refusal of credentials and other schemes |
| F9 A wording trim dropped "when all relevant evidence is current" from the rule against a blanket rerun | accept | Constraints (trims are wording only) · `dev-specs-implementation.md` § Completion | Condition restored; paid for with two filler words in the same guide | Selective rerun of invalidated checks |

F6 rationale: every guide opens with "Read this guide fully", so the sentence is read before any instruction is carried out; round 1 placed it at the first instruction to read the work's source material, which is the point of use; the guides loaded earlier are the workflow's own instructions. Moving it to the top of each guide would trade the point of use for nothing.

F1 rationale for replacing the fix: the chance is about one in four billion for each pair of same-named URLs on one host. A check done by the tool costs the operator nothing, where the reviewer's fix gave every snapshot save a rule to follow. The longer hash is not needed once a shared path can no longer be overwritten.

Open question the reviewer noted, accepted: the design spec said `spec-tool.py` finds a request's base under `## Inputs`. It finds a request's base from its folder, and uses `## Inputs` for a package outside a request folder. The design spec now says so.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |

> F1 irreversible · off-normal · verified = 15 · F2 divergent · normal · verified = 5 · F3 divergent · off-normal · speculative = 1.875 · F4 divergent · normal · verified = 5 · F5 divergent · normal · speculative = 2.5 · F6 rejected, noise · F7 divergent · normal · speculative = 2.5 · F8 divergent · off-normal · verified = 3.75 · F9 divergent · normal · speculative = 2.5

### Repairs after round 2

- Tool: `canonical` keeps IPv6 brackets and makes the host folder one plain component; `snapshot` prints the `Source:` line and refuses a path that holds another URL's snapshot; `--file` prints a handed-over file's path. Test extended to 12 cases, all passing.
- Guide: rules 1, 4 and 5 and the example as in the matrix. To stay under the cap: six wording trims ("what changed since", "What it provides:", "an area", "gets a row with", "give it a row", "save text or markdown") and a shorter example URL (`…/wiki?pageId=4411`), whose path the tool printed.
- `ui-map-architecture.md`: two edits. `dev-specs-implementation.md`: condition restored; "appropriate" and "already" removed elsewhere in the guide.
- The 84 trims were read again in full after F9; the riskier ones were read in context. No other lost condition found.
- Release note and design spec updated for the tool's new output.

Sizes by `wc -c` after the repairs: `recording-inputs.md` 3,519 (3,520) · `ui-map-architecture.md` 37,034 (37,250) · dev specs pair 31,805 (31,810) · others unchanged.

Checks: inputs sentence still verbatim once in each of the seven guides and `process-flow.md`; every mention of `input-path` (the guide, the release note, the manifest, the design spec) matches the tool's current behaviour; `input-path` test 12 of 12.

## Round 3 (applied text)

Verdict: usable by a fresh agent on the normal path; the guide changes and the trims hold. Two findings, both in the tool's mode for handed-over files, added after round 2.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 Different handed-over file names get one path: `Billing Rules.pdf` and `Billing-Rules.pdf`; `notes.pdf` and `notes.pdf.md` | accept the first pair, with another fix than the reviewer's; log the second | Details chosen in drafting · `Bin/input-path.py` `file_path` | When replacing characters changed the name, a short hash of the original name goes before its last extension | Plain link-safe names; text files saved as they are; a later file of the same name replaces the earlier |
| F2 A URL on a host named `files` and a handed-over file can share a path, and the guard covers only URL against URL | accept | Details chosen in drafting · `Bin/input-path.py` | URL mode prints an existing file's path only when its first line is this URL's `Source:` line; file mode refuses a path whose file starts with `Source:` | The same URL still reuses its file; 8-character hash; no guide rule |

F1, why not the reviewer's fix: it writes file names with `%20` in them, which a markdown link decodes to a space, so the link in the row would not resolve. Its `~.md` suffix for renderings separates `notes.pdf` from a file literally named `notes.pdf.md`; that pair is logged, since the second is taken for the text of the first.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |

> F1 irreversible · off-normal · verified = 15 · F2 irreversible · off-normal · verified = 15

Both rows are in tool code written as round 2's repair, on a path that needs a handed-over file and a second, colliding name. No guide text changed in this round's repair.

### Repairs after round 3

- Tool: `file_path` adds the hash when the name was changed and refuses a path that holds a URL's snapshot; `snapshot` refuses any existing file whose first line is not its `Source:` line. Test 13 of 13.
- Design spec, Details chosen in drafting, updated. Guide sizes unchanged.

## Round 4 (applied text)

Verdict: usable on the normal path; the guide, the seven placements, the maintainer checks and the trims endorsed. Two findings, both in the tool.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 Whitespace around a handed-over file's name is removed before naming, so ` notes.md` and `notes.md` get one path; the docstring does not say so | reject the behaviour change; accept the docstring gap | Details chosen in drafting · `Bin/input-path.py` docstring | The docstring says surrounding whitespace is removed | The trimming |
| F2 A URL ending in a bare `?` gets the path and `Source:` line of the URL without it; the docstring does not say so | reject the behaviour change; accept the docstring gap | Details chosen in drafting · `Bin/input-path.py` docstring | The docstring says a `?` that nothing follows is dropped, and that nothing else is treated as the same URL | The normalization |

Rationale: both pairs are one source spelled two ways, and giving each spelling its own snapshot is the worse outcome. Whitespace around an argument comes from typing it; the supervisor ruled the same for the URL. What was wrong is that the tool's documentation did not state either behaviour.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 0 | 2 | 0 |

> F1 the behaviour is rejected; the live part is the undocumented trimming, cosmetic · off-normal · verified = 1.5 · F2 likewise, cosmetic · off-normal · verified = 1.5. The reviewer stated both as divergent (3.75 each, 7.5) for the behaviour.

### Repairs after round 4

- Tool docstring: two sentences. Test: four assertions pinning the behaviours (13 of 13). Design spec, Details chosen in drafting, updated. No guide text changed.

## Round 5 (applied text)

Verdict: usable by a fresh agent on the documented paths. No guide finding for the third round running; the pointer placement, the table, base discovery and the trims endorsed. One finding, in the tool's documentation.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F01 The docstring sentence added after round 4, "Nothing else is treated as the same URL", is not true: Python's parser also merges a zero-padded port, an empty port and a tab inside the URL | accept the false claim; reject the behaviour change | Details chosen in drafting · `Bin/input-path.py` docstring | The sentence says what is kept as given and no longer claims the list is complete | The normalization; the 8-character hash; the guards |

Rationale: each pair the reviewer built is one source spelled two ways, so sharing a snapshot is the right outcome. The defect was an absolute claim in the repair for round 4, not the tool's behaviour.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 0 | 2 | 0 |
| 5 | 1.5 | 1 | 0 | 0 | 1 | 0 |

> F01 the behaviour is rejected; the live part is the docstring's false claim, cosmetic · off-normal · verified = 1.5. The reviewer stated it as divergent (3.75) for the behaviour.

### Repairs after round 5

- Tool docstring: one sentence reworded. Design spec, Details chosen in drafting, updated. No guide text and no tool behaviour changed. Test 13 of 13.

## Round 6 (applied text)

Verdict: usable from scratch; the rule, the tool, the seven pointers, the maintainer checks and the latest docstring wording endorsed. One finding, in the guide's example.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 The example's links point sideways to another change's package, a layout `change-requests.md` rule 1 does not have: a package that builds on another sits in a request folder under it. The example names no location, so its links cannot be checked | accept | The record · the example in `recording-inputs.md` | The example is captioned with a request's folder and its three links resolve from there | Base first as its authoring artifact; drafts on their own row; one commit per row |

Open question the reviewer noted and did not recommend reopening, logged: a file handed over under a name that already looks like a hashed one (`Billing-Rules_11787b22.pdf`) shares a path with `Billing Rules.pdf`.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 0 | 2 | 0 |
| 5 | 1.5 | 1 | 0 | 0 | 1 | 0 |
| 6 | 3.75 | 1 | 0 | 1 | 0 | 0 |

> F1 divergent · off-normal · verified = 3.75

### Repairs after round 6

- Guide: the example's caption and three links. To stay under the cap: link texts "base" and "Partner API", descriptions "Its changes and decisions" and "The formats the partner app opens", and rule 6's list written "a requirement, decision, constraint or line of Goal". 3,519 bytes (cap 3,520). Nothing else changed.
- Links checked by resolving each from the captioned folder: the base's authoring artifact, its drafts folder, and `skai/inputs/…`.

## Round 7 (applied text)

No findings. The reviewer checked the revised example's links and snapshot name against the tool, base detection against `spec-tool.py`, the collision guards, the seven placements and the trims, and recommends keeping the change as written. Its sizes match those recorded after round 6.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 0 | 2 | 0 |
| 5 | 1.5 | 1 | 0 | 0 | 1 | 0 |
| 6 | 3.75 | 1 | 0 | 1 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 |

> No rows. The round reviewed the text as it stands, with no repair after it.

## Closure (2026-12-01)

The pass ends by the stop rule's first case: round 7, a fresh round over the current text, left nothing to apply.

| Finding | State | Evidence |
|---|---|---|
| r1 F1 sentence after the read instruction | closed | Verbatim once in each of seven guides, at the first instruction to read source material; rounds 3 to 7 endorse the placements |
| r1 F2 write boundaries | closed | Four boundary sentences name input snapshots |
| r1 F3 "outside the repository" | closed | Rule 5 opens "held in no repository the project works in" |
| r1 F4 name depends on arrival order | closed | The tool always appends the hash; test `names_that_flatten_alike_stay_apart` |
| r1 F5 which rendering | closed | `Fetched with:` names the call and its arguments |
| r1 F6 images | closed | Rule 5: numbered by position among all the source's images, each with a row |
| r1 F7 supervisor-input label | closed by ruling | The statement is gone; the four formats are untouched |
| r1 F7 (Goal), r1 F8, r1 image tension | logged | Rationales in the findings log |
| r2 F1 shared snapshot path | closed | The tool refuses an existing file whose first line is not this URL's `Source:` line; test with the reviewer's pair |
| r2 F2 base row does not cover drafts | closed | Rules 1 and 4 and the example; round 6's example repair kept both rows |
| r2 F3 folder for a handed-over file | closed | `--file`; guide rule 5 gives the command; test |
| r2 F4 `Source:` value | closed | The tool prints the line; guide says so |
| r2 F5 `Fetched with:` not repeatable | closed | Rule 5 wording |
| r2 F6 sentence after loads of SKAI's own guides | rejected | Guides are read in full before they are followed; the sentence sits at the point of use |
| r2 F7 UI Map architecture prose | closed | Two edits; not raised again |
| r2 F8 IPv6 and `..` hosts | closed | `canonical` and `safe`; tests |
| r2 F9 dropped condition | closed | Restored; rounds 3 to 7 found no other changed trim |
| r3 F1 names differing in replaced characters | closed | Hash of the original name when it was changed; test |
| r3 F1 (part) `notes.pdf.md` | logged | Taken for the text of `notes.pdf` |
| r3 F2 URL against handed-over file | closed | Each mode refuses the other's file; test with both orders |
| r4 F1, F2 undocumented trimming and bare `?` | closed (docstring); behaviour change rejected | One source spelled two ways; docstring and tests state the behaviour |
| r5 F01 false "nothing else" claim | closed (docstring); behaviour change rejected | The sentence lists what is kept as given and claims no completeness; round 6 endorses it |
| r6 F1 example layout | closed | Captioned with a request's folder; round 7 resolved all three links |
| r6 open question, hashed-looking name | logged | Needs a file named with another file's hash |

Net size, `wc -c`: `recording-inputs.md` new at 3,519 (cap 3,520) · `process-flow.md` 21,989 → 21,974 · `product-specs-authoring.md` 19,026 → 19,036 · `design-authoring.md` 19,053 → 19,051 · `ui-map-architecture.md` 36,990 → 37,034 · `ui-map-implementation.md` 52,720 → 52,720 · dev specs pair 31,807 → 31,805 · design specs set 47,594 → 47,658 (cap raised to 47,660). `Bin/input-path.py` is new and has no cap.

Decisions the refiner took while the supervisor was away, for the supervisor's review of the finished change:

1. The tool, not a guide rule, stops one source being saved over another, and the hash stays 8 characters (round 2 F1).
2. A change package read as an input gets a row for its authoring artifact and a row for each other path relied on (round 2 F2).
3. The tool prints the `Source:` line and a handed-over file's path (round 2 F3, F4).
4. The pointer sentence stays at the first instruction to read source material and does not move to the top of each guide (round 2 F6).
5. A handed-over file's name keeps link-safe characters, with a hash of the original name added only when a character was replaced (round 3 F1).
6. Whitespace around a file name and a bare `?` on a URL are dropped; other spellings of one page get their own snapshots (rounds 4 and 5).

## Supervisor review (2026-12-02)

The supervisor reviewed decisions 1 and 2 above and replaced both.

- **Hash length.** 12 characters, where the refiner had kept 8 after round 2's reviewer found a matching pair. The refiner had defended 8 with the odds for one pair, 1 in 4 billion. The figure that matters is the chance that any two of the URLs sharing a name on one host match, about n²/2³³ for n of them: 1 in 8,600 for 1,000 and 1 in 86 for 10,000. With 12 characters it is n²/2⁴⁹: 1 in 560 million and 1 in 5.6 million. The length was the refiner's drafting detail and was open to change in round 2. The guard that refuses a path holding another source stays; it also keeps a URL's snapshot and a handed-over file apart.
- **A change package as an input.** One row that links the package's folder. The refiner's two rows rested on the design spec's statement that `spec-tool.py` needs a link to the base's authoring artifact. The tool finds a request's base from its folder (`base_authoring`, `chain_bases`) and reads `## Inputs` only for a package outside a request folder (`input_base`), the layout from before v17. Checked: the spec-tool request fixture renders the same page, byte for byte, with the base linked as a file and as a folder.

Applied: `Bin/input-path.py` (`HASH_LENGTH = 12`, docstring) and its test (14 cases: the round 2 pair now gets two paths, and the guard is tested with a file planted at the path); `recording-inputs.md` rules 1 and 4 and the example, 3,302 bytes (cap 3,520); the design spec. `input-path` test 14 of 14; `spec-tool` test 147 run, 8 skipped, OK. No other guide changed.

## Round 8 (applied text, after the supervisor's review)

Verdict: the shared guide and the tool are usable from scratch; the folder rule, the example and the 12-character hash endorsed. The reviewer rendered a request whose base row links the base package's folder: base found, cited items resolved. One finding, caused by the one-row rule.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 Two guides still say how finely to record: UI Map implementation says "record exact paths to the target map, any architecture artifact", which are two files of one package, and dev specs implementation says "record the exact design path". Rule 4 now makes a package one row, so an agent can follow either | accept, with a smaller fix than the reviewer's | What changes in the guides (local wording on how to record is replaced) · `ui-map-implementation.md` the paragraph on `## Inputs`; `dev-specs-implementation.md` § Inputs and initiation | UI Map implementation: "record exact paths to" becomes "list". Dev specs implementation: "record the exact design path" becomes "record the design" | Which sources each workflow needs; the purpose clause "without embedding the UI Map documentation"; "A consumer loads those references"; a task's `Realizes` references |

Why not the reviewer's wording: it also dropped "lets a later workflow use the artifact without embedding the UI Map documentation", which says why the list exists. Only the words that set the unit of a row need to go.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 0 | 2 | 0 |
| 5 | 1.5 | 1 | 0 | 0 | 1 | 0 |
| 6 | 3.75 | 1 | 0 | 1 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 2.5 | 1 | 0 | 1 | 0 | 0 |

> F1 divergent · normal · speculative = 2.5

### Repairs after round 8

- `ui-map-implementation.md`: "record exact paths to the target map" is now "list the target map". `dev-specs-implementation.md`: "record the exact design path" is now "record the design". Applied on the supervisor's word (2026-12-02). No other guide says "exact path".
- Sizes by `wc -c`: `ui-map-implementation.md` 52,703 (52,740) · dev specs pair 31,794 (31,810) · `recording-inputs.md` 3,302 (3,520) · others unchanged.

## Round 9 (applied text)

Verdict: the shared guide and the seven workflow guides are usable on the ordinary path; round 8's two edits, the one-row rule and the 12-character hash endorsed. No guide finding. Two findings in the tool, both in code that has not changed since rounds 2 and 3.

| Defect | Triage | Touches (spec § + target doc §) | Minimal fix | Must remain unchanged |
|---|---|---|---|---|
| F1 The tool looks upward for the nearest `skai/config.json`, so a project with no config that sits inside a configured one (a SKAI checkout inside a host) gets the outer project's `inputs/`, even when run from its own root or given `--project` | accept, with a simpler fix than the reviewer's | Details chosen in drafting (the tool reads the config) · `Bin/input-path.py` `project_for` | The folder the tool is given, the working directory by default, is the project; it no longer searches upward. The guide already says to run from the host project root, so its command is unchanged | The config can move the change packages folder; paths printed relative to the working directory |
| F2 The tool refuses a handed-over file whose name has no ASCII letter or digit (`会议记录`) and a URL whose host has none (`https://例子.测试/a`) | accept | Details chosen in drafting (replaced characters) · `Bin/input-path.py` `canonical`, `file_path` | The two guards look for a letter or digit of any script, before characters are replaced | `.` and `..` refused; stored names stay ASCII; the hash of the original name; the `Source:` line as given |

F1, why not the reviewer's fix: it keeps the upward search when `--project` is omitted and has the guide pass `--project .`, so the search would be code no guide uses. `skai-configuration.py` `locations_for` guards the same case for the other tools by checking that the config's folder holds the package; this tool has no package to check.

| Round | Score | Total defects | Irreversible | Divergent | Cosmetic | Noise |
|---|---|---|---|---|---|---|
| 2 | 38.125 | 8 | 1 | 7 | 0 | 1 |
| 3 | 30 | 2 | 2 | 0 | 0 | 0 |
| 4 | 3 | 2 | 0 | 0 | 2 | 0 |
| 5 | 1.5 | 1 | 0 | 0 | 1 | 0 |
| 6 | 3.75 | 1 | 0 | 1 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | 2.5 | 1 | 0 | 1 | 0 | 0 |
| 9 | 7.5 | 2 | 0 | 2 | 0 | 0 |

> F1 divergent · off-normal · verified = 3.75 · F2 divergent · off-normal · verified = 3.75

### Repairs after round 9

- `Bin/input-path.py`: the project is the folder the tool is run from or given, with no upward search (`project_for` removed); the host and file-name guards accept a letter or digit of any script. Test 16 of 16, with a case for a project inside a configured one and cases for `会议记录` and `例子.测试`. No guide text changed.

## Closure (2026-12-02)

The pass ends by the stop rule's second case, on the supervisor's ruling (2026-12-02): fix round 9's two tool findings and run no more rounds. Round 9 found nothing in a guide, and its two findings are fixed and covered by the tool's test. No fresh round reviewed the tool after that repair.

| Finding | State | Evidence |
|---|---|---|
| Supervisor review: hash length | closed | 12 characters; test `urls_that_matched_in_8_characters_stay_apart` |
| Supervisor review: a change package as an input | closed | Rule 4 and the example; rounds 8 and 9 rendered a request whose base row links the folder |
| r8 F1 "exact paths" in two workflow guides | closed | Two phrases changed; round 9 endorses them |
| r9 F1 project inside a configured project | closed | No upward search; test `a_project_inside_a_configured_one_keeps_its_own_inputs` |
| r9 F2 names with no ASCII letter or digit | closed | Guards accept any script; tests |

Sizes by `wc -c`: `recording-inputs.md` 3,302 (3,520) · `ui-map-implementation.md` 52,703 (52,740) · dev specs pair 31,794 (31,810) · others as at the first closure.

