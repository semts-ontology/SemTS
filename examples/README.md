# Examples

The ten examples shown on the [website](https://semts-ontology.github.io/SemTS/#examples), as Turtle files. They are the source of the website: `tools/build.py` reads them from here.

| File | Shows | Builds on |
|---|---|---|
| [01_segments.ttl](01_segments.ttl) | Segments, nesting and Allen relations, a point segment, column names | |
| [02_segment_knowledge.ttl](02_segment_knowledge.ttl) | Knowledge on individual segments, a linear trend as a group of slope and intercept, with the run and agent that produced it | 01 |
| [03_multi_segment.ttl](03_multi_segment.ttl) | Knowledge about a set of segments, sample indexes and the sampling period | |
| [04_knowledge_groups.ttl](04_knowledge_groups.ttl) | Nested knowledge groups, a medoid as an `xsd:anyURI` value | |
| [05_relations.ttl](05_relations.ttl) | Causal chains and other relations between knowledge items, across segments and with a lag | 01 |
| [06_quality.ttl](06_quality.ttl) | Quality measures, a trained model as referenced knowledge, training and test inputs, and method knowledge grouped as a method configuration | 01 |
| [07_common_context.ttl](07_common_context.ttl) | Common context knowledge with its source document and validity period | 01 |
| [08_provenance.ttl](08_provenance.ttl) | Provenance across three analyses | 01 |
| [09_forecast.ttl](09_forecast.ttl) | Forecasts on artificial segments, with prediction intervals | 04 |
| [10_assessment.ttl](10_assessment.ttl) | Assessing knowledge without changing it: a rejected anomaly | 01 |

Every embedded value states its datatype, and every generation entity names its agent and end time, as the shapes of 1.4.0 require. An example is valid together with the example it builds on. Validate all of them, the application scenarios, the sample data and the negative tests in `tests/invalid/` with

```bash
pip install -r tools/requirements.txt
python tools/validate.py --repository
```

`legacy_1.2.0/examples.svg` is the example diagram of version 1.2.0. It shows algorithms as knowledge generation concepts, which 1.3.0 no longer allows (see [Changes in 1.3.0](https://semts-ontology.github.io/SemTS/ontology/versioned/130/index.html#changes)).
