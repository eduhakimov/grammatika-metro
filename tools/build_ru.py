"""Build ru.html: the same src/ files with every Uzbek text replaced from tools/ru.json.

    python3 tools/build_ru.py            build ru.html
    python3 tools/build_ru.py --missing  list texts that look Uzbek and have no translation yet
"""
import json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from segments import FILES, segments  # noqa: E402
import short  # noqa: E402

RU = json.load(open(os.path.join(HERE, 'ru.json'), encoding='utf-8'))
TAGS = re.compile(r'</?[a-zA-Z][^<>]*>|\{[a-z]+:')
UZ = re.compile(r"[ogOG]['’ʻ‘][a-z]|\b(va|bu|uchun|bilan|emas|yoki|gap|ish|qaysi|kerak|bo|ta|savol|dars|hozir)\b")


def problem(uz, ru):
    """Why this translation could break the page ('' when it is safe)."""
    if '\n' in ru and '\n' not in uz:
        return 'line break'
    for c in '"\'`':
        # an Uzbek apostrophe in the source says nothing about quoting, so only what the source had is allowed
        if c in ru and c not in uz:
            return 'new quote ' + c
    if ru.count('${') != uz.count('${'):
        return 'template'
    a, b = Counter(TAGS.findall(uz)), Counter(TAGS.findall(ru))
    if a != b:
        return 'markup differs'
    return ''


def main():
    out, used, missing, bad, counts = [], 0, [], [], {}
    for name in FILES:
        s = open(os.path.join(ROOT, 'src', name), encoding='utf-8', newline='').read()
        parts, last = [], 0
        for a, b, t in segments(name, s):
            if a < last:
                continue
            ru = RU.get(t)
            if ru is None:
                if UZ.search(t):
                    missing.append((name, t))
                continue
            why = problem(t, ru)
            if why:
                bad.append((name, why, t, ru)); continue
            parts.append(s[last:a]); parts.append(ru); last = b; used += 1
        parts.append(s[last:])
        out.append(short.apply(name, ''.join(parts), counts))
    if '--missing' in sys.argv:
        for m in missing:
            print(*m, sep='\t')
    page = ''.join(out).replace('<html lang="uz">', '<html lang="ru">', 1)
    open(os.path.join(ROOT, 'ru.html'), 'w', encoding='utf-8', newline='').write(page)
    print(f'ru.html: {used} texts translated, {len(bad)} rejected, {len(missing)} Uzbek-looking left')
    for x in short.unused(counts):
        print('SHORT LABEL NOT FOUND', x)
    for x in bad[:40]:
        print('REJECTED', *x, sep='\t')


if __name__ == '__main__':
    main()
