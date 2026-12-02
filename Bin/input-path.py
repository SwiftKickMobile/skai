#!/usr/bin/env python3
# Managed-By: skai
# Managed-Id: tool.input-path
# Managed-Source: Bin/input-path.py
# Managed-Adapter: repo-source
# Managed-Updated-At: 2026-12-02
"""Where an input held in no repository is saved (Guides/Core/recording-inputs.md).

    python3 input-path.py <URL> [--project <root>]
    python3 input-path.py --file <filename> [--project <root>]

For a URL it prints two lines: the snapshot's path, then the snapshot's first line, `Source: <URL>`.
For a file handed over with no URL it prints one line, the path its text is saved at. A path is
relative to the working directory when it is inside it, else absolute. The same URL always gives
the same path, whoever asks. The tool fetches nothing and writes nothing; it reads the project
config and the first line of a snapshot that already exists.

A URL's path is `<change packages folder>/inputs/<host>/<name>_<hash>.md`:

- The change packages folder is the project's (skai-configuration.py `locations`), the `skai` folder
  that holds `changes/` and `promoted/`. The project is `--project`, by default the working
  directory: run the tool from the project root. It does not look for a config in folders above.
- The URL is taken without its `#fragment`, without a `?` that nothing follows and without
  surrounding whitespace; its scheme and host are lowercased. That is the URL the snapshot's
  `Source:` line carries, as Python's `urllib.parse` rebuilds it. A trailing `/`, a default port
  and percent-encoding are kept as given, so such a spelling of a page gives another snapshot. Only http and https URLs are
  accepted; a user name or password in the URL is refused.
- `<host>` is the host, with `-<port>` when the URL names a port, and with any character other than
  an ASCII letter, a digit, `.`, `-` or `_` as `-` (so an IPv6 address has `-` for `:`) and a leading
  `.` as `-`. A host with no letter or digit, of any script, is refused.
- `<name>` is the URL's path without its first and last `/`, each `/` as `_`, any character other
  than an ASCII letter, a digit, `.`, `-` or `_` as `-`, and a leading `.` as `-`; an empty path is
  `index`. It is cut to 100 characters. The query is never part of it.
- `<hash>` is the first 12 hex characters of the SHA-1 of that URL, query included. It is always
  appended, so a path never depends on which URLs came before. The tool prints the path of a file
  that exists only when the file's first line is this URL's `Source:` line; otherwise it refuses.

A file's path is `<change packages folder>/inputs/files/<filename>`, the file name without any
folder or surrounding whitespace and with the same character replacements as `<name>`. When a replacement changed the name,
`_` and the first 12 hex characters of the SHA-1 of the original name go before its last extension,
so `Billing Rules.pdf` and `Billing-Rules.pdf` get different paths. `.md` is appended unless the
name ends in `.md`, `.markdown` or `.txt`: those are saved as they are, anything else as its text.
A name with no letter or digit, of any script, is refused. The tool refuses a path whose file
starts with a `Source:` line, which is a URL's snapshot.

Exit status: 0 with the output above; 2 with a message on stderr for a URL or file name it does not
accept, a path that holds another source, or a project config it cannot read.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit, urlunsplit

_cfg_spec = importlib.util.spec_from_file_location("skai_configuration", Path(__file__).with_name("skai-configuration.py"))
cfg = importlib.util.module_from_spec(_cfg_spec)
_cfg_spec.loader.exec_module(cfg)

NAME_LIMIT = 100
HASH_LENGTH = 12


def canonical(url: str) -> tuple[str, str]:
    """The URL as the snapshot records it, and the folder name for its host."""
    parts = urlsplit(url.strip())
    if parts.scheme.lower() not in ("http", "https") or not parts.hostname:
        raise ValueError("expected an http or https URL with a host")
    if parts.username is not None or parts.password is not None:
        raise ValueError("the URL carries a user name or password; give it without them")
    host = parts.hostname.lower()
    if not any(character.isalnum() for character in host):
        raise ValueError("expected an http or https URL with a host")
    netloc = f"[{host}]" if ":" in host else host
    folder = safe(host)
    if parts.port is not None:
        netloc, folder = f"{netloc}:{parts.port}", f"{folder}-{parts.port}"
    return urlunsplit((parts.scheme.lower(), netloc, parts.path, parts.query, "")), folder


def safe(text: str) -> str:
    """One path component: other characters as `-`, and no leading `.`."""
    text = re.sub(r"[^A-Za-z0-9._-]", "-", text)
    return "-" + text[1:] if text.startswith(".") else text


def snapshot_name(url: str) -> str:
    """`<name>_<hash>.md` for a canonical URL."""
    name = (safe(urlsplit(url).path.strip("/").replace("/", "_")) or "index")[:NAME_LIMIT]
    return f"{name}_{short_hash(url)}.md"


def short_hash(text: str) -> str:
    return hashlib.sha1(text.encode()).hexdigest()[:HASH_LENGTH]


def inputs_folder(project: Path) -> Path:
    return cfg.locations(project.resolve())["changePackagesFolder"] / "inputs"


def snapshot(url: str, project: Path) -> tuple[Path, str]:
    """A URL's snapshot path and its first line. Refuses a path that holds another URL's snapshot."""
    url, folder = canonical(url)
    path, source = inputs_folder(project) / folder / snapshot_name(url), f"Source: {url}"
    if path.is_file() and first_line(path) != source:
        raise ValueError(f"{path} exists and does not start with `{source}`: it holds another source; ask the supervisor")
    return path, source


def first_line(path: Path) -> str:
    with path.open(encoding="utf-8", errors="replace") as existing:
        return existing.readline().rstrip("\r\n")


def file_path(filename: str, project: Path) -> Path:
    """Where a file handed over with no URL is saved."""
    original = Path(filename.strip()).name
    if not any(character.isalnum() for character in original):
        raise ValueError("expected a file name")
    name = safe(original)
    if name != original:
        stem, dot, extension = name.rpartition(".")
        name = f"{stem}_{short_hash(original)}.{extension}" if stem else f"{name}_{short_hash(original)}"
    if not name.lower().endswith((".md", ".markdown", ".txt")):
        name += ".md"
    path = inputs_folder(project) / "files" / name
    if path.is_file() and first_line(path).startswith("Source:"):
        raise ValueError(f"{path} holds a URL's snapshot; ask the supervisor")
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Print where an input held in no repository is saved.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("url", nargs="?")
    source.add_argument("--file", metavar="FILENAME", help="a file handed over with no URL")
    parser.add_argument("--project", default=".", help="the project root (default: the working directory)")
    args = parser.parse_args(argv)
    try:
        if args.file is not None:
            path, source_line = file_path(args.file, Path(args.project)), None
        else:
            path, source_line = snapshot(args.url, Path(args.project))
    except (ValueError, cfg.ConfigurationError) as error:
        print(f"input-path: {error}", file=sys.stderr)
        return 2
    cwd = Path.cwd().resolve()
    print(path.relative_to(cwd) if path.is_relative_to(cwd) else path)
    if source_line:
        print(source_line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
