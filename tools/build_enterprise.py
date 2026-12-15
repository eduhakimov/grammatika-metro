# Lingvix tests.json (Enterprise 1-4 Grammar) -> enterprise-1..4.json + src/entmap.js
# Ishlatish: python tools/build_enterprise.py <tests.json> <app.js (PART_META uchun)>
import json, sys, re, collections
src, appjs = sys.argv[1], sys.argv[2]
ts = [t for t in json.load(open(src, encoding='utf8')) if 'Enterprise' in t['book']]
# birlik nomlari (uz) Lingvixdagi PART_META dan
meta = None
for ln in open(appjs, encoding='utf8').read().split('\n'):
    m = re.match(r'Object\.assign\(PART_META, (\{.*\})\);', ln)
    if m:
        d = json.loads(m.group(1))
        if any('Enterprise' in k for k in d): meta = d; break
assert meta

# ---- bekatlar bilan moslash: mashq nomi (label) bo'yicha ----
MAP = [
 ("to-be", r'verb "to be"|^to be|was/were|am/is|personal pronouns|subject pronouns|the verb "to be"'),
 ("have-got", r'have got'),
 ("there-is", r'there is|there are|it / there'),
 ("pres-simple", r'present simple(?! or| /| vs|,)|adverbs of frequency|spelling: 3rd|spelling: -s|stative|state verb'),
 ("pres-cont", r'present continuous(?! vs| or)|arrangements'),
 ("ps-vs-pc", r'present simple (or|/|vs)|present simple, present continuous|simple / continuous|simple or continuous|tense uses'),
 ("pres-perfect", r'present perfect(?! continuous)(?!.*continuous)|for . since|for – since|have gone|gone to|been to|just . yet|yet / already|ever/never'),
 ("pres-perf-cont", r'present perfect continuous|present perfect \(continuous\)|present perfect simple (or|and) continuous'),
 ("past-simple", r'past simple(?! or| vs|,)|past simple spelling|was/were|used to'),
 ("past-cont", r'past continuous(?! or)'),
 ("pp-vs-ps", r'past simple (vs|or) (past continuous|continuous)|past simple (vs|or) present perfect|present perfect (or|/) past simple|past simple vs present perfect'),
 ("past-perfect", r'past perfect(?! continuous)|past tenses|past and perfect|past simple or past perfect'),
 ("past-perf-cont", r'past perfect \(?continuous'),
 ("used-to", r'used to|be used to'),
 ("will", r'^will|\bwill\b(?! or)|future simple'),
 ("going-to", r'going to|be going'),
 ("fut-compare", r'will or|future forms|will / be going|future simple /|future simple,|present continuous or going'),
 ("fut-cont", r'future continuous|future simple / future continuous'),
 ("fut-perfect", r'future perfect|by the time|future simple / continuous / perfect'),
 ("can-could", r'\bcan\b|\bcould\b|permission|allowed to'),
 ("must-have-to", r'must|have to|needn.t|mustn.t'),
 ("should", r'should|advice|if i were you|criticism'),
 ("may-might", r'might|may |deduction|can.t / may|must / can.t'),
 ("passive-basic", r'passive|causative|by / with'),
 ("passive-tenses", r'active . passive|active ↔ passive|active or passive'),
 ("cond-0-1", r'type [01]|conditionals type [01]|if / unless|if / when|when – if|conditionals?(?! type [23])$'),
 ("cond-2", r'type 2|conditionals type 2|type 2 / 3'),
 ("cond-3", r'type 3|type 2 / 3|inversion in conditionals|conditionals 1, 2, 3'),
 ("wish", r'wish|if only|conditionals and wishes'),
 ("rep-statements", r'reported (statements|speech|instructions|commands)|say . tell|say – tell|introductory verbs|reported → direct|punctuation in direct|reporting a dialogue'),
 ("rep-questions", r'reported questions|indirect questions'),
 ("tag-questions", r'tags?(?!.*word)|question tags'),
 ("questions", r'^questions|question words|who.s / whose|questions and answers|how (old|much)(?! –.*many)'),
 ("articles", r'article|a/an|a / an|^a/an/the|indefinite'),
 ("countable", r'countable|uncountable|much . many|much – many|a few|a little|quantif|some . any|some – any|phrases of quantity|how much'),
 ("comparison", r'compar|superlative|order of adjectives|as … as|as / like|like / as|than / the|double comp|modifiers|the … the'),
 ("adverbs", r'adjectives . adverbs|^adverbs|adjectives$'),
 ("prep-time", r'prepositions of time|time (expressions|clauses|conjunctions|words)'),
 ("prep-place", r'prepositions of (place|movement)|prepositions$|describing location|prepositions \('),
 ("relative", r'relative|joining sentences|definitions|joining ideas|linking sentences'),
 ("linkers", r'linking|clauses of (purpose|reason|result|contrast)|so / such|so / because|reason|purpose|result|both … and|both \.\.\. and|positive/negative addition'),
 ("gerund-inf", r'infinitive|-ing|participle|stop / remember|let / make|too / enough|too – enough|^too|^to \(purpose\)|need \+ -ing'),
 ("word-order", r'word order'),
]
MAPC = [(l, re.compile(r, re.I)) for l, r in MAP]
EXAMY = re.compile(r'revision|error correction|key word|word formation|open cloze|correct the mistakes|so.zlar ro.yxati|phrasal verbs|sayings|irregular verbs', re.I)

def clean_label(s):
    s = re.sub(r'^Ex\. \d+[a-z]? · ', '', s).strip()
    s = re.sub(r'^Ex\. \d+[a-z]? · ', '', s)
    return s

def lessons_for(label):
    if EXAMY.search(label): return []
    out = [l for l, rx in MAPC if rx.search(label)]
    return out[:2]

FM = {'mcq': 0, 'fillin': 1, 'self': 2}
nrm_gap = re.compile(r'\s+')
def cl(v): return nrm_gap.sub(' ', str(v or '').replace('\\', '/')).strip()

entmap = collections.defaultdict(list)
stat = {'ex': 0, 'q': 0}
bad = collections.Counter()
for b in range(1, 5):
    bk = 'Enterprise %d Grammar' % b
    bts = [t for t in ts if t['book'] == bk and t['part'] != 'PT']
    parts = collections.OrderedDict()
    for t in bts: parts.setdefault(t['part'], []).append(t)
    rules, rix = [], {}
    units = []
    for p, lst in parts.items():
        nm = meta[bk].get(p, {}).get('name', {}).get('uz') if p in meta[bk] else None
        if p == 'IV': nm = nm or "Irregular Verbs — noto'g'ri fe'llar"
        ui = len(units)
        exs = []
        for t in lst:
            qs = []
            blanks = {n for pp in (t.get('passages') or []) for n in re.findall(r'__\((\d+)\)__', pp['text']) for n in [int(n)]}
            for q in t['questions']:
                stem = cl(q.get('stem'))
                if t['format'] == 'mcq':
                    o = q['options']; ks = list(o)
                    if not stem and not o: bad['empty'] += 1; continue
                    qs.append([q['q'], stem, 0, [cl(o[k]) for k in ks], ks.index(q['answer'])])
                elif t['format'] == 'fillin':
                    if not stem and q['q'] not in blanks: bad['nostem'] += 1; continue
                    qs.append([q['q'], stem, 1, 0, cl(q['answer'])])
                else:
                    if not stem: bad['nostem'] += 1; continue
                    qs.append([q['q'], stem, 3, 0, cl(q['answer'])])
            if not qs: bad['noq'] += 1; continue
            r = (t.get('rule') or '').strip()
            if r not in rix: rix[r] = len(rules); rules.append(r)
            e = [clean_label(t['label']), t.get('sub') or '', FM[t['format']], cl(t.get('instruction')), rix[r], qs,
                 [[cl(pp['text']), [int(n) for n in re.findall(r'__\((\d+)\)__', pp['text'])]] for pp in t['passages']] if t.get('passages') else 0,
                 t.get('glossary') or 0]
            for l in lessons_for(e[0]): entmap[l].append([b, ui, len(exs), e[0][:46]])
            exs.append(e); stat['ex'] += 1; stat['q'] += len(qs)
        units.append({'id': p, 'n': nm or p, 'ex': exs})
    json.dump({'book': bk, 'R': rules, 'u': units}, open('enterprise-%d.json' % b, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    print(bk, len(units), 'unit', sum(len(u['ex']) for u in units), 'mashq')

def tile(l): return sum(1 for _ in entmap[l])
js = 'const ENTMAP=' + json.dumps({k: v for k, v in entmap.items()}, separators=(',', ':')) + ';' + chr(10) + \
     'const ENTSTAT=' + json.dumps(stat) + ';' + chr(10)
open('src/entmap.js', 'w', encoding='utf8', newline=chr(10)).write(js)
print(stat, dict(bad))
print({l: len(v) for l, v in sorted(entmap.items(), key=lambda x: -len(x[1]))})
