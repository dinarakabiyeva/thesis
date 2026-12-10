"""Load the ontology and the knowledge graph, report coverage, and run example queries.

Usage:  python scripts/csv_to_ttl.py   (rebuild kg/kg.ttl from the CSV files)
        python scripts/check.py
Needs:  pip install rdflib
"""
from pathlib import Path
from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent
TARGET_SOURCES = 15

g = Graph()
g.parse(ROOT / "ontology" / "kzc.ttl", format="turtle")
n_onto = len(g)
g.parse(ROOT / "kg" / "kg.ttl", format="turtle")
print(f"Ontology triples: {n_onto}  |  total with KG: {len(g)}")

PREFIXES = """
PREFIX kzc:  <https://w3id.org/kzc/ontology#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX dct:  <http://purl.org/dc/terms/>
"""

QUERIES = {
    f"Progress: distinct sources per garment (target {TARGET_SOURCES})": """
        SELECT ?garment (COUNT(DISTINCT ?s) AS ?sources) WHERE {
          ?g a kzc:GarmentType ; kzc:supportedBy ?s .
          ?g skos:prefLabel ?garment FILTER(LANG(?garment)="en")
        } GROUP BY ?garment ORDER BY DESC(?sources)""",
    "Facts and how many sources support each": """
        SELECT ?garment ?property ?value (COUNT(DISTINCT ?s) AS ?n) WHERE {
          ?f a kzc:SourcedStatement ; rdf:subject ?g ; rdf:predicate ?p ; rdf:object ?v ; kzc:supportedBy ?s .
          ?g skos:prefLabel ?garment FILTER(LANG(?garment)="en")
          ?v skos:prefLabel ?value FILTER(LANG(?value)="en")
          ?p rdfs:label ?property FILTER(LANG(?property)="en")
        } GROUP BY ?garment ?property ?value ORDER BY ?garment ?property""",
    "CQ3 Materials of the saukele (KZ / RU / EN)": """
        SELECT ?kk ?ru ?en WHERE {
          ?g skos:prefLabel "saukele"@en ; kzc:madeOf ?m .
          OPTIONAL { ?m skos:prefLabel ?kk FILTER(LANG(?kk)="kk") }
          OPTIONAL { ?m skos:prefLabel ?ru FILTER(LANG(?ru)="ru") }
          OPTIONAL { ?m skos:prefLabel ?en FILTER(LANG(?en)="en") }
        }""",
    "CQ11 Meanings, certainty and source": """
        SELECT ?garment ?element ?meaning ?certainty ?source WHERE {
          ?i a kzc:Interpretation ; kzc:aboutGarment ?g ; kzc:interprets ?e ;
             kzc:assignsMeaning ?m ; kzc:hasCertainty ?c ; kzc:supportedBy ?s .
          ?g skos:prefLabel ?garment FILTER(LANG(?garment)="en")
          ?m skos:prefLabel ?meaning FILTER(LANG(?meaning)="en")
          ?c rdfs:label ?certainty FILTER(LANG(?certainty)="en")
          ?s dct:identifier ?source
          BIND(REPLACE(STR(?e), "^.*/", "") AS ?element)
        }""",
    "Gaps: values without a label in all three languages": """
        SELECT ?concept (GROUP_CONCAT(DISTINCT ?lang; separator=",") AS ?has) WHERE {
          ?concept skos:prefLabel ?l . BIND(LANG(?l) AS ?lang)
        } GROUP BY ?concept HAVING (COUNT(DISTINCT ?lang) < 3)""",
}

for title, q in QUERIES.items():
    print(f"\n== {title} ==")
    rows = list(g.query(PREFIXES + q))
    if not rows:
        print("  (none)")
    for row in rows:
        print("  " + " | ".join(str(v).replace("https://w3id.org/kzc/resource/", "") for v in row))
