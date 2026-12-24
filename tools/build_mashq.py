# -*- coding: utf-8 -*-
"""tools/mashq/*.py -> mashq-1.json va src/entmap.js. Ishga tushirish: python3 tools/build_mashq.py, keyin build.sh"""
import json, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "mashq")); sys.dont_write_bytecode = True
import a1, a2, b1, b2

LEVELS = [(1, a1, 'A1'), (2, a2, 'A2'), (3, b1, 'B1'), (4, b2, 'B2')]
emap, nex, nq, bad = {}, 0, 0, []
for b, mod, lv in LEVELS:
    out = {"R": [], "Rr": [], "u": []}
    for ui, (uz, ru, les, ruz, rru, exs) in enumerate(mod.U):
        out["R"].append(ruz); out["Rr"].append(rru); ex = []
        for ei, ((t, tr, ins, insr, kind), txt) in enumerate(exs):
            qs = []
            for n, line in enumerate(txt.strip().split("\n"), 1):
                p = [x.strip() for x in line.split(" # ")]
                if kind == 0:
                    op = p[1:]; right = op[0]
                    if len(set(op)) != len(op) or len(op) != 3 or "___" not in p[0]: bad.append((uz, line))
                    random.Random(f"{b}{ui}{ei}{n}").shuffle(op); qs.append([n, p[0], 0, op, op.index(right)])
                else:
                    if len(p) != 2 or (kind == 1) != ("___" in p[0]): bad.append((uz, line))
                    if kind == 2:  # berilgan so'zlar javobdagi so'zlar bilan bir xil bo'lsin
                        f = lambda s: sorted(s.lower().replace("he's been", "he has been").replace("she's just", "she has just").replace(",", "").replace("?", "").replace("/", " ").replace("'s ", " is ").replace("isn't", "is not").replace("aren't", "are not").replace("weren't", "were not").split())
                        for a in p[1].split("|"):
                            if f(p[0].replace("teacher's", "teachers")) != f(a.replace("teacher's", "teachers").replace("'s got", " has got")): bad.append((uz, line, a))
                    qs.append([n, p[0], kind, 0, p[1]])
            ex.append([t, "", tr, ins, ui, qs, 0, 0, insr]); nex += 1; nq += len(qs)
            for l in les: emap.setdefault(l, []).append([b, ui, ei, lv + " · " + uz + " · " + t, lv + " · " + ru + " · " + tr])
        out["u"].append({"id": str(ui + 1), "n": uz, "nr": ru, "ex": ex})
    json.dump(out, open(os.path.join(ROOT, f"mashq-{b}.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
for x in bad: print("XATO", *x, sep=" | ")
open(os.path.join(ROOT, "src", "entmap.js"), "w", encoding="utf-8", newline="\n").write(
    "/* avto: tools/build_mashq.py. Bekat -> mashqlar [daraja, bo'lim, mashq, nom, nom ru] */\nconst ENTMAP=" + json.dumps(emap, ensure_ascii=False, separators=(",", ":")) + f",ENTSTAT={{ex:{nex},q:{nq}}};\n")
print(nex, "mashq", nq, "savol", len(bad), "xato")
