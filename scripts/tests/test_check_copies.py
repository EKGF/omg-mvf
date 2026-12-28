"""The check must find each kind of mistake, not only accept what is right."""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import check_copies  # noqa: E402


class CheckCopies(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "copy"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "output"))
        self.file = sorted(self.root.glob("[0-9]*/**/*.rdf"))[0]

    def assert_found(self, text: str) -> None:
        found = check_copies.problems(self.root)
        self.assertTrue(any(text in problem for problem in found), found)

    def replace(self, path: Path, old: str, new: str) -> None:
        content = path.read_bytes()
        self.assertIn(old.encode(), content)
        path.write_bytes(content.replace(old.encode(), new.encode()))

    def test_the_copies_are_right(self) -> None:
        self.assertEqual(check_copies.problems(self.root), [])

    def test_other_line_ends_are_found(self) -> None:
        content = self.file.read_bytes()
        crlf = b"\r\n" in content
        self.file.write_bytes(content.replace(b"\r\n", b"\n") if crlf else content.replace(b"\n", b"\r\n"))
        self.assert_found("SHA-256")

    def test_a_file_without_a_row_is_found(self) -> None:
        shutil.copy(self.file, self.file.with_name("Another.rdf"))
        self.assert_found("is not in the table")

    def test_a_row_without_a_file_is_found(self) -> None:
        self.file.unlink()
        self.assert_found("there is no such file")

    def test_a_broken_file_is_found(self) -> None:
        self.file.write_bytes(self.file.read_bytes()[:-20])
        self.assert_found(f"{self.file.name}: ")

    def test_another_version_is_found(self) -> None:
        self.replace(self.file, "<owl:versionIRI rdf:resource=\"", "<owl:versionIRI rdf:resource=\"x")
        self.assert_found("has the version IRI")

    def test_an_import_from_elsewhere_is_found(self) -> None:
        self.replace(self.file, "</owl:Ontology>", '<owl:imports rdf:resource="https://example.org/"/></owl:Ontology>')
        self.assert_found("imports https://example.org/")

    def test_a_missing_copyright_line_is_found(self) -> None:
        (self.root / "NOTICE.md").write_text("", encoding="utf-8")
        self.assert_found("NOTICE.md does not have the line")

    def test_a_missing_link_is_found(self) -> None:
        (self.root / ".grapharch/grapharch.ttl").write_text("", encoding="utf-8")
        self.assert_found("does not link the ontology")


if __name__ == "__main__":
    unittest.main()
