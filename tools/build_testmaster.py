# Lingvix tests.json (Book 1-4) -> testmaster.json (siqilgan). Ishlatish: python tools/build_testmaster.py <tests.json>
import json,sys,re,collections
src=sys.argv[1]
BOOKS=["Book 1","Book 2","Book 3","Book 4"]
d=json.load(open(src,encoding="utf8"))
out=[];SKIP=[0,0]
for bi,b in enumerate(BOOKS):
    for x in d:
        if x["book"]!=b: continue
        qs=[]
        blanks={n for pp in x.get("passages",[]) for n in pp.get("blanks",[])}
        cl=lambda v: re.sub(r"\s+"," ",str(v).replace(chr(92),"/")).strip()
        for q in x["questions"]:
            stem=cl(q.get("stem") or "")
            if not stem and q["q"] not in blanks: SKIP[0]+=1; continue   # matni yo'q savol: o'qib bo'lmaydi
            o=q.get("options") or q.get("match_options")
            if q.get("options"): k,ks=0,list(o); a=ks.index(q["answer"]); op=[cl(o[c]) for c in ks]
            elif q.get("type")=="matching": k,ks=2,list(o); a=ks.index(q["answer"]); op=[cl(o[c]) for c in ks]
            else: k,op,a=1,0,cl(q["answer"])
            qs.append([q["q"],stem,k,op,a])
        if len(qs)<3: SKIP[1]+=1; continue
        t={"b":bi,"t":x["label"],"q":qs}
        if x.get("part"): t["p"]=x["part"]
        if x.get("level"): t["l"]=x["level"]
        if x.get("passages"): t["x"]=[[cl(p["text"]),p.get("blanks",[])] for p in x["passages"]]
        out.append(t)
print("tashlab yuborildi: matnsiz savol",SKIP[0],"| juda qisqa test",SKIP[1])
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

# savol darajasidagi kalit so'zlar (JS ham ishlatadi): matn = savol + " | " + variantlar " | " bilan
LRX={
 "to-be":r"\| (am|is|are|isn't|aren't) \|","have-got":r"\b(has|have|hasn't|haven't) got\b",
 "there-is":r"\bthere (is|are|was|were|isn't|aren't)\b|\b(is|are) there\b",
 "questions":r"\| (what|where|when|who|whose|why|how|which)( many| much| long| often| old| far)? \|",
 "countable":r"\| (much|many|a few|few|a little|little|some|any)( of)? \|",
 "articles":r"\| (a|an|the|-|–) \|",
 "comparison":r"\b(more|most) [a-z]+|\b[a-z]+er than\b|\bthe [a-z]+est\b|\bas [a-z]+ as\b",
 "passive-basic":r"\b(is|are|was|were|be|been|being) (made|done|given|written|built|known|taken|sold|found|seen|[a-z]+ed)\b",
 "cond-0-1":r"\bif\b.*\bwill\b|\bwill\b.*\bif\b",
 "cond-2":r"\bwould\b.*\bif\b|\bif\b.*\bwere\b|\bif\b.*\bwould\b",
 "cond-3":r"\bwould have\b|\bif\b.*\bhad\b",
 "wish":r"\bwish(ed)?\b|\bif only\b",
 "rep-statements":r"\b(said|told|asked) (that|me|him|her|them|if|whether)\b",
 "tag-questions":r"\b(isn't|aren't|don't|doesn't|didn't|won't|can't|haven't|hasn't|wasn't|shouldn't) (it|he|she|they|you|we|I)\b",
 "gerund-inf":r"\b(enjoy|avoid|mind|stop|keep|finish|suggest|consider|manage|decide|refuse|promise)\b",
 "relative":r"\| (who|which|that|whose|where|whom) \|",
 "linkers":r"\| (although|however|but|because|so|despite|in spite of|while|whereas|unless|though|therefore|as a result|when|until|as soon as) \|",
 "pres-cont":r"\b(am|is|are) [a-z]+ing\b","pres-perfect":r"\b(has|have) (been|gone|done|seen|written|made|taken|eaten|given|[a-z]+ed)\b",
 "past-cont":r"\b(was|were) [a-z]+ing\b","past-perfect":r"\bhad (been|gone|done|seen|written|made|taken|eaten|given|[a-z]+ed)\b",
 "will":r"\bwill [a-z]+\b","going-to":r"\b(am|is|are) going to\b","fut-cont":r"\bwill be [a-z]+ing\b",
 "fut-perfect":r"\bwill have [a-z]+\b","used-to":r"\bused to\b|\bget used\b",
 "pres-perf-cont":r"\b(has|have) been [a-z]+ing\b","past-perf-cont":r"\bhad been [a-z]+ing\b",
 "past-simple":r"\byesterday\b|\blast (week|year|night|month|summer)\b|\b(two|three|ten|five|a few) (days|years|weeks|months) ago\b",
 "pres-simple":r"\b(always|usually|often|never|sometimes|every (day|week|morning)) \b",
 "must-have-to":r"\b(must|mustn't|have to|has to|don't have to|doesn't have to)\b","should":r"\b(should|shouldn't|ought to|had better)\b",
 "can-could":r"\b(can|can't|could|couldn't|able to)\b","may-might":r"\b(might|may|must be|can't be)\b",
 "prep-time":r"\b(monday|sunday|saturday|morning|evening|night|weekend|january|summer|winter|o'clock|christmas)\b",
}
def qtext(q):
    return (q[1]+" | "+" | ".join(q[3])+" |").lower() if q[2]==0 else ""
# 1) nom bo'yicha
tm=collections.OrderedDict()
def keyof(t): return "|".join(["tm",str(t["b"]+1),t.get("p","") if False else "", "", ""])
for i,t in enumerate(out):
    if t["b"]!=0 or t.get("p") not in ("B","C"): continue
    for rx,ls in RULES:
        if re.search(rx,t["t"]):
            nm=re.sub(r"^Test \d+: ","",t["t"]).replace(" (Elementary / Pre-Intermediate)"," · Elementary").replace(" (Intermediate / Upper-Intermediate)"," · Intermediate")
            for l in ls: tm.setdefault(l,[]).append([i,nm,"name"])
            break
# 2) savol zichligi bo'yicha: Book 1 va Use of English testlari
cand=[(i,t) for i,t in enumerate(out) if t["b"]==0 or t["t"].startswith("Use of English")]
lessons=["to-be","have-got","there-is","word-order","pres-simple","pres-cont","ps-vs-pc","pres-perfect","pres-perf-cont","past-simple","past-cont","pp-vs-ps","past-perfect","past-perf-cont","used-to","will","going-to","fut-compare","fut-cont","fut-perfect","can-could","must-have-to","should","may-might","passive-basic","passive-tenses","cond-0-1","cond-2","cond-3","wish","rep-statements","rep-questions","questions","tag-questions","gerund-inf","articles","countable","comparison","adverbs","prep-time","prep-place","relative","linkers"]
for l in lessons:
    rx=LRX.get(l)
    if not rx and l!="word-order": continue
    cr=re.compile(rx or "x",re.I); have={x[0] for x in tm.get(l,[])}
    sc=[]
    for i,t in cand:
        if i in have: continue
        if l=="word-order": n=sum(1 for q in t["q"] if q[2]==0 and len(q[3])>=3 and len({tuple(sorted(o.lower().split())) for o in q[3]})==1)
        else: n=sum(1 for q in t["q"] if q[2]==0 and cr.search(qtext(q)))
        if n>=(4 if have else 2) and n>=0.08*len(t["q"]): sc.append((n,i))
    for n,i in sorted(sc,reverse=True)[:max(0,4-len(have))]:
        t=out[i]; nm=re.sub(r"^Test \d+: ","",t["t"]); nm=(("Book 1 · " if t["b"]==0 else "")+nm)
        tm.setdefault(l,[]).append([i,nm,"q%d"%n])
def tkey(t): return "|".join(["tm",str(t["b"]+1),t.get("p",""),t.get("l",""),t["t"]])
res={l:[[i,nm,tkey(out[i])] for i,nm,_ in v] for l,v in tm.items()}
NL=chr(10)
js=("/* avto: tools/build_testmaster.py. Bekat -> Test Master testlari [indeks,nom,saqlash kaliti]; TMRX: savol -> bekat kalit so'zlari */"+NL+
"const TMAP="+json.dumps(res,separators=(",",":"))+";"+NL+
"const TMSTAT="+json.dumps({"t":len(out),"q":sum(len(t["q"]) for t in out)},separators=(",",":"))+";"+NL+
"const TMRX="+json.dumps(LRX,separators=(",",":"))+";"+NL)
open("src/tmap.js","w",encoding="utf8").write(js)
print("bekat | testlar (nom/savol)")
for l in lessons: print(l,len(tm.get(l,[])),[x[2] for x in tm.get(l,[])])
print("TESTSIZ:",[l for l in lessons if not tm.get(l)])
print("bog'langan testlar:",len({x[0] for v in tm.values() for x in v}))

# ---- 3) mavzuli "yo'nalishlar" (Metro uslubi): lug'at, imtihon va boshqa grammatika ----
VL=[("vo1","Uy va kundalik hayot","#E8890C",r"bathroom|dining|living room|house|household|appliance|clothes|hats|carry|electrical|tools|food|beverage|meat|fruit|vegetable|eating|entertain|colors|days$|months|time words|body$|renting"),
 ("vo2","Odamlar va oila","#D6409F",r"family|people|nationalit|country|occupation|jobs|uniform|marriage|romance|birth|death|sadness|argument|human|law breakers|educational|^education|collective|group nouns|medical|smoking|drinking|body movements|walking|ways of looking|what.s my job"),
 ("vo3","Sayohat va transport","#2F7FE0",r"airport|in the air|transport|journey|cars|driving|automobile|public|place names|seaside|mountains"),
 ("vo4","Sog'liq, tabiat, ob-havo","#1E9E6A",r"animal|health|weather|environment|famine|earthquake|nutrition|sports facilities|doctors"),
 ("vo5","Jamiyat, qonun, pul","#8B5CD6",r"bank|account|spending|business|government|election|law|arrest|police|security|military|diplomat|summit|industry|agriculture|gambling|^fire|advertising"),
 ("vo6","Madaniyat va hordiq","#0FA3B1",r"music|theater|cinema|film|television|newspaper|books|reading|art$|photography|football|soccer|sport|telephone|computers|shopping"),
 ("vo7","So'zlar o'rtasidagi bog'liqlik","#7C8A12",r"synonym|snonym|antonym|opposite|word group|word relation|analog|logic list|category|which word|definition|most general|pair of|change the words|finish the sentence|elementary vocabulary|a-z"),
 ("vo8","Iboralar va so'zlashuv","#B4632A",r"phrasal|slang|american words|interjection|connector|wordpower|sounds|gender-free|quantities")]
order=["vo7","vo8","vo5","vo3","vo4","vo6","vo2","vo1"]
vmap={v[0]:v for v in VL}
def norm(lbl):
    n=re.sub(r"^Classified topics - ","",lbl); n=re.sub(r"^Vocabulary A-Z - ","",n)
    return re.sub(r"\s*\d+$","",n).strip().title() if n==n.upper() else re.sub(r"\s*\d+$","",n).strip()
mapped={x[0] for v in res.values() for x in v}
buckets={k:collections.OrderedDict() for k in order}; other=collections.OrderedDict(); exam=collections.OrderedDict(); gx=collections.OrderedDict()
for i,t in enumerate(out):
    lb=t["t"]; low=lb.lower()
    if t["b"]==0:
        if t.get("p") in ("A","E","D"):
            k=("Daraja: "+t.get("l","").title()) if t.get("l") else ("Qo'shimcha: "+re.sub(r"\s*\d+$","",lb))
            exam.setdefault(k if t.get("p")!="D" else "Aralash test (20)",[]).append(i)
        elif i not in mapped: gx.setdefault(re.sub(r"^Test \d+: ","",lb),[]).append(i)
        continue
    if lb.startswith("Use of English"): exam.setdefault("Use of English",[]).append(i); continue
    if t["b"]==2: exam.setdefault("Book 3: "+re.sub(r"^\s*Test \d+: ","",lb),[]).append(i); continue
    if t["b"]==3: exam.setdefault("Book 4: lug'at sahifalari",[]).append(i); continue
    nm=norm(lb)
    if nm.lower()=="test": nm="Aralash lug'at testlari (Book 2)"
    if "a-z" in low:
        buckets["vo7"].setdefault("A–Z lug'at",[]).append(i); continue
    for k in order:
        if re.search(vmap[k][3],low): buckets[k].setdefault(nm,[]).append(i); break
    else: other.setdefault(nm,[]).append(i)
TOP=[]
for k in order[::-1][::-1]:
    pass
for n,k in enumerate(["vo1","vo2","vo3","vo4","vo5","vo6","vo7","vo8"],1):
    v=vmap[k]; TOP.append({"id":k,"n":"V%d"%n,"t":v[1],"c":v[2],"tab":"v","st":[[a,b] for a,b in buckets[k].items()]})
if other: TOP.append({"id":"vo9","n":"V9","t":"Boshqa lug'at mavzulari","c":"#64748B","tab":"v","st":[[a,b] for a,b in other.items()]})
TOP.append({"id":"ex1","n":"X1","t":"Daraja va imtihon testlari","c":"#E5484D","tab":"x","st":[[a,b] for a,b in exam.items()]})
if gx: TOP.append({"id":"gx","n":"G+","t":"Boshqa grammatika testlari","c":"#4656C9","tab":"g","st":[[a,b] for a,b in gx.items()]})
open("src/tmap.js","a",encoding="utf8").write("const TMTOP="+json.dumps(TOP,ensure_ascii=False,separators=(",",":"))+";"+chr(10))
for l in TOP: print(l["id"],l["t"],len(l["st"]),"bekat",sum(len(x[1]) for x in l["st"]),"test")
print("jami joylangan:",len({i for l in TOP for x in l["st"] for i in x[1]}|mapped),"/",len(out))
