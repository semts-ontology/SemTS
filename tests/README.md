# Negative tests

Each file in `invalid/` is data that must **not** validate. `tools/validate.py --repository` validates every file and fails if a file conforms, or if a shape it expects reports no result.

Each file starts with comment lines that the validator reads:

```turtle
# Negative test (S04): an embedded value without datatype.
# expect: semts-sh:EmbeddedValueShape
# with: examples/01_segments.ttl
```

- `# expect:` a shape IRI (prefixed with `semts-sh:`); a file may list several, one per line, and each of them must report at least one violation. A result counts for a shape when the shape is its `sh:sourceShape` or owns the property shape that reported it.
- `# with:` optional files, relative to the repository root, that are loaded together with the test, for example the example a test modifies.

The item IDs in the first line refer to the SemTS 1.4 update specification (see [CHANGELOG.md](../CHANGELOG.md)). To add a test, copy the closest file, change the data so that exactly one rule is broken, and run the validator.
