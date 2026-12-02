"""Automated test for Bin/input-path.py: runs the tool on URLs that exercise each naming rule in its
docstring (the flattened path, the characters it replaces, the cut at 100, the query left out of
the name, the hash always appended, fragment and case, a port, a bare domain, a leading dot, an
IPv6 host), on the `Source:` line it prints, on URLs it refuses, on a path that holds another
source, on files handed over with no URL, and in projects with and without a config that moves
the change packages folder.

Run after any change to input-path.py: python3 internal/tests/tools/input-path/test.py
"""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[4]
TOOL = ROOT / "Bin/input-path.py"


def run(url, cwd, *more):
    return subprocess.run([sys.executable, str(TOOL), url, *more], cwd=cwd, capture_output=True, text=True)


def sha(url):
    return hashlib.sha1(url.encode()).hexdigest()[:12]


class InputPath(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name).resolve()

    def tearDown(self):
        self.tmp.cleanup()

    def path(self, url, *more):
        result = run(url, self.project, *more)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.splitlines()[0]

    def test_flattened_path_and_hash(self):
        url = "https://lumennotes.atlassian.net/browse/NOTES-123"
        self.assertEqual(self.path(url), f"skai/inputs/lumennotes.atlassian.net/browse_NOTES-123_{sha(url)}.md")

    def test_query_is_hashed_never_named(self):
        url = "https://lumennotes.atlassian.net/wiki/pages/viewpage.action?pageId=4411"
        other = "https://lumennotes.atlassian.net/wiki/pages/viewpage.action?pageId=4412"
        got = self.path(url)
        self.assertEqual(got, f"skai/inputs/lumennotes.atlassian.net/wiki_pages_viewpage.action_{sha(url)}.md")
        self.assertNotIn("pageId", got)
        self.assertNotEqual(got, self.path(other))

    def test_names_that_flatten_alike_stay_apart(self):
        a, b = self.path("https://example.com/a/b"), self.path("https://example.com/a_b")
        self.assertTrue(a.startswith("skai/inputs/example.com/a_b_") and b.startswith("skai/inputs/example.com/a_b_"))
        self.assertNotEqual(a, b)

    def test_fragment_case_and_whitespace_do_not_change_the_path(self):
        base = self.path("https://example.com/Docs/Page")
        self.assertEqual(base, self.path("  HTTPS://Example.COM/Docs/Page#section-2\n"))
        self.assertEqual(base, self.path("https://example.com/Docs/Page?"))  # a `?` that nothing follows
        self.assertNotEqual(base, self.path("https://example.com/docs/page"))  # the path keeps its case
        self.assertNotEqual(base, self.path("https://example.com/Docs/Page/"))  # nothing else is the same URL
        self.assertNotEqual(base, self.path("https://example.com:443/Docs/Page"))

    def test_replaced_characters_long_path_bare_domain_port_leading_dot(self):
        self.assertTrue(self.path("https://example.com/wiki/Sharing+Rules%20v2/").startswith("skai/inputs/example.com/wiki_Sharing-Rules-20v2_"))
        long_url = "https://example.com/" + "/".join(["segment"] * 30)
        name = Path(self.path(long_url)).name
        self.assertEqual(len(name), 100 + 1 + 12 + 3)
        self.assertEqual(self.path("https://example.com"), f"skai/inputs/example.com/index_{sha('https://example.com')}.md")
        self.assertNotEqual(self.path("https://example.com"), self.path("https://example.com/index"))
        self.assertTrue(self.path("http://example.com:8080/a").startswith("skai/inputs/example.com-8080/a_"))
        self.assertTrue(self.path("https://example.com/.well-known/x").startswith("skai/inputs/example.com/-well-known_x_"))

    def test_source_line_is_the_url_the_path_was_made_from(self):
        result = run("  HTTPS://Example.COM/Docs/Page?v=2#section-2\n", self.project)
        self.assertEqual(result.stdout.splitlines()[1:], ["Source: https://example.com/Docs/Page?v=2"])

    def test_ipv6_host_keeps_its_brackets_and_gets_a_plain_folder(self):
        result = run("https://[2001:DB8::1]:8443/a", self.project)
        path, source = result.stdout.splitlines()
        self.assertEqual(source, "Source: https://[2001:db8::1]:8443/a")
        self.assertEqual(path, f"skai/inputs/2001-db8--1-8443/a_{sha('https://[2001:db8::1]:8443/a')}.md")

    def test_urls_that_matched_in_8_characters_stay_apart(self):
        first, second = "https://example.com/wiki?pageId=7021", "https://example.com/wiki?pageId=40540"
        self.assertEqual(sha(first)[:8], sha(second)[:8])
        self.assertNotEqual(self.path(first), self.path(second))

    def test_a_path_that_holds_another_source_is_refused(self):
        url = "https://example.com/wiki?pageId=7021"
        path = self.project / self.path(url)
        path.parent.mkdir(parents=True)
        path.write_text(f"Source: {url}\nFetched with: a test\n\ntext\n")
        self.assertEqual(self.path(url), str(path.relative_to(self.project)))  # its own snapshot: fine
        path.write_text("Source: https://example.com/wiki?pageId=40540\nFetched with: a test\n\ntext\n")
        result = run(url, self.project)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("another source", result.stderr)

    def test_a_url_and_a_handed_over_file_never_share_a_file(self):
        url = "https://files/wiki"
        path = self.project / self.path(url)
        self.assertEqual(path.parent.name, "files")
        path.parent.mkdir(parents=True)
        path.write_text(f"Source: {url}\nFetched with: a test\n\ntext\n")
        self.assertEqual(run("--file", self.project, path.name).returncode, 2)  # the file is a URL's snapshot
        path.write_text("Notes the supervisor handed over.\n")
        self.assertEqual(run("--file", self.project, path.name).returncode, 0)
        self.assertEqual(run(url, self.project).returncode, 2)  # the file is not this URL's snapshot

    def test_file_handed_over_with_no_url(self):
        for given, saved in (("Billing-Rules.pdf", "Billing-Rules.pdf.md"), ("notes.md", "notes.md"), (" notes.md ", "notes.md"), ("log.TXT", "log.TXT"),
                             ("/Users/me/Downloads/plan.docx", "plan.docx.md"),
                             ("Billing Rules.pdf", f"Billing-Rules_{sha('Billing Rules.pdf')}.pdf.md"),
                             ("My Notes (1).md", f"My-Notes--1-_{sha('My Notes (1).md')}.md"),
                             (".hidden", f"-hidden_{sha('.hidden')}.md"),
                             ("会议记录.pdf", f"----_{sha('会议记录.pdf')}.pdf.md"), ("会议记录", f"----_{sha('会议记录')}.md")):
            result = run("--file", self.project, given)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, f"skai/inputs/files/{saved}\n")
        for bad in (["--file", ".."], ["--file", "."], ["--file", "---"], ["--file", "a.pdf", "https://example.com/a"], []):
            result = subprocess.run([sys.executable, str(TOOL), *bad], cwd=self.project, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2, bad)
            self.assertEqual(result.stdout, "")

    def test_host_with_no_ascii_letter_or_digit(self):
        url = "https://例子.测试/a"
        result = run(url, self.project)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [f"skai/inputs/--.--/a_{sha(url)}.md", f"Source: {url}"])

    def test_refused_urls(self):
        for url in ("notes.pdf", "ftp://example.com/a", "https:///nohost", "https://../a", "https://user:secret@example.com/a"):
            result = run(url, self.project)
            self.assertEqual(result.returncode, 2, url)
            self.assertEqual(result.stdout, "")
            self.assertIn("input-path:", result.stderr)

    def test_change_packages_folder_from_the_project_config(self):
        (self.project / "skai").mkdir()
        (self.project / "skai/config.json").write_text(json.dumps({"schemaVersion": 1, "changePackagesFolder": "shared/skai"}))
        url = "https://example.com/a"
        self.assertEqual(self.path(url), f"shared/skai/inputs/example.com/a_{sha(url)}.md")
        nested = self.project / "app/Sources"
        nested.mkdir(parents=True)
        result = run(url, nested, "--project", str(self.project))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(result.stdout.splitlines()[0]), self.project / f"shared/skai/inputs/example.com/a_{sha(url)}.md")

    def test_a_project_inside_a_configured_one_keeps_its_own_inputs(self):
        (self.project / "skai").mkdir()
        (self.project / "skai/config.json").write_text(json.dumps({"schemaVersion": 1, "changePackagesFolder": "shared/skai"}))
        inner = self.project / "Submodules/inner"
        inner.mkdir(parents=True)
        url = "https://example.com/a"
        for more in ((), ("--project", str(inner))):
            result = run(url, inner, *more)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.splitlines()[0], f"skai/inputs/example.com/a_{sha(url)}.md")

    def test_bad_config_is_refused(self):
        (self.project / "skai").mkdir()
        (self.project / "skai/config.json").write_text(json.dumps({"schemaVersion": 1, "changePackagesFolder": "elsewhere"}))
        result = run("https://example.com/a", self.project)
        self.assertEqual(result.returncode, 2)
        self.assertIn("changePackagesFolder", result.stderr)


if __name__ == "__main__":
    unittest.main()
