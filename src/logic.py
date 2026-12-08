import ast, io, re, sys, threading, contextlib, unicodedata
from langs_data import LANGS, GP

TYPO = re.compile(r'\b(consloe|consle|cosole|fucntion|funtion|funciton|retrun|docuemnt|prnt|pritn|pirnt|deff)\b')
FIX = {'consloe': 'console', 'consle': 'console', 'cosole': 'console', 'fucntion': 'function', 'funtion': 'function',
       'funciton': 'function', 'retrun': 'return', 'docuemnt': 'document', 'prnt': 'print', 'pritn': 'print',
       'pirnt': 'print', 'deff': 'def'}
VOID = set('br hr img input meta link area base col embed source track wbr p li td th tr option dd dt'.split())


def scan(t, c, lang=''):
    """Return (bad_positions, unclosed_bracket_positions)."""
    st, bad, i, n = [], [], 0, len(t)
    quotes = '"`' if lang == 'rs' else '"\'`'
    while i < n:
        ch = t[i]
        if c and t.startswith(c, i):
            i = t.find('\n', i)
            i = n if i < 0 else i
            continue
        if ch in quotes:
            j = i + 1
            while j < n and t[j] != ch and not (t[j] == '\n' and ch != '`'):
                j += 2 if t[j] == '\\' else 1
            if j < n and t[j] == ch:
                i = j + 1
                continue
            bad.append(i)
            i = j
            continue
        if ch in '([{':
            st.append(i)
        elif ch in ')]}':
            if st and '([{'.index(t[st[-1]]) == ')]}'.index(ch):
                st.pop()
            else:
                bad.append(i)
        i += 1
    return bad, st


def errors(code, lang):
    """List of (line_number, line_text) that stop the code from working."""
    lines, out = code.split('\n'), []
    ln = lambda i: code.count('\n', 0, i) + 1
    if lang == 'py':
        try:
            ast.parse(code)
        except SyntaxError as e:
            out.append(e.lineno or 1)
        except Exception:
            pass
    elif lang == 'html':
        st = []
        for m in re.finditer(r'<(/?)([a-zA-Z][\w-]*)[^>]*?(/?)>', code):
            g = m.group(2).lower()
            if m.group(1):
                if g in VOID:
                    continue
                names = [x[0] for x in st]
                if g in names:
                    k = len(names) - 1 - names[::-1].index(g)
                    out += [ln(x[1]) for x in st[k + 1:]]
                    del st[k:]
                else:
                    out.append(ln(m.start()))
            elif not m.group(3) and g not in VOID:
                st.append((g, m.start()))
        out += [ln(x[1]) for x in st]
    else:
        bad, st = scan(code, LANGS[lang]['c'], lang)
        out += [ln(i) for i in bad + st]
    if lang in ('js', 'ts', 'py'):
        out += [ln(m.start()) for m in TYPO.finditer(code)]
    return [(n, lines[min(n, len(lines)) - 1].strip()[:70]) for n in sorted(set(out))]


def fix(code, lang):
    notes = []
    if lang in ('js', 'ts', 'py'):
        n = TYPO.sub(lambda m: FIX[m.group()], code)
        if n != code:
            notes.append('typos')
            code = n
    if lang == 'py':
        res = []
        for l in code.split('\n'):
            c = l.split('#')[0].rstrip()
            if re.match(r'\s*(if|elif|else|for|while|def|class|try|except|finally|with)\b', c) and ':' not in c \
                    and not c.endswith((',', '\\', '(', '[', '{')):
                l = c + ':' + l[len(c):]
                if 'colon' not in notes:
                    notes.append('colon')
            res.append(l)
        code = '\n'.join(res)
    if lang != 'html':
        bad, st = scan(code, LANGS[lang]['c'], lang)
        if st:
            code += ''.join(')]}'['([{'.index(code[i])] for i in reversed(st))
            notes.append('brackets')
    return code, notes


def run_py(code):
    """Run Python code on the device, with an infinite-loop guard."""
    buf, n = io.StringIO(), [0]

    def tracer(frame, ev, arg):
        n[0] += 1
        if n[0] > 400000:
            raise TimeoutError('too long (infinite loop?)')
        return tracer

    def go():
        sys.settrace(tracer)
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                exec(compile(code, '<code>', 'exec'), {'__name__': '__main__'})
        except BaseException as ex:
            buf.write('\n❌ %s: %s' % (type(ex).__name__, ex))
        finally:
            sys.settrace(None)

    th = threading.Thread(target=go, daemon=True)
    th.start()
    th.join(4)
    return buf.getvalue() or '(no output)'


def gtr(g, bn):
    if bn:
        return g
    g = unicodedata.normalize('NFC', g)
    for a, b in GP:
        g = g.replace(unicodedata.normalize('NFC', a), b)
    return g
