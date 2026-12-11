#!/usr/bin/env python3
"""Check that the links of the ontology, vocabularies and documentation resolve.

Collects the IRIs given with rdfs:seeAlso, dcterms:references and dcterms:source in
the ontology and the vocabulary modules, and the http(s) links in the Markdown files
of the repository, then requests each of them once.

usage:
    python tools/check_links.py            check all links, exit 1 if one does not resolve
    python tools/check_links.py --list     only list the links that would be checked

requires: pip install -r tools/requirements.txt   (rdflib)
"""
import argparse
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from rdflib import Graph, URIRef
from rdflib.namespace import DCTERMS, RDFS

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [ROOT / "ontology/current/ontology.ttl"] + sorted((ROOT / "vocabularies").glob("vocab_*.ttl"))
LINK_PROPERTIES = [RDFS.seeAlso, DCTERMS.references, DCTERMS.source]
# Placeholders in examples and pages that are not meant to resolve
SKIP = re.compile(r"^https?://(localhost|127\.0\.0\.1|([a-z0-9-]+\.)*example\.(org|com))([:/]|$)")
MARKDOWN_LINK = re.compile(r"\]\((https?://[^)\s]+)\)|<(https?://[^>\s]+)>")
HEADERS = {"User-Agent": "SemTS link check (https://github.com/semts-ontology/SemTS)",
           "Accept": "text/html,application/xhtml+xml,text/turtle;q=0.9,*/*;q=0.8"}


def links():
    found = {}
    for path in SOURCES:
        g = Graph().parse(path)
        for p in LINK_PROPERTIES:
            for o in g.objects(None, p):
                if isinstance(o, URIRef) and str(o).startswith("http"):
                    found.setdefault(str(o), path.relative_to(ROOT).as_posix())
    for path in sorted(ROOT.glob("**/*.md")):
        if any(part in {".git", "vendor", "versioned"} for part in path.parts):
            continue
        for m in MARKDOWN_LINK.finditer(path.read_text(encoding="utf-8")):
            url = (m.group(1) or m.group(2)).rstrip(".,;")
            found.setdefault(url, path.relative_to(ROOT).as_posix())
    return {u: src for u, src in found.items() if not SKIP.match(u)}


def resolve(target):
    url = target
    for method in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(target, headers=HEADERS, method=method)
            with urllib.request.urlopen(req, timeout=30) as r:
                return url, r.status, None
        except urllib.error.HTTPError as e:
            # Some servers refuse HEAD or bots; a GET decides
            if method == "HEAD":
                continue
            # 403 and 429 come from sites that block automated requests, not from missing pages
            return url, e.code, None if e.code in (401, 403, 429) else f"HTTP {e.code}"
        except Exception as e:  # noqa: BLE001 - report any network failure
            if method == "HEAD":
                continue
            return url, None, type(e).__name__ + ": " + str(e)[:120]
    return url, None, "no response"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="list the links without requesting them")
    a = ap.parse_args()
    found = links()
    if a.list:
        for url, src in sorted(found.items()):
            print(f"{url}  ({src})")
        print(f"\n{len(found)} links")
        return
    # Links that differ only in their fragment are one request
    pages = {}
    for url, src in found.items():
        pages.setdefault(url.split("#", 1)[0], src)
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(resolve, sorted(pages)))
    broken = [(u, err) for u, _, err in results if err]
    for u, err in broken:
        print(f"FAIL {u}  ({pages[u]}): {err}")
    print(f"\n{len(pages) - len(broken)} of {len(pages)} pages resolve ({len(found)} links)")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
