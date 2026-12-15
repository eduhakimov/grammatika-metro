# Lingvix tests.json (Book 1-4) -> testmaster.json (siqilgan). Ishlatish: python tools/build_testmaster.py <tests.json>
import json,sys
src=sys.argv[1]
BOOKS=["Book 1","Book 2","Book 3","Book 4"]
d=json.load(open(src,encoding="utf8"))
out=[]
for bi,b in enumerate(BOOKS):
    for x in d:
        if x["book"]!=b: continue
        qs=[]
        for q in x["questions"]:
            o=q.get("options") or q.get("match_options")
            if q.get("options"): k,ks=0,list(o); a=ks.index(q["answer"]); op=[o[c] for c in ks]
            elif q.get("type")=="matching": k,ks=2,list(o); a=ks.index(q["answer"]); op=[o[c] for c in ks]
            else: k,op,a=1,0,q["answer"]
            qs.append([q["q"],q.get("stem") or "",k,op,a])
        t={"b":bi,"t":x["label"],"q":qs}
        if x.get("part"): t["p"]=x["part"]
        if x.get("level"): t["l"]=x["level"]
        if x.get("passages"): t["x"]=[[p["text"],p.get("blanks",[])] for p in x["passages"]]
        out.append(t)
json.dump({"books":BOOKS,"tests":out},open("testmaster.json","w",encoding="utf8"),ensure_ascii=False,separators=(",",":"))

# ---- darslar bilan moslash: test nomidagi kalit so'zlar -> Metro bekatlari (src/tmap.js) ----
import re,collections
PR=["pres-simple","pres-cont","ps-vs-pc","pres-perfect","pres-perf-cont"]
PA=["past-simple","past-cont","pp-vs-ps","past-perfect","past-perf-cont","used-to"]
FU=["will","going-to","fut-compare","fut-cont","fut-perfect"]
MO=["can-could","must-have-to","should","may-might"]
PS=["passive-basic","passive-tenses"]
PP=["prep-time","prep-place"]
RULES=[  # (test nomiga mos regex, [bekatlar]); faqat Book 1 B va C qismlari (mavzuli testlar)
 (r"^Tenses - Passives",PS+["ps-vs-pc","pp-vs-ps"]),
 (r"^Pronouns - adverbs",["adverbs","comparison"]),
 (r"^Clauses",["relative","linkers"]),
 (r"^Modals|Test \d+: Modals",MO),
 (r"^Prepositions|Test \d+: Prepositions",PP),
 (r"^Gerund - infinitive|Infinitive - Gerund",["gerund-inf"]),
 (r"Articles",["articles"]),
 (r"Present Tenses",PR),(r"Future Tenses",FU),(r"Past Tenses",PA),
 (r"Mixed Tenses",["ps-vs-pc","pp-vs-ps","fut-compare"]),
 (r"Conditionals - Type 3",["cond-3"]),
 (r"Conditionals - Mixed",["cond-0-1","cond-2","cond-3","wish"]),
 (r"Comparatives",["comparison"]),
 (r"Passive voice",PS),
 (r"Indirect speech",["rep-statements","rep-questions"]),
 (r"When - While",["linkers"]),
 (r"Questions tags",["tag-questions"]),
]
tm=collections.OrderedDict()
for i,t in enumerate(out):
    if t["b"]!=0 or t.get("p") not in ("B","C"): continue
    for rx,ls in RULES:
        if re.search(rx,t["t"]):
            nm=re.sub(r"^Test \d+: ","",t["t"]).replace(" (Elementary / Pre-Intermediate)"," · Elementary").replace(" (Intermediate / Upper-Intermediate)"," · Intermediate")
            for l in ls: tm.setdefault(l,[]).append([i,nm])
            break
js="/* avto: tools/build_testmaster.py. Bekat -> Test Master testlari (indekslar testmaster.json bo'yicha) */\nconst TMAP="+json.dumps(tm,separators=(",",":"))+";\n"
open("src/tmap.js","w",encoding="utf8").write(js)
for l,v in tm.items(): print(l,len(v))
print("testli bekatlar:",len(tm),"| bog'langan testlar:",len({x[0] for v in tm.values() for x in v}))
