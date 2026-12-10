"""Search Wikidata for Kazakh garment terms (KZ/RU/EN) and print what each matching item contains.
Usage: python scripts/wikidata_coverage.py   (writes wd_raw.json)
"""
import json, urllib.request, urllib.error, urllib.parse, time
UA={'User-Agent':'KazakhClothingKG/0.1 (thesis research)'}
def get(url):
    for k in range(6):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(5*(k+1)); continue
            raise
    raise RuntimeError('rate limited')
terms={
 'saukele':[('сәукеле','kk'),('саукеле','ru'),('saukele','en')],
 'kimeshek':[('кимешек','kk'),('кимешек','ru'),('kimeshek','en')],
 'shapan':[('шапан','kk'),('чапан','ru'),('chapan','en')],
 'kamzol':[('камзол','kk'),('камзол','ru'),('kamzol','en')],
 'zhaktau':[('жақтау','kk'),('zhaktau','en')],
 'borik':[('бөрік','kk'),('borik','en')],
 'tymak':[('тымақ','kk'),('тымак','ru')],
 'kalpak':[('қалпақ','kk'),('калпак','ru'),('kalpak','en')],
 'takiya':[('тақия','kk'),('такия','ru')],
 'zhelek':[('желек','kk')],
 'beshmet':[('бешпент','kk'),('бешмет','ru'),('beshmet','en')],
 'shekpen':[('шекпен','kk'),('chekmen','en')],
 'kebis':[('кебіс','kk'),('ичиги','ru')],
 'uki':[('үкі','kk')],
 'koshkar_muiz':[('қошқар мүйіз','kk')],
}
found={}
for g,lst in terms.items():
    for t,l in lst:
        q=urllib.parse.urlencode({'action':'wbsearchentities','search':t,'language':l,'uselang':l,'limit':5,'format':'json','strictlanguage':0})
        r=get('https://www.wikidata.org/w/api.php?'+q)
        for s in r.get('search',[]):
            found.setdefault(g,{})[s['id']]=(t,l,s.get('label'),s.get('description'))
        time.sleep(1.5)
ids=sorted({i for d in found.values() for i in d})
data={}
for i in range(0,len(ids),40):
    q=urllib.parse.urlencode({'action':'wbgetentities','ids':'|'.join(ids[i:i+40]),'props':'labels|descriptions|claims|sitelinks','languages':'kk|ru|en','format':'json'})
    data.update(get('https://www.wikidata.org/w/api.php?'+q)['entities'])
json.dump({'found':found,'data':data},open('wd_raw.json','w'),ensure_ascii=False)
for g,d in found.items():
    print('##',g)
    for qid,(t,l,lab,desc) in d.items():
        e=data[qid]
        labs={k:v['value'] for k,v in e.get('labels',{}).items()}
        print(f"  {qid} [{t}@{l}] {labs} | {desc} | claims={sum(len(v) for v in e.get('claims',{}).values())} | P31={[c['mainsnak'].get('datavalue',{}).get('value',{}).get('id') for c in e.get('claims',{}).get('P31',[])]} | sitelinks={len(e.get('sitelinks',{}))}")
