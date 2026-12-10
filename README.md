# Kazakh Traditional Clothing Knowledge Graph

A multilingual (Kazakh, Russian, English) ontology and knowledge graph for representing traditional clothing as cultural heritage, with Kazakh clothing as the case study and the **saukele** as the running example.

Part of the Master's thesis *A Neuro-Symbolic Approach to the Representation and Interpretation of Traditional Clothing as Cultural Heritage: A Study on Kazakh Clothing* (DHDK, University of Bologna).

| | |
|---|---|
| Status | Under development (v0.1.0, draft) |
| Author | Dinara Kabiyeva |
| Supervisors | Prof. Aldo Gangemi; Anna Sofia (co-supervisor) |
| Licence | Data and ontology: CC BY 4.0 · Code: MIT (to confirm) |
| DOI | To be assigned on Zenodo |

## Repository structure

```
ontology/kzc.ttl                 Ontology (OWL, Turtle)
kg/sample.ttl                    Sample knowledge graph (test data, to be replaced)
data/sources.csv                 Source survey: one row per source
data/wikidata_coverage.md        What Wikidata has on Kazakh garments (and what it lacks)
queries/competency_questions.md  What the KG must be able to answer
queries/cq_examples.rq           Example SPARQL queries over the KG
queries/wikidata_coverage.rq     Query to check Kazakh garments on Wikidata
scripts/check.py                 Loads everything and runs the example queries
scripts/wikidata_coverage.py     Searches Wikidata for the garment terms in KZ/RU/EN
```

## Key modelling choices

- **Garment type vs. object.** `kzc:GarmentType` is the concept (the saukele in general); `kzc:Garment` is a concrete object, e.g. in a museum.
- **Symbolic meanings as interpretations.** A `kzc:Interpretation` links an element (garment, part, ornament, material, colour) to a `kzc:SymbolicMeaning`, with a certainty level (`attested`, `possible`, `contested`), a source, and optionally a period. Several, even conflicting, meanings can coexist.
- **Multilinguality.** Every concept has labels in `@kk`, `@ru`, `@en`, plus `kzc:plainExplanation` for non-experts and `kzc:translationNote` for terms without an equivalent.
- **Reuse.** Classes are aligned with CIDOC-CRM and SKOS; links to Wikidata and Getty AAT via `skos:exactMatch` / `skos:closeMatch`.

## Run

```bash
pip install rdflib
python scripts/check.py
```

## How to cite

Kabiyeva, D. (2027). *Kazakh Traditional Clothing Knowledge Graph* (Version 0.1.0) [Data set]. Zenodo. DOI to be added.

## Contact

Dinara Kabiyeva – open an issue in this repository.
