#!/usr/bin/env python3
"""Validate instance data against the SemTS SHACL shapes with pySHACL.

The ontology and all vocabularies are loaded into the data graph together with the
files to validate, so that class hierarchies and concept types are visible to the validator.
Results with severity sh:Warning are reported but do not make the data invalid.

usage:
    python tools/validate.py my-data.ttl [more.ttl ...]   validate your own files (validated together)
    python tools/validate.py --repository                 validate the examples, scenarios and sample data,
                                                          and run the negative tests in tests/invalid/

A negative test is a Turtle file in tests/invalid/ that must not conform. Its header names the shapes that
must report a violation and the files it is validated together with, for example:
    # expect: semts-sh:EmbeddedValueShape
    # with: examples/01_segments.ttl

requires: pip install -r tools/requirements.txt   (rdflib, pyshacl)
"""
import argparse
import re
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, URIRef
from rdflib.namespace import RDF, SH

ROOT = Path(__file__).resolve().parents[1]
SHAPES = ROOT / "evaluation/instance_validation/shacl_shapes.ttl"
CONTEXT = [ROOT / "ontology/current/ontology.ttl"] + sorted((ROOT / "vocabularies").glob("vocab_*.ttl"))
SHAPES_NS = "https://w3id.org/semts/shapes#"

# The examples build on each other: an example is validated together with the graphs it extends.
EXAMPLE_DEPENDENCIES = {
    "02": ["01"], "05": ["01"], "06": ["01"], "07": ["01"], "08": ["01"], "09": ["04"], "10": ["01"],
}


def context_graph():
    g = Graph()
    for f in CONTEXT:
        g.parse(f)
    return g


def run(files, shapes, context):
    data = Graph()
    data += context
    for f in files:
        data.parse(f)
    return validate(data, shacl_graph=shapes, advanced=True, allow_warnings=True)


def check(name, files, shapes, context):
    conforms, _, text = run(files, shapes, context)
    print(f"{'ok  ' if conforms else 'FAIL'} {name}")
    if not conforms:
        print(text)
    return conforms


def violated_shapes(results, shapes):
    """The shapes with a violation: each result's source shape, and the node shape a source property shape belongs to."""
    out = set()
    for r in results.subjects(RDF.type, SH.ValidationResult):
        if results.value(r, SH.resultSeverity) != SH.Violation:
            continue
        source = results.value(r, SH.sourceShape)
        out.add(source)
        out.update(shapes.subjects(SH.property, source))
    return out


def check_negative(path, shapes, context):
    text = path.read_text(encoding="utf-8")
    expected = {URIRef(SHAPES_NS + e.split(":", 1)[1]) for e in re.findall(r"^# expect: (\S+)", text, re.M)}
    files = [ROOT / w for w in re.findall(r"^# with: (\S+)", text, re.M)] + [path]
    conforms, results, report = run(files, shapes, context)
    found = violated_shapes(results, shapes)
    good = not conforms and bool(expected) and expected <= found
    print(f"{'ok  ' if good else 'FAIL'} tests/invalid/{path.name} (fails with {', '.join(sorted(e.replace(SHAPES_NS, 'semts-sh:') for e in expected))})")
    if not good:
        print("  expected violations of:", sorted(expected - found) or "the expected shapes were reported, but the data conforms")
        print(report)
    return good


def repository_targets():
    examples = {p.name[:2]: p for p in sorted((ROOT / "examples").glob("[0-9][0-9]_*.ttl"))}
    for key, path in examples.items():
        yield f"examples/{path.name}", [examples[d] for d in EXAMPLE_DEPENDENCIES.get(key, [])] + [path]
    for path in sorted((ROOT / "application_scenarios").glob("scenario*.ttl")):
        yield f"application_scenarios/{path.name}", [path]
    yield "evaluation/competency_questions/sample_instances.rdf", [ROOT / "evaluation/competency_questions/sample_instances.rdf"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--repository", action="store_true", help="validate all data files of the repository and run the negative tests")
    a = ap.parse_args()
    if not a.files and not a.repository:
        ap.error("give data files or --repository")
    shapes = Graph().parse(SHAPES)
    context = context_graph()
    targets = list(repository_targets()) if a.repository else [(", ".join(map(str, a.files)), a.files)]
    results = [check(name, files, shapes, context) for name, files in targets]
    print(f"\n{sum(results)} of {len(results)} conform")
    negative = []
    if a.repository:
        tests = sorted((ROOT / "tests/invalid").glob("*.ttl"))
        if tests:
            print("\nNegative tests: each file must fail with the shapes it names")
        negative = [check_negative(t, shapes, context) for t in tests]
        if negative:
            print(f"\n{sum(negative)} of {len(negative)} negative tests fail as expected")
    sys.exit(0 if all(results) and all(negative) else 1)


if __name__ == "__main__":
    main()
