# Recording inputs — design

## Purpose and authority

This standard records the supervisor's decisions for skai#145, made from 2026-11-26 to 2026-12-01. It is a maintainer review input, not a runtime dependency or a new workflow. The wording of the guide and of the edits is subject to review; this document does not certify it.

## The problem

An artifact's `## Inputs` lists what it was built from, but not which version. When an input changes later (a base package, a design, a wiki page), nothing shows that the artifact is out of date, and there is nothing to compare against.

This change makes every artifact record, for each input, the version it was read at, in a form git can compare against later. Using that record to bring an artifact up to date is skai#167, a separate guide: when a refresh runs and how the agent reacts are decided there. Nothing in this change says how or when to refresh.

## What an input is

- **In the repository.** Anything in a repository the project works in, code included. A design is an input through its design package, because all design work goes through change packages. The design file is not listed as an input.
- **External.** A source authored outside the project that has a URL, such as a wiki page or a ticket. Supported, and not the preferred form.
- **From the supervisor.** What the supervisor says or pastes in a session. It is not listed under `## Inputs`. The agent restates it in the artifact where it applies: as a requirement, a decision, a constraint or a line of Goal. Goal stays one or two sentences. This change is only about `## Inputs`: a change item whose format has a `Supervisor input` source still uses it (supervisor, 2026-12-01, after round 1).

## The record

- `## Inputs` is a table with one row per input and three columns: the input, as one link to a path in a repository; what it provides to this artifact; and the commit it was read at.
- **Why a table** (supervisor, 2026-12-01). A later reader needs exactly two things per input, the path and the commit. In fixed columns neither has to be interpreted, where a bullet's free prose can hold other links. A missing description or commit shows as an empty cell. The description is required: artifacts explain each input today, and the record keeps that.
- **Every row carries its own commit.** One commit for the whole artifact would detect the same changes with a shorter record. One per row is kept for its one real advantage: an input added later records the commit it was read at, so it is compared from there with no extra rule, and the other rows are untouched. A review that proposes one commit per artifact as a simplification is weighed against this.
- The commit is the checkout's commit when the input was read, whether or not the working tree had uncommitted changes. An input that was not yet committed when it was read is handled by the refresh (skai#167): it compares from the commit that first added the file.
- The path is a file or a folder, the narrowest that covers what the artifact relies on. A wide folder puts unrelated changes into a later comparison.
- Only direct inputs are listed. What an input was itself built from is that artifact's record.
- A base package stays first, as the first row.
- A change package read as an input is one row that links its folder (supervisor, 2026-12-02). The folder holds its authoring artifact and its drafts, so a later change to either shows. This replaced two rows, one for the authoring artifact and one for the drafts (maintainer, after round 2). The two rows rested on the belief that `Bin/spec-tool.py` needs a link to the base's authoring artifact. It does not: it finds a change request's base from the folder the request sits in and never reads `## Inputs` for it. It reads `## Inputs` only for a package outside a request folder, the layout from before v17, which the guides no longer produce and this change does not cover.
- Reading a change package as an input includes the decisions in its Discussion. Since skai#119 removes TODOs from artifacts, this is how a ruling reaches a later document.

## External inputs

- An external input is saved as a text snapshot in the repository, and its row points at the snapshot and carries a commit like any other. The one test for a change is then whether the file has been modified since that commit.
- Snapshots live in one project-level folder, `skai/inputs/`, shared by every artifact in every change, so a source that drives several artifacts has one copy. They are never archived with a change. Only agents read them, so the accumulation does not matter.
- The folder is the URL's domain. The name is the URL's path with `/` replaced by `_`, cut at a set length, followed by a short hash of the full URL. The query is never in the name. The hash is always appended (supervisor, 2026-12-01, after round 1): two different URLs on one domain can flatten to the same name, and a name must never depend on which of them arrived first. The real URL is at the top of each file.
- A tool derives the snapshot's path from the URL, and the agent runs it: an agent does not perform a deterministic task by hand (supervisor, 2026-12-01, after round 1).
- The text is saved as the source gave it, never summarized or reworded, so that two readings of an unchanged source produce the same file. For the same reason the snapshot records what it was fetched with, on a second header line, and a later fetch uses the same (supervisor, 2026-12-01, after round 1).
- Only important images are kept. The agent identifies the images the artifact relies on, saves each as the image file beside the snapshot, and the snapshot links it. An image the agent needs and cannot get is put to the supervisor.
- A file the supervisor hands over, with no URL, is saved as a text rendering at `skai/inputs/files/<filename>.md`. A text diff is far easier for an agent to compare than two versions of a PDF. The risk that an agent renders the same file differently each time is accepted, because such a file is rendered again only when the supervisor hands over a new version.

## Details chosen in drafting

The supervisor decided the points above. These details were chosen by the refiner to make them concrete, and a review may improve them:

- The commit is written as 12 characters, from `git rev-parse --short=12 HEAD`, run in the repository that holds the input. An input can sit in another repository than the artifact, such as a shared spec repository or a submodule, and only that repository's commit can be compared against.
- A snapshot goes in the project's change packages folder, the `skai` folder that holds `changes/` and `promoted/`, which the project config can move. The tool reads the config of the folder it is run from, the project root, and does not look in folders above, so a project inside another keeps its own `inputs/` (maintainer, 2026-12-02, after round 9).
- In a snapshot name, a character other than a letter, a digit, `.`, `-` or `_` becomes `-`. An empty path is named `index`. The path is cut at 100 characters.
- The hash is the first 12 hex characters of the SHA-1 of the URL without its fragment, computed by the tool (supervisor, 2026-12-02). It was 8 at first, and round 2's reviewer found two page IDs under 41,000 that matched in all 8. What matters is the chance that any two of the URLs sharing a name on one host also share the hash, which grows with the square of their number: with 8 characters about 1 in 8,600 for 1,000 such URLs and 1 in 86 for 10,000; with 12, about 1 in 560 million and 1 in 5.6 million. The tool also prints the path of a file that exists only when the file's first line is this URL's `Source:` line, so one source is never saved over another; the guide carries no rule for it (maintainer, 2026-12-01, after round 2).
- The name and the `Source:` line use the URL without its fragment, without a `?` that nothing follows, and with its scheme and host in lowercase. A trailing `/`, a default port and percent-encoding are kept as given, so two such spellings of one page get two snapshots, which is accepted. The tool makes no claim that these are the only changes: Python's URL parser makes a few of its own (an empty or zero-padded port, a tab inside the URL), each one source spelled two ways, and they are left as they are (maintainer, 2026-12-01, after round 5). Whitespace around a handed-over file's name is removed as it is around a URL, since it comes from typing the argument (maintainer, 2026-12-01, after round 4). The folder is the host, with `-<port>` when the URL names a port. The tool accepts only http and https URLs and refuses one that carries a user name or password. In the folder name a character other than a letter, a digit, `.`, `-` or `_` becomes `-`, so an IPv6 host is one plain folder. A host or a handed-over file's name needs one letter or digit, of any script, to be accepted (after round 9).
- The tool prints the snapshot's `Source:` line after its path, so the agent copies the line and does not normalize the URL by hand.
- An image beside a snapshot is named after the snapshot with a number, its position among the source's images, and has a row of its own.
- A text or markdown file the supervisor hands over is saved as it is, under its own name. The tool prints a handed-over file's path too (`--file`), so the agent does not need to know where the project keeps `inputs/`: `.md`, `.markdown` and `.txt` names are kept, and any other gets `.md` appended. The name's characters are replaced as in a snapshot name, so its link stays plain; when a replacement changed the name, the first 12 hex characters of the SHA-1 of the original name are added, so two names that differ only in replaced characters stay apart. The tool refuses a path whose file is a URL's snapshot. A file named `notes.pdf.md` and the rendering of `notes.pdf` share a path; that is accepted, the first being taken for the text of the second (maintainer, 2026-12-01, after round 3).

## Where the rules live

House style, the pattern the writing-style, gap and conflict rules already follow:

- **One home guide**, `Guides/Core/recording-inputs.md`, read at runtime.
- **One standard sentence**, owned by `Guides/Core/process-flow.md` and inlined verbatim in each guide that needs it. It sends the agent to the home guide. No guide states a form for `## Inputs` of its own.
- **One sanity-scan check** in `internal/maintenance/guide-authoring.md`.

A guide carries the sentence when its artifact lists, under `## Inputs`, the sources it was built from. The house style states that property and names no guides. Today it picks out these seven:

| Guide | Where the sentence goes |
|---|---|
| `Guides/ProductSpecs/product-specs-authoring.md` | the step that creates the artifact |
| `Guides/DesignSpecs/design-specs-authoring.md` | the step that creates the artifact |
| `Guides/Design/design-authoring.md` | the step that creates the artifact |
| `Guides/UIMap/ui-map-architecture.md` | § The architecture change artifact |
| `Guides/UIMap/ui-map-implementation.md` | the paragraph on `## Inputs` |
| `Guides/DevSpecs/dev-specs-authoring.md` | § Inputs and initiation |
| `Guides/DevSpecs/dev-specs-implementation.md` | the paragraph on `## Inputs` |

The three promotion guides carry none. A promotion artifact's `## Inputs` names what the run operates on, the package and its base, and the artifact is written and completed in one run. Whether promotion compares versions is skai#167's question.

## What changes in the guides

- Each of the seven guides carries the sentence once, at the point of use.
- Local wording that says how to record an input is replaced by the sentence. Wording that says which inputs a workflow needs, or where conversation-only facts are restated, stays.
- `ui-map-architecture.md` says "A request lists its base first under `## Inputs`." The home guide now says it, so the sentence replaces it.
- The new guide is registered like the other shared guides: `assets.manifest.json`, the resource lists in `README.md`, and a release note.

## Decided against

- **One commit per artifact.** See The record.
- **A bulleted list**, one line per input with the commit after the link. See The record.
- **Tool support for commits.** No tool checks or writes the recorded commits. The guide gives the exact command. Taken up only if real runs show wrong or missing commits (supervisor, 2026-11-30).
- **Migration.** Artifacts written before this are not covered in any way, and the guides carry no migration rules (supervisor, 2026-11-30).
- **The source's own version.** Recording a wiki page's version number, or comparing a source's versions through its own tools, is replaced by the snapshot.
- **A snapshot folder in each package.** A source that drives several artifacts would be saved once per artifact.
- **Folders nested by URL path**, which run too deep, and **a name made of the last path element and a hash**, which hides the difference between a ticket and a wiki page on the same domain.
- **Listing supervisor input.**
- **Tracking a redraw that leaves a design package's text unchanged** (skai#162, closed as not planned). Such a redraw changes only appearance, which no other artifact records.
- **The two rules the first candidate bundled in.** Citing a source by link is skai#166. Building on an open gap that has a placeholder is already `known-gaps.md` rules 2 and 5.

## Constraints

- No new gate, artifact section or validator check. One new tool, for the path of a snapshot or a handed-over file.
- `Bin/spec-tool.py` is unchanged and still finds a request's base.
- **Caps (supervisor, 2026-12-01, after round 1's triage and a compression of the settled shape; whole-file bytes by `wc -c`):** `Guides/Core/recording-inputs.md` **3,520**, its first cap and its compressed size (3,902 before compression; 3,302 since the one-row rule of 2026-12-02); the design specs set **47,660** (was 47,600; 47,594 before, 47,658 compressed: the authoring guide's addition is 123 bytes and its wording-only trims reach 59). Every other edited guide keeps its cap and pays for its addition with wording-only trims: `process-flow.md` 22,000, `product-specs-authoring.md` 19,040, `design-authoring.md` 19,060, `ui-map-architecture.md` 37,250, `ui-map-implementation.md` 52,740, the dev specs pair 31,810.
- No commit, release cut or GitHub issue change is requested by the review.

## Review acceptance questions

1. Can a fresh agent creating an artifact write a correct row for each kind of input from the home guide alone, the command for the commit included?
2. Given only a recorded row, can a later agent run `git diff <commit> -- <path>` and see what changed, including for an input in another repository?
3. Do two agents reading the same URL arrive at the same snapshot path, and does the tool do what the guide says it does?
4. Is there one phrasing, with no leftover local wording that teaches another form?
5. Does anything tell the agent how or when to refresh, or how to treat an artifact written before this change?
6. Does `Bin/spec-tool.py` still find a request's base and render its page when the base's row links the package folder?
7. Is the added size proportionate?
