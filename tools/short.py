"""One-word Uzbek labels. segments.py skips a lone lowercase word because it looks like an
identifier, and some of these words really are identifiers elsewhere, so they are replaced
only inside the exact context where they are shown on screen."""
import re

TAG = {'agar': 'если', 'ega': 'подлежащее', 'hammasi': 'все', 'ijobiy': 'утверждение',
       'inkor': 'отрицание', 'joy': 'место', 'muddat': 'срок', 'narsa': 'предмет',
       'natija': 'результат', 'odam': 'человек', 'oldin': 'раньше', 'ravish': 'наречие',
       'vaqt': 'время'}

VERB = {'aytmoq': 'говорить, сказать', 'bermoq': 'давать', 'bilmoq': 'знать', 'bormoq': 'идти, ехать',
        'boshlamoq': 'начинать', 'eshitmoq': 'слышать', 'gapirmoq': 'разговаривать',
        'haydamoq': 'водить (машину)', 'ichmoq': 'пить', 'kelmoq': 'приходить', 'ketmoq': 'уходить',
        'kiymoq': 'носить (одежду)', 'kuylamoq': 'петь', 'olmoq': 'брать, получать', 'qilmoq': 'делать',
        'qurmoq': 'строить', 'sindirmoq': 'ломать', 'sotmoq': 'продавать', 'suzmoq': 'плавать',
        'tanlamoq': 'выбирать', 'topmoq': 'находить', 'tushunmoq': 'понимать', 'uchmoq': 'летать',
        'uchrashmoq': 'встречать', 'unutmoq': 'забывать', 'ushlamoq': 'ловить', 'uxlamoq': 'спать',
        'yasamoq': 'делать, изготавливать', 'yemoq': 'есть', 'yiqilmoq': 'падать', 'yozmoq': 'писать',
        'yugurmoq': 'бегать', 'yutmoq': 'выигрывать'}

# (file, exact fragment of the source, its Russian form)
EXACT = [
    ('d1.js', ',66,"tugaydi"]', ',66,"конец"]'),
    ('d1.js', ',86,"muddat"]', ',86,"срок"]'),
    ('app.js', ',95,"aminman"]', ',95,"уверен"]'),
    ('app.js', ',50,"balki"]', ',50,"возможно"]'),
    ('app.js', ',100,"majburiyat"]', ',100,"обязанность"]'),
    ('app.js', ',60,"maslahat"]', ',60,"совет"]'),
    ('app.js', '"maslahat","should")', '"совет","should")'),
    ('app.js', ',55,"oddiy"]', ',55,"обычная"]'),
    ('app.js', '"artiklsiz",', '"без артикля",'),
    ('app.js', '["bitta","There is"', '["один","There is"'),
    ('app.js', '["sabab","because"', '["причина","because"'),
    ('app.js', '["natija","so"', '["результат","so"'),
    ('app.js', '["zidlik","although', '["противопоставление","although'),
    ('app.js', ':"sabab"', ':"причина"'),
    ('app.js', ':"zidlik"', ':"противопоставление"'),
    ('app.js', ':"maqsad"', ':"цель"'),
    ('app.js', ':"natija"', ':"результат"'),
    ('app.js', '["hozir","can"]', '["сейчас","can"]'),
    ('app.js', '["kelajak","will be able to"]', '["будущее","will be able to"]'),
    ('ent.js', '<span>mashq</span>', '<span>упр.</span>'),
    ('ent.js', '${U.ex.length} mashq</small>', '${U.ex.length} упр.</small>'),
    ('ent.js', ' daraja mashqlari</h1>', ': упражнения</h1>'),
    ('ent.js', '</b> mashq</p>', '</b> упражнений</p>'),
    ('ent.js', '>← Mashqlar</a>', '>← Упражнения</a>'),
    ('ent.js', '"Avto-ovoz: "+', '"Автоозвучка: "+'),
    ('ent.js', '"yoqilgan"', '"вкл."'),
    ('ent.js', 'aria-label="Daraja"', 'aria-label="Уровень"'),
    ('ent.js', '>Ishlangan: <b>', '>Выполнено: <b>'),
    ('ent.js', '>Mashqlar: ${bs', '>Упражнения: ${bs'),
    ('ent.js', '>Keyingi mashq</a>', '>Следующее упражнение</a>'),
    ('ent.js', '?"Keyingisi":', '?"Дальше":'),
    ('ent.js', "Lingvix · qo'shimcha", 'Lingvix · дополнение'),
    ('app.js', '<span>savol</span>', '<span>вопр.</span>'),
    ('ent.js', '<span>savol</span>', '<span>вопр.</span>'),
    ('app.js', '?"Keyingisi":', '?"Дальше":'),
    ('app.js', '}-bekat</span>', '}-я станция</span>'),
]


def apply(name, s, counts):
    for f, old, new in EXACT:
        if f == name:
            counts[old] = counts.get(old, 0) + s.count(old)
            s = s.replace(old, new)

    def tag(m):
        w = m.group(1)
        if w not in TAG:
            return m.group(0)
        counts[w] = counts.get(w, 0) + 1
        return '>' + TAG[w] + '</'

    s = re.sub(r'>([a-z]+)</', tag, s)
    if name == 'd3.js':
        def verb(m):
            w = m.group(1)
            if w not in VERB:
                return m.group(0)
            counts[w] = counts.get(w, 0) + 1
            return '","' + VERB[w] + '"]'
        s = re.sub(r'","([a-z]+moq)"\]', verb, s)
    return s


def unused(counts):
    """Fragments and verbs that no longer occur in src/: the list is out of date."""
    return [old for _, old, _ in EXACT if not counts.get(old)] + [w for w in VERB if not counts.get(w)]
