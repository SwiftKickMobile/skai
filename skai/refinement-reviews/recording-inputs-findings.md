# Recording inputs — findings log

| Pass date | Finding | Disposition | Evidence |
|---|---|---|---|
| 2026-12-01 | r1 F1: the pointer sentence sits after the instruction to read inputs in six guides | accepted | The sentence moves before each guide's first input-read instruction; house style and sanity scan state the placement |
| 2026-12-01 | r1 F2: saving a snapshot exceeds four guides' write boundaries | accepted | Each boundary sentence also names input snapshots |
| 2026-12-01 | r1 F3: "outside the repository" also fits a submodule or shared repository | accepted | Rule 5 opens with "not held in any repository the project works in" |
| 2026-12-01 | r1 F6: a saved image is not covered by the snapshot's row; numbering undefined | accepted | Each saved image gets its own row and is numbered by position among all the source's images |
| 2026-12-01 | r1 F7 (Goal): rule 6 does not repeat "one or two sentences" | logged | Each workflow's skeleton bounds its Goal; rule 6 names Goal as one of four places |
| 2026-12-01 | r1 F8: two unrelated handed-over files with one name map to one file | logged | First sighting, rare path; a newer file under the same name is the common case and the overwrite serves it |
| 2026-12-01 | r1 open tension: a second artifact's image selection changes the shared snapshot | logged | Follows from the settled decision that the agent selects the images that matter; a diff that is not a change, never a missed one |
| 2026-12-01 | r1 F4: a snapshot's name depends on which URL arrived first; fragment and image stem inconsistent | accepted | The hash of the full URL is always appended (supervisor ruling); name and `Source:` use the URL without its fragment; images use the file's final stem |
| 2026-12-01 | r1 F7: E1 says nothing labels supervisor input; four change-item formats have a `Supervisor input` source | accepted the problem, rejected the fix | The statement is dropped (supervisor ruling); the rule is only that supervisor input has no row under `## Inputs`; the four formats are untouched |
| 2026-12-01 | r1 F5: "text as fetched" does not say which rendering | accepted | A second header line, `Fetched with:`, names what returned the text, and a later fetch uses the same (supervisor ruling) |
| 2026-12-01 | r2 F1: two URLs can share a snapshot path, and the guide says to save over it | accepted; the reviewer's fix replaced | The tool refuses a path that holds another URL's snapshot; no guide rule and no longer hash |
| 2026-12-01 | r2 F2: a base row linking only the authoring artifact does not cover the package's drafts | accepted | Rule 1 names the authoring artifact; rule 4 gives a package a row for it and one for each other path relied on |
| 2026-12-01 | r2 F3: the folder for a handed-over file is undefined in the guide | accepted | The tool prints the path (`--file`) |
| 2026-12-01 | r2 F3 (part): the runtime guide does not say the folder is shared and never archived | rejected | Nothing at runtime archives or moves `inputs/`; the maintainer reference states ownership |
| 2026-12-01 | r2 F4: guide and tool give different `Source:` values | accepted | The tool prints the line |
| 2026-12-01 | r2 F5: `Fetched with:` not repeatable from a name alone | accepted | "the command or connector call that returned the text, arguments included" |
| 2026-12-01 | r2 F6: the pointer sentence follows earlier instructions to load SKAI's own guides | rejected | Each guide is read in full before it is followed; the sentence sits at the first instruction to read source material (round 1 F1); earlier loads are the workflow's own instructions |
| 2026-12-01 | r2 F7: UI Map architecture sends input to `## Inputs` as prose in two places | accepted | Both places edited |
| 2026-12-01 | r2 F8: the tool drops IPv6 brackets and accepts `..` as a host | accepted | `canonical` repaired; tests added |
| 2026-12-01 | r2 F9: a trim dropped a condition from the blanket-rerun rule | accepted | Condition restored; all trims read again |
| 2026-12-01 | r3 F1: handed-over names that differ only in replaced characters share a path | accepted; the reviewer's fix replaced | A hash of the original name is added when replacement changed it; percent-encoded names would break the row's link |
| 2026-12-01 | r3 F1 (part): `notes.pdf` and a file named `notes.pdf.md` share a path | logged | The second is taken for the text of the first; same class as r1 F8 |
| 2026-12-01 | r3 F2: a URL on host `files` and a handed-over file can share a path | accepted | Each mode refuses a file that belongs to the other |
| 2026-12-01 | r4 F1: whitespace around a handed-over file's name is removed, so two names share a path | rejected the behaviour change; accepted the docstring gap | Whitespace around an argument comes from typing it (the supervisor's ruling for the URL); the docstring now says so |
| 2026-12-01 | r4 F2: a URL ending in a bare `?` is treated as the URL without it | rejected the behaviour change; accepted the docstring gap | One page spelled two ways; the docstring now states the whole normalization and that nothing else is treated as the same URL |
| 2026-12-01 | r5 F01: the tool merges URL spellings its docstring said stay distinct (zero-padded or empty port, a tab inside the URL) | rejected the behaviour change; accepted the false claim | Each pair is one source spelled two ways; the docstring no longer claims its list of changes is complete |
| 2026-12-01 | r6 F1: the example's base is another change's package, a layout the request rules do not have, and the example names no location | accepted | The example is captioned with a request's folder and its links resolve from there |
| 2026-12-01 | r6 open question: a handed-over name that looks like a hashed one shares a path with the name it was hashed from | logged | Needs a file named with another file's 8-character hash; the reviewer did not recommend a change |
| 2026-12-02 | r8 F1: UI Map implementation and dev specs implementation still say to record exact paths, against the one-row rule for a change package | accepted, with a smaller fix than the reviewer's | Only the words that set the unit of a row change ("record exact paths to" becomes "list"; "the exact design path" becomes "the design"); the reviewer's wording also dropped a purpose clause |
| 2026-12-02 | r9 F1: a project with no config inside a configured one gets the outer project's `inputs/` | accepted, with a simpler fix than the reviewer's | The folder the tool is given is the project, with no upward search; the guide already says to run from the host project root |
| 2026-12-02 | r9 F2: a file name or host with no ASCII letter or digit is refused | accepted | The guards look for a letter or digit of any script before characters are replaced |
| 2026-12-02 | Pass ended by ruling: round 9's two tool findings fixed, no further round | supervisor ruling | The findings were in the tool only and are covered by its test (16 cases); no fresh round reviewed the tool after the repair |
