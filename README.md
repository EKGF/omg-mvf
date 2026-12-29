# Multiple Vocabulary Facility (MVF)

These are **convenience copies**. The Object Management Group (OMG) publishes the originals at
[www.omg.org/spec/MVF](https://www.omg.org/spec/MVF/). Those are the official ones: if a copy here differs from the
original, the original is right.

We compared each copy with the copy that the Internet Archive saved from the OMG's address without a version date, and
they are the same. The table below has the addresses with the version date. We also downloaded
`MultipleVocabularyFacility.rdf` from there in a browser, and it is the same. We did not compare the other four with those
addresses: the OMG's website refuses programs, and the Internet Archive has no copies of them.

This is not an OMG repository. Please send corrections of the ontologies to the OMG, not here.

## Why they are here

The OMG's website does not answer programs that ask for these files, only browsers. Programs that need them, for
example to load an ontology that imports them, can take them from here. The Financial Industry Business Ontology
(FIBO) is one: its ACTUS ontologies import the Multiple Vocabulary Facility.

## The files

Version 1.1 of the specification. The folder is the version date in the address of each file. The files are byte for
byte as in the OMG's release. The OMG publishes them as Turtle too; here is only the RDF/XML, so that each ontology
is here once.

| Ontology | Official file | Copied on |
| --- | --- | --- |
| [About MVF, which imports the others](20251101/AboutMVF.rdf)<br>`http://www.omg.org/spec/MVF/AboutMVF/` | <https://www.omg.org/spec/MVF/20251101/AboutMVF.rdf><br>Version `https://www.omg.org/spec/MVF/20251101/AboutMVF/`<br>SHA-256 `3423aad1c2ce19a8280b719a2a41b17363f725d111b478f0043bcebc4b2db8e2` | 2026-12-28, compared with the public file of [2026-05-18](https://web.archive.org/web/20260518184220/https://www.omg.org/spec/MVF/AboutMVF.rdf) |
| [ISO 1087: terminology science](20251101/ISO1087-TerminologyScience.rdf)<br>`https://www.omg.org/spec/MVF/ISO1087-TerminologyScience/` | <https://www.omg.org/spec/MVF/20251101/ISO1087-TerminologyScience.rdf><br>Version `https://www.omg.org/spec/MVF/20251101/ISO1087-TerminologyScience/`<br>SHA-256 `b386190f3849ea86d0a1d3bc15b2c1b76a60e1fdadb328763f907d66439f64bc` | 2026-12-28, compared with the public file of [2026-05-18](https://web.archive.org/web/20260518180753/https://www.omg.org/spec/MVF/ISO1087-TerminologyScience.rdf) |
| [ISO 1087: vocabulary for terms and definitions](20251101/ISO1087-VocabularyForTermsAndDefinitions.rdf)<br>`https://www.omg.org/spec/MVF/ISO1087-VocabularyForTermsAndDefinitions/` | <https://www.omg.org/spec/MVF/20251101/ISO1087-VocabularyForTermsAndDefinitions.rdf><br>Version `https://www.omg.org/spec/MVF/20251101/ISO1087-VocabularyForTermsAndDefinitions/`<br>SHA-256 `5300bae3df3e7d63297d0b561585e64258fe5aa9278d4641df9085a8a78418cf` | 2026-12-28, compared with the public file of [2026-05-18](https://web.archive.org/web/20260518190616/https://www.omg.org/spec/MVF/ISO1087-VocabularyForTermsAndDefinitions.rdf) |
| [Mapping from MVF to SKOS](20251101/MVFtoSKOSMapping.rdf)<br>`https://www.omg.org/spec/MVF/MVFtoSKOSMapping/` | <https://www.omg.org/spec/MVF/20251101/MVFtoSKOSMapping.rdf><br>Version `https://www.omg.org/spec/MVF/20251101/MVFtoSKOSMapping/`<br>SHA-256 `5f3db8b3492a27c2f50f0e90f8351cf2ebc49de4518daa55a9ebf114b2ec608e` | 2026-12-28, compared with the public file of [2026-05-18](https://web.archive.org/web/20260518191220/https://www.omg.org/spec/MVF/MVFtoSKOSMapping.rdf) |
| [Multiple Vocabulary Facility](20251101/MultipleVocabularyFacility.rdf)<br>`https://www.omg.org/spec/MVF/MultipleVocabularyFacility/` | <https://www.omg.org/spec/MVF/20251101/MultipleVocabularyFacility.rdf><br>Version `https://www.omg.org/spec/MVF/20251101/MultipleVocabularyFacility/`<br>SHA-256 `0bf3b4b174716b9c9e3c3033e3e4620d0e6fe16693f131f123b8a1cd4134e722` | 2026-12-28, compared with the public file of [2026-05-18](https://web.archive.org/web/20260518181058/https://www.omg.org/spec/MVF/MultipleVocabularyFacility.rdf) |

The last column links to the saved file at the Internet Archive with which we compared the copy, by SHA-1 digest. An
address without a version date is, for example, `https://www.omg.org/spec/MVF/AboutMVF.rdf`.

The ontologies import ontologies that are not here: those of the OMG's
[Commons Ontology Library](https://www.omg.org/spec/Commons/), and the SKOS extension for labels,
[SKOS-XL](http://www.w3.org/2008/05/skos-xl). [copies.toml](copies.toml) lists them.

## Take over a new version

1. Open the address of each official file in a browser and save the file, unchanged, in a folder with the new version
   date.
2. Compare each file with a public copy that somebody else saved, for example at the Internet Archive. Write in the
   table which copy that was, and say in the first section what could not be compared.
3. Change the table above, `NOTICE.md`, `copies.toml` and `.grapharch/grapharch.ttl`.
4. Run `python3 -B scripts/check_copies.py`. It says what does not fit.

## License

The ontologies are under the [MIT license](LICENSE). [NOTICE.md](NOTICE.md) names the copyright holders.
