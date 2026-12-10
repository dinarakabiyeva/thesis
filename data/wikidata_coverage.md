# Wikidata coverage of Kazakh traditional clothing

Checked on 9 December 2026 with `scripts/wikidata_coverage.py` (search in Kazakh, Russian and English labels).

**Finding:** core Kazakh garments exist on Wikidata only as thin items with 0–6 statements. None states a material, wearer, occasion, region or meaning together; garment parts and ornaments are absent; and several Kazakh labels are attached to the wrong, more generic concept. This confirms the gap the resource is meant to fill.

## Garments found

| Garment | Wikidata item | Labels (KZ / RU / EN) | Statements | What it says | Problems |
|---|---|---|---|---|---|
| Saukele | [Q4409115](https://www.wikidata.org/wiki/Q4409115) | Сәукеле / Саукеле / saukele | 5 | subclass of female headgear; indigenous to Kazakhs; one image; Commons category | No materials, wearer, occasion, region or meaning; no English Wikipedia article linked; the only image is titled "Dress of a Kyrgyz Woman" |
| Kimeshek | [Q12549225](https://www.wikidata.org/wiki/Q12549225) | Кимешек / Кимешек / Kimeshek | 6 | headgear, women's clothing; made of cotton and silk fabric; culture: Kazakhs | No wearer status (married, after first child), no colour or meaning, no regions |
| Kimeshek ritual | [Q20484525](https://www.wikidata.org/wiki/Q20484525) | Кимешек кигізу / – / – | 0 | Kazakh label only | Not linked to the kimeshek item |
| Shapan | [Q2218510](https://www.wikidata.org/wiki/Q2218510) | Шапан / Чапан / Chapan | 4 | subclass of coat; image is from Bukhara (Uzbekistan) | No materials, no wearer, no status meaning, no Kazakh-specific image |
| Kamzol (Kazakh) | [Q25525148](https://www.wikidata.org/wiki/Q25525148) | Қамзол / – / – | 0 | Kazakh label only | Empty item |
| Kamzol (European) | [Q1723095](https://www.wikidata.org/wiki/Q1723095) | Камзол / Камзол / – | 3 | Russian description: 18th-century men's garment | Kazakh label "Камзол" is attached to the European garment, not the Kazakh women's vest |
| Börik | [Q12537422](https://www.wikidata.org/wiki/Q12537422) | Бөрік / Борик / – | 1 | – | No English label, no description |
| Tymaq | [Q25530992](https://www.wikidata.org/wiki/Q25530992) | Тымақ / Тумак / Tumaq | 4 | subclass of headgear | Image shows a Uyghur headdress |
| Kalpak | [Q1191629](https://www.wikidata.org/wiki/Q1191629) | Қалпақ / колпак / kalpak | 17 | materials, indigenous to Kazakhstan and Bashkortostan, 3 encyclopedia sources | Best-described item; pan-regional, not Kazakh-specific |
| Taqiya | [Q2303744](https://www.wikidata.org/wiki/Q2303744) | Тақия / Арахчын / taqiyah | 5 | skullcap, origin: Arabian Peninsula | Kazakh тақия merged with the Arabic/Muslim skullcap |
| Beshpent | [Q12535356](https://www.wikidata.org/wiki/Q12535356) | Бешпент / – / – | 0 | Kazakh label only | Empty; separate from Russian [Q4086103](https://www.wikidata.org/wiki/Q4086103) and English [Q110281431](https://www.wikidata.org/wiki/Q110281431) items for the same garment |
| Shekpen | [Q2932927](https://www.wikidata.org/wiki/Q2932927) | Шекпен / Кафтан / kaftan | 26 | Generic kaftan, origin Mesopotamia; has Getty AAT and Europeana Fashion IDs | Kazakh шекпен merged with the generic kaftan |
| Kebis | [Q12548524](https://www.wikidata.org/wiki/Q12548524) | Кебіс / Кебис / – | 1 | – | No English label, no description |

## Not found

- **Zhaktau** (жақтау, side pendants of the saukele): the Kazakh word only matches "HTML frame".
- **Üki** (үкі, owl feathers as an ornament): only the bird species (Eurasian eagle-owl).
- **Qoshqar müiiz** (қошқар мүйіз, ram's horn motif): no item.
- **Symbolic meanings** of any garment: no statements.

## Patterns to report

1. **Thin items:** the Kazakh-specific garments have 0–6 statements; the generic concepts they are merged with (kaftan: 26) are much richer.
2. **Wrong equivalences:** Kazakh labels sit on broader or foreign concepts (камзол → European doublet, шекпен → kaftan, тақия → Arabic taqiyah). This is the translation problem in RQ2, visible in the data.
3. **Language gaps:** several items have only a Kazakh label, or Kazakh, Russian and English items for one garment are not linked.
4. **No authority links:** apart from the generic kaftan and kalpak, none of the items link to Getty AAT, Europeana or museum vocabularies.
5. **Images from neighbouring cultures:** the saukele, shapan and tymaq images come from Kyrgyz, Uzbek or Uyghur contexts.
