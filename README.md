# so-rdf

Production RDF BioBrick for the [Sequence Ontology](https://www.sequenceontology.org/).
The build downloads the authoritative OWL release, verifies that it is the
Sequence Ontology, and writes deterministic N-Triples without changing the
ontology's identifiers or semantics.

This is a direct-source graph, so it has no `.bb/dependencies.txt`.
`.bb/source.jsonld` records the upstream release and acquisition details;
`.bb/brick.jsonld` describes the generated graph.

```sh
python stages/fetch.py
python stages/build.py
pytest -q
```
