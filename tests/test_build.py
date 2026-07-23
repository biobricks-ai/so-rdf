import json
from pathlib import Path

from rdflib import Graph, OWL, RDF, URIRef

from stages.build import ROOT, build


def test_full_authoritative_release_builds_losslessly(tmp_path):
    source = ROOT / "upstream/so.owl"
    assert source.is_file(), "run python stages/fetch.py first"
    report = build(source, tmp_path / "so.nt")
    assert report["source_triples"] == report["output_triples"]
    assert report["triple_coverage"] == 1.0
    assert report["sequence_ontology_classes"] > 2_000
    graph = Graph().parse(tmp_path / "so.nt", format="nt")
    assert (
        URIRef("http://purl.obolibrary.org/obo/SO_0000704"),
        RDF.type,
        OWL.Class,
    ) in graph


def test_jsonld_metadata_parses_and_names_real_source():
    for name in ("source.jsonld", "brick.jsonld"):
        graph = Graph().parse(ROOT / ".bb" / name, format="json-ld")
        assert len(graph)
    source = json.loads((ROOT / ".bb/source.jsonld").read_text())
    assert source["@id"] == "http://purl.obolibrary.org/obo/so.owl"
    assert source["dcterms:license"]["@id"].startswith("https://creativecommons.org/")


def test_direct_source_brick_has_no_dependency_contract():
    assert not (ROOT / ".bb/dependencies.txt").exists()
