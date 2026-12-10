# Kazakh Traditional Clothing Knowledge Graph

A multilingual (Kazakh, Russian, English) ontology and knowledge graph for representing traditional clothing as cultural heritage, with Kazakh clothing as the case study and the **saukele** as the running example.

Part of the Master's thesis *A Neuro-Symbolic Approach to the Representation and Interpretation of Traditional Clothing as Cultural Heritage: A Study on Kazakh Clothing* (DHDK, University of Bologna).

| | |
|---|---|
| Status | Under development (v0.2.0, draft) |
| Author | Dinara Kabiyeva |
| Supervisors | Prof. Aldo Gangemi; Anna Sofia (co-supervisor) |
| Licence | Data and ontology: CC BY 4.0 · Code: MIT (to confirm) |
| DOI | To be assigned on Zenodo |

## Repository structure

```
ontology/kzc.ttl                 Ontology (OWL, Turtle)
kg/kg.ttl                        Knowledge graph, generated from the CSV files (do not edit by hand)
data/sources.csv                 Sources: one row per source
data/facts.csv                   Facts: one row per fact per source
data/wikidata_coverage.md        What Wikidata has on Kazakh garments (and what it lacks)
queries/competency_questions.md  What the KG must be able to answer
queries/cq_examples.rq           Example SPARQL queries over the KG
queries/wikidata_coverage.rq     Query to check Kazakh garments on Wikidata
scripts/csv_to_ttl.py            Builds kg/kg.ttl from data/facts.csv and data/sources.csv
scripts/check.py                 Loads everything, shows progress and runs the example queries
scripts/wikidata_coverage.py     Searches Wikidata for the garment terms in KZ/RU/EN
```

## Key modelling choices

- **Garment type vs. object.** `kzc:GarmentType` is the concept (the saukele in general); `kzc:Garment` is a concrete object, e.g. in a museum.
- **Symbolic meanings as interpretations.** A `kzc:Interpretation` links an element (garment, part, ornament, material, colour) to a `kzc:SymbolicMeaning`, with a certainty level (`attested`, `possible`, `contested`), a source, and optionally a period. Several, even conflicting, meanings can coexist.
- **Provenance per fact.** Every fact is also stored as a `kzc:SourcedStatement` pointing to its source and quote, so we can count how many sources support each fact and compare them.
- **Multilinguality.** Every concept has labels in `@kk`, `@ru`, `@en`, plus `kzc:plainExplanation` for non-experts and `kzc:translationNote` for terms without an equivalent.
- **Reuse.** Classes are aligned with CIDOC-CRM and SKOS; links to Wikidata and Getty AAT via `skos:exactMatch` / `skos:closeMatch`.

## Run

```bash
pip3 install rdflib
python3 scripts/csv_to_ttl.py   # rebuild the KG from the CSV files
python3 scripts/check.py        # progress per garment + example queries
```

## How to add data

1. Add the source to `data/sources.csv` with a new id (S15, S16, ...).
2. Add one row per fact to `data/facts.csv`. The same fact from two sources = two rows.
   - `property`: wearer, occasion, material, colour, technique, part, ornament, region, period, followed_by, meaning, label, alt_label, explanation, translation_note, wikidata
   - `meaning` rows also need `element` (what carries the meaning) and `certainty` (attested / possible / contested).
   - Fill `value_en`, `value_ru`, `value_kk` where you can; `page_or_quote` keeps the evidence.
3. Run `python3 scripts/csv_to_ttl.py`. It lists any row it could not read and why.

Tip: edit the CSV files in Google Sheets and download as CSV (UTF-8) to keep Kazakh and Russian letters intact.

## How to cite

Kabiyeva, D. (2027). *Kazakh Traditional Clothing Knowledge Graph* (Version 0.1.0) [Data set]. Zenodo. DOI to be added.

## Contact

Dinara Kabiyeva – open an issue in this repository.
