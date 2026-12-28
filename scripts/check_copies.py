"""Check that the copies in this repository are the ones that README.md describes.

The same script is in EKGF/omg-commons, EKGF/omg-lcc and EKGF/omg-mvf. What differs is in copies.toml.
"""

import hashlib
import re
import sys
import tomllib
import xml.etree.ElementTree as ElementTree
from dataclasses import dataclass
from pathlib import Path

RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
OWL = "{http://www.w3.org/2002/07/owl#}"
ROW = re.compile(
    r"^\| \[[^]]+\]\((?P<path>[^)]+\.rdf)\)<br>`(?P<iri>[^`]+)` "
    r"\| <(?P<official>[^>]+)><br>Version `(?P<version>[^`]+)`<br>SHA-256 `(?P<digest>[0-9a-f]{64})` "
    r"\| \d{4}-\d\d-\d\d, compared with [^|]+ \|$",
    re.MULTILINE,
)


@dataclass(frozen=True)
class Ontology:
    """What an RDF/XML file says about its own ontology."""

    iri: str
    version: str
    imports: tuple[str, ...]

    @classmethod
    def read(cls, content: bytes) -> "Ontology":
        found = ElementTree.fromstring(content).findall(f"{OWL}Ontology")
        if len(found) != 1:
            raise ValueError(f"has {len(found)} ontologies instead of one")
        version = found[0].find(f"{OWL}versionIRI")
        if version is None:
            raise ValueError("has no version IRI")
        return cls(
            iri=found[0].attrib[f"{RDF}about"],
            version=version.attrib[f"{RDF}resource"],
            imports=tuple(item.attrib[f"{RDF}resource"] for item in found[0].findall(f"{OWL}imports")),
        )


def is_allowed(target: str, outside: list[str]) -> bool:
    return any(target == entry or (entry.endswith("/") and target.startswith(entry)) for entry in outside)


def problems(root: Path) -> list[str]:
    settings = tomllib.loads((root / "copies.toml").read_text(encoding="utf-8"))
    readme = (root / "README.md").read_text(encoding="utf-8")
    notice = (root / "NOTICE.md").read_text(encoding="utf-8")
    website = (root / ".grapharch/grapharch.ttl").read_text(encoding="utf-8")
    rows = {row["path"]: row for row in ROW.finditer(readme)}
    # The website that GraphArch builds has copies of the files too.
    files = {path.relative_to(root).as_posix() for path in root.rglob("*.rdf")}
    files = {path for path in files if not path.startswith((".grapharch/", "output/"))}
    found = [f"{path}: is not in the table of README.md" for path in sorted(files - rows.keys())]
    found += [f"{path}: is in the table of README.md, but there is no such file" for path in sorted(rows.keys() - files)]
    here = {row["iri"] for row in rows.values()}
    for path in sorted(files & rows.keys()):
        row, content = rows[path], (root / path).read_bytes()
        if hashlib.sha256(content).hexdigest() != row["digest"]:
            found.append(f"{path}: does not have the SHA-256 digest of the table")
        if row["official"] != settings["official"] + path:
            found.append(f"{path}: the official file in the table is not {settings['official']}{path}")
        if f"<{row['iri']}> dct:source <{row['official']}> ." not in website:
            found.append(f"{path}: .grapharch/grapharch.ttl does not link the ontology to its official file")
        for line in dict.fromkeys(re.findall(r"Copyright \(c\)[^\n<]*", content.decode("utf-8"))):
            if f"- {line.strip()}\n" not in notice:
                found.append(f"{path}: NOTICE.md does not have the line {line.strip()!r}")
        try:
            ontology = Ontology.read(content)
        except (ElementTree.ParseError, KeyError, ValueError) as error:
            found.append(f"{path}: {error}")
            continue
        if ontology.iri != row["iri"]:
            found.append(f"{path}: is the ontology {ontology.iri}, not {row['iri']}")
        if ontology.version != row["version"]:
            found.append(f"{path}: has the version IRI {ontology.version}, not {row['version']}")
        found += [
            f"{path}: imports {target}, which is not here and not in copies.toml"
            for target in ontology.imports
            if target not in here and not is_allowed(target, settings["outside"])
        ]
    if not rows:
        found.append("README.md has no table of files")
    return found


def main() -> int:
    found = problems(Path(__file__).resolve().parents[1])
    for problem in found:
        print(problem, file=sys.stderr)
    if found:
        return 1
    print("All copies fit the table in README.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
