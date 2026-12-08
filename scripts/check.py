"""Load the ontology and the sample KG, report basic stats, and run the example queries.

Usage:  python scripts/check.py
Needs:  pip install rdflib
"""
from pathlib import Path
from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent

g = Graph()
g.parse(ROOT / "ontology" / "kzc.ttl", format="turtle")
n_onto = len(g)
g.parse(ROOT / "kg" / "sample.ttl", format="turtle")
print(f"Ontology triples: {n_onto}  |  total with sample KG: {len(g)}")

PREFIXES = """
PREFIX kzc:  <https://w3id.org/kzc/ontology#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX dct:  <http://purl.org/dc/terms/>
"""

QUERIES = {
    "CQ3 Materials of the saukele": """
        SELECT ?en ?ru ?kk WHERE {
          ?g skos:prefLabel "saukele"@en ; kzc:madeOf ?m .
          ?m skos:prefLabel ?en FILTER(LANG(?en)="en")
          ?m skos:prefLabel ?ru FILTER(LANG(?ru)="ru")
          ?m skos:prefLabel ?kk FILTER(LANG(?kk)="kk")
        }""",
    "CQ5 What follows the saukele": """
        SELECT ?next WHERE {
          ?g skos:prefLabel "saukele"@en ; kzc:followedBy ?n .
          ?n skos:prefLabel ?next FILTER(LANG(?next)="en")
        }""",
    "CQ11 Meanings with certainty and source": """
        SELECT ?element ?meaning ?certainty ?source WHERE {
          ?i a kzc:Interpretation ; kzc:interprets ?e ; kzc:assignsMeaning ?m ;
             kzc:hasCertainty ?c ; kzc:supportedBy ?s .
          ?e skos:prefLabel ?element FILTER(LANG(?element)="en")
          ?m skos:prefLabel ?meaning FILTER(LANG(?meaning)="en")
          ?c rdfs:label ?certainty FILTER(LANG(?certainty)="en")
          ?s dct:title ?source
        }""",
    "Coverage: missing labels per language": """
        SELECT ?concept (GROUP_CONCAT(?lang; separator=",") AS ?langs) WHERE {
          ?concept skos:prefLabel ?l . BIND(LANG(?l) AS ?lang)
        } GROUP BY ?concept HAVING (COUNT(DISTINCT ?lang) < 3)""",
}

for title, q in QUERIES.items():
    print(f"\n== {title} ==")
    rows = list(g.query(PREFIXES + q))
    if not rows:
        print("  (no results)")
    for row in rows:
        print("  " + " | ".join(str(v) for v in row))
