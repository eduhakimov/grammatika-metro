"""Find translatable text in src/ (JS string and template literals, HTML text)."""
import re

BS = chr(92)
INLINE = {'b', 'i', 'em', 'strong', 'br', 'code', 'u', 'sup', 'sub', 'mark', 's'}
ATTR = re.compile(r'(?:title|placeholder|aria-label|alt|data-tip)="([^"<>]*)"')
TAG = re.compile(r'<(/?)([a-zA-Z!][\w-]*)')


def js_chunks(s, base=0):
    """Yield (start, end, template_id) for the body of every string / template chunk."""
    i, n = 0, len(s)
    stack = []          # brace depth of each open ${ }
    depth = 0
    prev = ''           # last significant character, to tell a regex from a division
    word = ''
    tpl = [0]

    def read_template(i, tid):
        nonlocal depth
        start = i
        while i < n:
            c = s[i]
            if c == BS:
                i += 2; continue
            if c == '`':
                yield (base + start, base + i, tid); return i + 1
            if c == '$' and s[i + 1:i + 2] == '{':
                yield (base + start, base + i, tid)
                stack.append((depth, tid)); depth += 1
                return i + 2
            i += 1
        return i

    while i < n:
        c = s[i]
        if c == '/' and s[i + 1:i + 2] == '/':
            j = s.find('\n', i); i = n if j < 0 else j; continue
        if c == '/' and s[i + 1:i + 2] == '*':
            j = s.find('*/', i + 2); i = n if j < 0 else j + 2; continue
        if c in '"\'':
            j = i + 1
            while j < n and s[j] != c and s[j] != '\n':
                j += 2 if s[j] == BS else 1
            tpl[0] += 1
            yield (base + i + 1, base + j, -tpl[0])
            i = j + 1; prev = c; word = ''; continue
        if c == '`':
            tpl[0] += 1
            i = yield from read_template(i + 1, tpl[0]); prev = '`'; word = ''; continue
        if c == '/' and (prev == '' or prev in '(,=:[!&|?{};+-*%<>~^' or word in ('return', 'typeof', 'case')):
            j = i + 1; cls = False
            while j < n and s[j] != '\n':
                if s[j] == BS:
                    j += 2; continue
                if s[j] == '[': cls = True
                elif s[j] == ']': cls = False
                elif s[j] == '/' and not cls: break
                j += 1
            i = j + 1; prev = 'a'; word = ''; continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if stack and stack[-1][0] == depth:
                tid = stack.pop()[1]
                i = yield from read_template(i + 1, tid); prev = '`'; word = ''; continue
        if not c.isspace():
            if c.isalnum() or c in '_$':
                word = word + c if (i and (s[i - 1].isalnum() or s[i - 1] in '_$')) else c
            else:
                word = ''
            prev = c
        i += 1


def split_markup(s, a, b, in_tag):
    """Text pieces and readable attributes of s[a:b]; returns (pieces, still_in_tag)."""
    out = []
    i = a
    start = a

    def flush(end):
        if end > start:
            out.append((start, end))

    while i < b:
        if in_tag:
            j = s.find('>', i, b)
            seg_end = b if j < 0 else j
            for m in ATTR.finditer(s, i, seg_end):
                out.append(m.span(1))
            if j < 0:
                return out, True
            in_tag = False; i = start = j + 1; continue
        m = TAG.search(s, i, b)
        if not m:
            break
        if m.group(2).lower() in INLINE:
            j = s.find('>', m.end(), b)
            i = m.end() if j < 0 else j + 1; continue
        flush(m.start())
        in_tag = True; i = m.end()
    if not in_tag:
        flush(b)
    return out, in_tag


def candidate(raw):
    t = raw.strip()
    if len(t) < 2 or not re.search('[A-Za-z]{2}', t):
        return None
    if raw == t and re.fullmatch(r'[a-z0-9_.#/:-]+', t):      # identifiers, ids, class names
        return None
    if re.fullmatch(r'(?:\{[a-z]+:[^}]*\}[ .,?!]*)+', t):     # marked-up English example sentence
        return None
    if re.match(r'^(https?:|M\d|[.#][a-z])', t) or re.fullmatch(r'(?:<[^>]+>|\s)+', t):
        return None
    return t


def js_segments(s, base_a=0, base_b=None):
    b = len(s) if base_b is None else base_b
    state = {}
    for a, e, tid in js_chunks(s[base_a:b], base_a):
        pieces, state[tid] = split_markup(s, a, e, state.get(tid, False))
        yield from pieces


def html_segments(s):
    pos = 0
    for m in re.finditer(r'<(script|style)\b[^>]*>(.*?)</\1>|<!--.*?-->', s, re.S):
        yield from split_markup(s, pos, m.start(), False)[0]
        if m.group(1) == 'script':
            yield from js_segments(s, m.start(2), m.end(2))
        pos = m.end()
    yield from split_markup(s, pos, len(s), False)[0]


def segments(name, s):
    """[(start, end, text)] of candidate text, trimmed, in file order."""
    found = html_segments(s) if name.endswith('.html') else js_segments(s)
    out = []
    for a, b in found:
        t = candidate(s[a:b])
        if t:
            k = s.index(t, a)
            out.append((k, k + len(t), t))
    return sorted(set(out))

FILES = ['head.html', 'd1.js', 'd2.js', 'd3.js', 'd4.js', 'tmap.js', 'entmap.js', 'ent.js', 'app.js', 'oxiri.html']
