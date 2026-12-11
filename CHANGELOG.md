# Changelog

All notable changes to the SemTS ontology, shapes, vocabularies and documentation. Versions follow [SemVer 2.0.0](https://semver.org/). For changes up to 1.2.0 see the "Changes from last version" section of the WIDOCO documentation in `ontology/versioned/{version}/`.

## [1.4.0] - 2026-12-11

1.4.0 implements the SemTS 1.4 update specification, which came out of the review of 1.3.0. Item IDs (E = error, S = SHACL, F = feature, N = note) refer to that review. No SemTS term was renamed or removed, but validation is stricter, so data written for 1.3.0 may need the updates in the migration table below. The same table, with examples, is on the website: [Changes in 1.4.0](https://semts-ontology.github.io/SemTS/#changes).

### Added
- Append-only assessments (F09, F11): the relation concept `semts-sv:Rejects`, scope notes saying that Validates, Rejects and Supersedes set the status of their target and that Supports and Contradicts are evidence only. The current status of a knowledge item follows from the latest assessment by `prov:endedAtTime`. Example 10 shows a rejected anomaly.
- PROV-native provenance (F06): `semts:Knowledge` ⊑ `prov:Entity`, `semts:knowledgeGenerationEntity` ⊑ `prov:wasGeneratedBy`, and the chain properties `semts:usedInput` (⊑ `prov:used`) and `semts:derivedFromInput` (⊑ `prov:wasDerivedFrom`).
- Validity periods (F10): `semts:validDuring` with a `time:Interval` whose beginning or end may be open.
- Input roles (F19): `semts:inputRole` and the concepts `semts-gv:InputRole`, `semts-gv:TrainingData`, `semts-gv:TestData` and `semts-gv:ReferenceData`.
- Point segments in time (F16): `semts:inside` (from `time:inside`); `semts:before` and `semts:after` also relate instants (chains through `time:before` and `time:after`).
- Column mapping (F15): `semts:columnName`, and documented conventions for `dimensionPosition`, `datasetRowIndex` and `datasetColumnIndex` (all counted from 0).
- ML-Schema detail (E01, E03, E05): declarations of `mls:Run`, `mls:HyperParameter`, `mls:HyperParameterSetting`, `mls:Implementation`, `mls:Model`, `mls:ModelEvaluation`, `mls:executes`, `mls:hasHyperParameter`, `mls:implements`, `mls:realizes`, `mls:specifiedBy`, and `mlso:hasAlgorithmType` from MLSO. Algorithm suggestions name their algorithm with `mlso:hasAlgorithmType`; settings are `semts:Hyperparameter` items with `mls:specifiedBy`, grouped with the algorithm by `semts-gv:MethodConfiguration`.
- Shapes (E07, E08, S01, S02, S04, E09, F07, F08, F18): Allen relations and OWL-Time relations between indexes are checked against the bounds of the indexes, and both segments must use the same time basis; instants need a position; parts lie within their parent and use its dimensions; every embedded value has exactly one datatype, and its string must fit the XML Schema datatype (lexical checks for numbers, booleans, dates, durations and URIs; other datatypes produce a warning); every generation entity names an agent (`prov:wasAssociatedWith`) and states `prov:endedAtTime` as `xsd:dateTime`, which is required for assessments and a warning otherwise; knowledge from a reasoning activity without inputs should name its source (warning); artificial segments name the run that generated them; titles and descriptions allow one value per language.
- Negative tests (`tests/invalid/`): 13 files that must fail with a named shape, run by `tools/validate.py`.
- Source checks (E01, E14, E16): every reused IRI exists in its source vocabulary (term lists in `tools/reused_terms/`), labels follow local names, and instance IRIs in examples, scenarios, sample data and tests avoid the namespaces of reused vocabularies.
- Competency questions (E04, E05, F06, F09): algorithms and settings suggested for a segment, lineage of a knowledge item, agents and end times, current status, training and test inputs.
- Website: a Modelling patterns page, an Application profiles page (SOSA/SSN, DCAT-AP, ML-Schema/MLSO, and further candidates), a tenth example, updated pictures and architecture diagram (`assets/images/semts_architecture_1.4.0.svg`).
- Declarations of the 25 OWL-Time, DCAT and PROV-O terms that SemTS axioms use, so that the ontology is an OWL 2 DL document on its own, as the vocabulary modules already are. Its imports closure is not OWL 2 DL, because DCAT 3 and PROV-O as published are not (they use Dublin Core terms and some PROV properties both as annotation and as data or object properties); this was already the case in 1.3.0.
- CI: optional reasoner job (ROBOT: OWL 2 DL profile of the ontology without its imports and of each vocabulary module, HermiT consistency and satisfiability) and link-check job.

### Changed
- ML-Schema alignment (E01 to E04): `semts:Hyperparameter` ⊑ `mls:HyperParameterSetting` (the superclass `mls:Hyperparameter` of 1.3.0 does not exist in ML-Schema), `semts:KnowledgeQualityMeasure` ⊑ `mls:ModelEvaluation` (was `mls:EvaluationMeasure`), and `semts:KnowledgeGenerationMethod` ⊑ `mls:Run` (was `mls:Implementation`). Queries for the algorithm of a run follow `(mls:realizes|mls:executes/mls:implements)`.
- Comments of the 13 Allen relations say that a reasoner infers them from the OWL-Time relation between the indexes (E06); the comment of `finishedBy` was wrong. `semts:equals` is symmetric (E18).
- `semts:EmbeddedValue` has exactly one `semts:hasDatatype`; `hasDatatype` accepts QUDT and XML Schema datatypes (S04). `datasetRowIndex`, `datasetColumnIndex` and `dimensionPosition` have the range `xsd:nonNegativeInteger` (E09).
- `semts:title` and `semts:description` have the range `rdfs:Literal` and may carry language tags; `title` is no longer functional (E08).
- `semts:KnowledgeGenerationEntity` needs an agent; the minimum of one `semts:used` moved to `KnowledgeGenerationMethod` and `KnowledgeComparisonMeasure`, so reasoning activities may have no inputs (F07, F08). `KnowledgeGenerationOutput` needs `wasDerivedFrom` only when its entity used inputs.
- `semts:TimeSeriesSegment` needs a distribution unless it is an artificial segment (F18).
- `semts:commonContextKnowledge` has no domain, so that application profiles can attach context knowledge to machines or sites (F05).
- Labels follow local names (E16): `semts:Algorithm` "Algorithm", `semts:Hyperparameter` "Hyperparameter", `datasetRowIndex` "dataset row index", `datasetColumnIndex` "dataset column index".
- The shapes have their own namespace `https://w3id.org/semts/shapes#` (`semts-sh:`) and the version IRI `https://w3id.org/semts/shapes/140` (E15). Severity is set on the shape that reports the result.
- Vocabularies: scope notes for algorithm and hyperparameter suggestions and method configurations (E03, E05), for clusterings and clusters as collections and for linear trends as wholes (N01). All modules carry version 1.4.0.
- Examples, application scenarios and sample data migrated to 1.4.0: datatypes on every value, agents and end times on every activity, method configurations, input roles, sources, a validity period, a cross-segment relation with its lag. Sample data uses IRIs under `https://w3id.org/semts/examples/sample/` (E14).

### Removed
- Declarations of `mls:Hyperparameter` and `mls:EvaluationMeasure`, which 1.3.0 used as superclasses (E01, E02).
- The cardinality restriction "at least one `wasDerivedFrom`" on `KnowledgeGenerationOutput` (replaced by a shape that applies when inputs exist).

### Fixed
- `semts:finishedBy` described the inverse relation (E06).
- The 1.3.0 Allen checks only tested that a matching OWL-Time relation was asserted, not that it held for the timestamps (E07).
- Example 01 counted the time column in `dimensionPosition` (F15). The specification's sample statement "P1 before S2" does not hold for the data of example 01 (P1 lies inside S2); the example states S1 before P1 instead.

### Migration from 1.3.0

| Change | Items | What existing data must do |
| --- | --- | --- |
| Every generation entity names an agent | F08 | Add `prov:wasAssociatedWith`; for an unknown producer, the publishing organisation |
| Assessment activities carry an end time | F08, F09 | Add `prov:endedAtTime` |
| Every embedded value has a datatype that fits its string | S04 | Add `semts:hasDatatype` (QUDT or XML Schema); fix strings that do not fit |
| Instants have a position | S01 | Add a timestamp or numeric position |
| Allen relations match the bounds | E07 | Correct or remove wrong relations |
| Parts lie within their parent | S02 | Correct the index or the `semts:isPartOf` link |
| Suggestions name their algorithm and parameter | E03, E05 | Add `mlso:hasAlgorithmType` and `mls:specifiedBy`; move parameter values into hyperparameter items |
| Artificial segments name their run | F18 | Add `prov:wasGeneratedBy` |
| Generation methods are runs | E04 | Change queries from `mls:implements` on generation entities to `mls:executes/mls:implements` |
| Shapes have new names | E15 | Update tools that refer to shape IRIs |
| Dimension positions count data columns only | F15 | Renumber positions that counted the time column, as example 01 did |
| Reasoning activities need no inputs | F07 | Optionally remove stand-in inputs |
| Integer index types widened; titles may carry language tags; commonContextKnowledge has no domain | E09, E08, F05 | Nothing |

### Deferred
E10 (HTML for versioned w3id IRIs), E11 (dereferenceable shapes and creator IRIs), E13 (requirements update), E17 (KnowledgeComparisonMeasure), S03 (class and vocabulary match), S05 (TRS checks for numeric positions), F14 (sample-index clocks), and F04/F05 (SOSA bridge, context knowledge on machines) for the SOSA/SSN application profile.

## [1.3.0] - 2026-11-18

How to update data written for 1.2.0, the deprecated concepts and the term-by-term comparison with 1.2.0 are on the website: [Changes in 1.3.0](https://semts-ontology.github.io/SemTS/#changes).

### Added
- `semts:KnowledgeRelation` with `DirectedKnowledgeRelation` and `UndirectedKnowledgeRelation`, and the properties `knowledgeRelationParticipant`, `knowledgeRelationSource` and `knowledgeRelationTarget`.
- `semts:CommonContextKnowledge` and `semts:commonContextKnowledge` for knowledge that holds for a machine, process or site rather than for a stretch of data.
- `semts:correspondingOwlTimeRelation`, relating each Allen relation to the OWL-Time relation it is derived from.
- Restrictions: every knowledge item has exactly one `knowledgeGenerationEntity`. Every `KnowledgeGenerationOutput` has output knowledge, an input it was derived from and a generating entity. Every `KnowledgeGenerationInput` references data or knowledge.
- Ontology metadata: `dcterms:bibliographicCitation`, `dcterms:references`, the author as a `foaf:Person` individual, `xsd:date` dates.
- Vocabularies: knowledge generation (`semts-gv`, with a Method Knowledge branch for `semts:MethodKnowledge`, `semts:Algorithm` and `semts:Hyperparameter`), quality measures (`semts-qv`), and two example extensions: a feature catalogue for data knowledge (`semts-dfx`) and a manufacturing module for scenario knowledge (`semts-msv`).
- `semts-dfx:LinearTrend` for the remaining statistics of a linear trend (p-value, r value, standard error).
- SHACL: shapes graph header with version and licence, and checks for `segmentKnowledge`, `multiSegmentKnowledge`, segment titles and descriptions, and `knowledgeQualityMeasure`.
- Nine Turtle examples (`examples/`), a website generated from the sources (`tools/build.py`) with the specification, an embedded WebVOWL graph, sections on AI agents and on reports written by language models, and a contact page, JSON-LD and N-Triples serialisations, `tools/validate.py`, `tools/check_sources.py` and a GitHub workflow running them.

### Changed
- QUDT references use the QUDT 2/3 schema namespace `http://qudt.org/schema/qudt/`.
- `semts:ReferencedValue` is a subclass of `dcat:Resource` (was `dcat:Dataset`).
- Imports use the ontology IRIs of OWL-Time, DCAT and PROV-O.
- `semts:title` and `semts:description` may also describe segments and values.
- Labels: `hasUnit` "has unit", `hasDatatype` "has datatype". Language tags and comments added where missing. `rdfs:isDefinedBy` of reused classes points to the defining vocabulary.
- Shapes: "exactly one value" also enforces at most one, and the SPARQL constraints for multi-segment knowledge and segment relations accept subclasses. `hasUnit` and `hasDatatype` accept QUDT unit and datatype IRIs without the QUDT graph being loaded, or instances of `qudt:Unit` and `qudt:Datatype`.
- Vocabulary concepts are `skos:Concept`s and `semts:KnowledgeConcept`s (were `owl:NamedIndividual`s). Each module declares the SKOS, Dublin Core, VANN and ADMS terms it uses, so that it is an OWL 2 DL document on its own, and carries the release version. Concrete data knowledge features moved to the feature extension with unchanged IRIs. Preferred labels of ten published concepts changed (see the migration guide).
- Feature hierarchy: matrix profile summary and query similarity count are structural properties (were filed under distance and similarity, which are segment relations). Partial autocorrelation and AR coefficients are temporal dependence properties.
- The documentation of the current version is part of the website, and `ontology/current/index.html` forwards to it.

### Deprecated
- `semts-sv:ProductionCycleStart`, `semts-sv:ProductionCycleComplete`, `semts-sv:ToolWearState`.

### Removed
- Allen relations are no longer sub-properties of the OWL-Time interval relations (this made the RBox irregular in OWL 2 DL and typed segments as intervals).
- `semts:isPartOf` is no longer irreflexive (not allowed for a transitive property in OWL 2 DL).
- `TimeSeriesSegment` no longer requires a data dimension. The shapes require one when data knowledge is attached.
- Declarations of `owl:imports`, `owl:priorVersion` and `owl:versionIRI` as annotation properties, and the unused WIDOCO annotation property.
- The WIDOCO copy of 1.2.0 under `ontology/current/` (it remains in `ontology/versioned/120/`).

### Fixed
- `vocab_data_knowledge.ttl` of 1.2.0 was not valid Turtle (`skos:broader ::Correlation`).
- `rdfs:seeAlso` with literal objects.
- Scenario and sample data, competency questions and the runner were updated for 1.3.0 and validate against the shapes.

## [1.2.0] - 2025-12-04
See `ontology/versioned/120/index.html`.

## [1.1.0] - 2025-08-04
See `ontology/versioned/110/index.html`.

## [1.0.1] - 2025-05-13
See `ontology/versioned/101/index.html`.

## [0.5.1] - 2025-04-25
See `ontology/versioned/051/index.html`.
