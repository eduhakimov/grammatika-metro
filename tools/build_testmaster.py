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
