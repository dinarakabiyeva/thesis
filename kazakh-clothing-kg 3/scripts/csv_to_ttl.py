"""Convert data/facts.csv + data/sources.csv into the knowledge graph kg/kg.ttl.

Usage:   python scripts/csv_to_ttl.py
Needs:   pip install rdflib

Each row of facts.csv is one fact taken from one source. The same fact from
several sources = several rows (this is how sources are counted per fact).

Columns of facts.csv
  garment        short id of the garment type, lowercase, e.g. saukele
  property       one of the keys in PROPERTIES below
  value_en/ru/kk the value in each language (fill what you have; EN is the id)
  element        only for property=meaning: what carries the meaning
                 (the garment itself, a part, ornament, material or colour)
  certainty      only for property=meaning: attested | possible | contested
  period         optional: period in which the fact or meaning holds
  source_id      id from sources.csv (required)
  page_or_quote  page number or short quote supporting the fact
  notes          free text, not exported
"""
import csv
import re
import sys
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCTERMS, RDF, RDFS, SKOS, XSD

ROOT = Path(__file__).resolve().parent.parent
KZC = Namespace("https://w3id.org/kzc/ontology#")
KZ = Namespace("https://w3id.org/kzc/resource/")
SRC = Namespace("https://w3id.org/kzc/source/")
WD = Namespace("http://www.wikidata.org/entity/")
LANGS = {"value_en": "en", "value_ru": "ru", "value_kk": "kk"}

# property -> (ontology property, class of the value)
PROPERTIES = {
    "wearer": (KZC.wornBy, KZC.WearerCategory),
    "occasion": (KZC.wornAt, KZC.Occasion),
    "material": (KZC.madeOf, KZC.Material),
    "technique": (KZC.usesTechnique, KZC.Technique),
    "colour": (KZC.hasColour, KZC.Colour),
    "part": (KZC.hasPart, KZC.GarmentPart),
    "ornament": (KZC.hasOrnament, KZC.Ornament),
    "region": (KZC.associatedWithRegion, KZC.Region),
    "period": (KZC.datedTo, KZC.Period),
    "followed_by": (KZC.followedBy, KZC.GarmentType),
}
TEXT_PROPERTIES = {"label": SKOS.prefLabel, "alt_label": SKOS.altLabel,
                   "explanation": KZC.plainExplanation, "translation_note": KZC.translationNote}
SPECIAL = {"meaning", "wikidata"}
CERTAINTY = {"attested", "possible", "contested"}


def slug(text: str) -> str:
    s = re.sub(r"[^\w]+", "_", text.strip().lower(), flags=re.UNICODE).strip("_")
    return s or "unnamed"


def add_labels(g, node, row):
    for col, lang in LANGS.items():
        if row.get(col, "").strip():
            g.add((node, SKOS.prefLabel, Literal(row[col].strip(), lang=lang)))


def main():
    g = Graph()
    for p, ns in [("kzc", KZC), ("kz", KZ), ("src", SRC), ("wd", WD), ("skos", SKOS), ("dct", DCTERMS)]:
        g.bind(p, ns)
    problems = []

    # ---- sources ----
    sources = {}
    with open(ROOT / "data" / "sources.csv", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            sid = row["id"].strip()
            if not sid:
                continue
            s = SRC[sid]
            sources[sid] = s
            g.add((s, RDF.type, KZC.Source))
            g.add((s, DCTERMS.identifier, Literal(sid)))
            if row["title"]:
                g.add((s, DCTERMS.title, Literal(row["title"])))
            for a in filter(None, (x.strip() for x in row["author"].split(";"))):
                g.add((s, DCTERMS.creator, Literal(a)))
            if row["year"]:
                g.add((s, DCTERMS.date, Literal(row["year"], datatype=XSD.gYear)))
            if row["source_type"]:
                g.add((s, KZC.sourceType, Literal(row["source_type"])))
            for lang in filter(None, (x.strip() for x in row["language"].split(";"))):
                g.add((s, DCTERMS.language, Literal(lang)))
            if row["url"]:
                g.add((s, DCTERMS.source, URIRef(row["url"].strip())))
            if row["licence"]:
                g.add((s, DCTERMS.rights, Literal(row["licence"])))

    # ---- facts ----
    n_facts = 0
    with open(ROOT / "data" / "facts.csv", encoding="utf-8-sig") as f:
        for i, row in enumerate(csv.DictReader(f), start=2):  # row 1 = header
            row = {k: (v or "").strip() for k, v in row.items()}
            if not row["garment"]:
                continue
            prop = row["property"]
            sid = row["source_id"]
            if sid not in sources:
                problems.append(f"row {i}: unknown source_id '{sid}' (add it to sources.csv)")
                continue
            if not any(row[c] for c in LANGS):
                problems.append(f"row {i}: no value in value_en / value_ru / value_kk")
                continue
            garment = KZ[slug(row["garment"])]
            g.add((garment, RDF.type, KZC.GarmentType))
            g.add((garment, KZC.supportedBy, sources[sid]))
            fact = KZ[f"fact_{i - 1:04d}"]

            if prop in TEXT_PROPERTIES:
                for col, lang in LANGS.items():
                    if row[col]:
                        g.add((garment, TEXT_PROPERTIES[prop], Literal(row[col], lang=lang)))
                continue  # labels/explanations: source kept on the garment only

            if prop == "wikidata":
                qid = row["value_en"]
                if not re.fullmatch(r"Q\d+", qid):
                    problems.append(f"row {i}: wikidata value must look like Q12345, got '{qid}'")
                    continue
                g.add((garment, SKOS.closeMatch, WD[qid]))
                continue

            if prop == "meaning":
                if row["certainty"] not in CERTAINTY:
                    problems.append(f"row {i}: certainty must be one of {sorted(CERTAINTY)}")
                    continue
                meaning = KZ[slug(row["value_en"] or row["value_ru"] or row["value_kk"])]
                g.add((meaning, RDF.type, KZC.SymbolicMeaning))
                add_labels(g, meaning, row)
                element = KZ[slug(row["element"] or row["garment"])]
                interp = KZ[f"interp_{i - 1:04d}"]
                g.add((interp, RDF.type, KZC.Interpretation))
                g.add((interp, KZC.interprets, element))
                g.add((interp, KZC.assignsMeaning, meaning))
                g.add((interp, KZC.hasCertainty, KZC[row["certainty"]]))
                g.add((interp, KZC.supportedBy, sources[sid]))
                g.add((interp, KZC.aboutGarment, garment))
                if row["period"]:
                    period = KZ[slug(row["period"])]
                    g.add((period, RDF.type, KZC.Period))
                    g.add((interp, KZC.validInPeriod, period))
                if row["page_or_quote"]:
                    g.add((interp, KZC.quote, Literal(row["page_or_quote"])))
                n_facts += 1
                continue

            if prop not in PROPERTIES:
                allowed = sorted(list(PROPERTIES) + list(TEXT_PROPERTIES) + list(SPECIAL))
                problems.append(f"row {i}: unknown property '{prop}'. Allowed: {', '.join(allowed)}")
                continue

            predicate, cls = PROPERTIES[prop]
            value = KZ[slug(row["value_en"] or row["value_ru"] or row["value_kk"])]
            g.add((value, RDF.type, cls))
            add_labels(g, value, row)
            g.add((garment, predicate, value))
            # provenance of this single fact (RDF reification)
            g.add((fact, RDF.type, KZC.SourcedStatement))
            g.add((fact, RDF.subject, garment))
            g.add((fact, RDF.predicate, predicate))
            g.add((fact, RDF.object, value))
            g.add((fact, KZC.supportedBy, sources[sid]))
            if row["page_or_quote"]:
                g.add((fact, KZC.quote, Literal(row["page_or_quote"])))
            if row["period"]:
                period = KZ[slug(row["period"])]
                g.add((period, RDF.type, KZC.Period))
                g.add((fact, KZC.validInPeriod, period))
            n_facts += 1

    out = ROOT / "kg" / "kg.ttl"
    g.serialize(out, format="turtle")
    print(f"Wrote {out.relative_to(ROOT)}: {len(g)} triples, {n_facts} sourced facts, {len(sources)} sources")
    if problems:
        print(f"\n{len(problems)} row(s) skipped:")
        for p in problems:
            print("  - " + p)
        sys.exit(1)


if __name__ == "__main__":
    main()
