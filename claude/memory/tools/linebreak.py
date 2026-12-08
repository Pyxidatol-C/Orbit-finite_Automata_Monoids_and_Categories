"""Semantic line breaks for a LaTeX source: one sentence per line, long lines split at clause boundaries.

Usage: python3 linebreak.py in.tex out.tex [LIMIT]

Only whitespace changes: a break replaces a run of spaces by a newline plus the line's own indentation,
and only at a space that lies before the first unescaped % of its line.  Never breaks:
  - the preamble (before \\begin{document}),
  - tikzpicture / tikzcd environments (code),
  - comment lines,
  - at a control space (backslash-space), or right before a % .
"""
import re, sys

LIMIT = int(sys.argv[3]) if len(sys.argv) > 3 else 100
ABBREV = ('e.g.', 'i.e.', 'cf.', 'etc.', 'resp.', 'vs.', 'Def.', 'Defs.', 'Thm.', 'Thms.', 'Fig.', 'Sec.',
          'p.', 'pp.', 'Eq.', 'No.', 'resp.', 'w.r.t.')
CONJ = ('and', 'but', 'so', 'as', 'where', 'which', 'while', 'whilst', 'then', 'since', 'because', 'hence',
        'thus', 'iff', 'if', 'with', 'whose', 'that', 'for', 'by', 'or', 'unless', 'until', 'once', 'via')
MATH_ENVS = ('align', 'align*', 'gather', 'gather*', 'equation', 'equation*', 'multline', 'multline*')
CODE_ENVS = ('tikzpicture', 'tikzcd')
REL = ('=', '\\subseteq', '\\supseteq', '\\subsetneq', '\\in', '\\notin', '\\leq', '\\geq', '<', '>', '\\neq',
       '\\to', '\\mapsto', '\\xrightarrow', '\\sqcup', '\\cup', '\\cap', '\\times', '\\quad', '\\qquad', '\\ni',
       '\\not\\in', '\\not\\subseteq', '\\setminus', '\\cdots', '\\dots')


def scan(text):
    """Per character: (in_math, depth, in_comment) for the document body."""
    n = len(text)
    math = [False] * n
    depth = [0] * n
    global MATHBASE, SOFT
    MATHBASE = [0] * n
    SOFT = [0] * n
    base = 0
    sd = 0              # depth of ( ) and \{ \} and \left \right inside math
    comment = [False] * n
    inline = False      # $...$ or \(...\)
    display = 0         # \[...\] or math environments
    d = 0
    i = 0
    in_comment = False
    while i < n:
        c = text[i]
        if in_comment:
            comment[i] = True
            if c == '\n':
                in_comment = False
            math[i] = inline or display > 0
            depth[i] = d
            i += 1
            continue
        if c == '\\':
            # control sequence
            m = re.match(r'\\([A-Za-z@]+\*?|.)', text[i:])
            tok = m.group(0) if m else '\\'
            if tok == '\\(':
                inline = True
                base = d
            elif tok == '\\)':
                inline = False
            elif tok == '\\[':
                display += 1
                base = d
            elif tok == '\\]':
                display = max(0, display - 1)
            elif tok in ('\\begin', '\\end'):
                m2 = re.match(r'\\(begin|end)\{([^}]*)\}', text[i:])
                if m2 and m2.group(2) in MATH_ENVS:
                    display += 1 if m2.group(1) == 'begin' else -1
                    base = d
            if inline or display > 0:
                if tok in ('\\{', '\\left'):
                    sd += 1
                elif tok in ('\\}', '\\right'):
                    sd = max(0, sd - 1)
            else:
                sd = 0
            for k in range(i, min(n, i + len(tok))):
                math[k] = inline or display > 0
                depth[k] = d
                SOFT[k] = sd
            i += len(tok)
            continue
        if c == '%':
            in_comment = True
            comment[i] = True
            math[i] = inline or display > 0
            depth[i] = d
            i += 1
            continue
        if c == '$':
            inline = not inline
            if inline and display == 0:
                base = d
            sd = 0
        if inline or display > 0:
            if c == '(':
                sd += 1
            elif c == ')':
                sd = max(0, sd - 1)
        else:
            sd = 0
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
        math[i] = inline or display > 0
        depth[i] = d
        MATHBASE[i] = base
        SOFT[i] = sd
        i += 1
    return math, depth, comment


def candidates(line, off, math, depth, comment):
    """Possible break points in a line: list of (start, end, kind) for runs of spaces line[start:end]."""
    out = []
    ind = len(line) - len(line.lstrip(' \t'))
    first_comment = next((k for k in range(len(line)) if comment[off + k]), len(line))
    for m in re.finditer(r'[ \t]+', line):
        s, e = m.start(), m.end()
        if s < ind + 1 or e >= first_comment or e >= len(line):
            continue
        if line[e] == '%':
            continue
        # control space: odd number of backslashes before the space
        k, bs = s - 1, 0
        while k >= 0 and line[k] == '\\':
            bs += 1
            k -= 1
        if bs % 2 == 1:
            continue
        before, after = line[:s], line[e:]
        is_math = math[off + s]
        if not is_math:
            stripped = before.rstrip(')}\'"')
            word = re.search(r'(\S+)$', before)
            word = word.group(1) if word else ''
            if re.search(r'[.?!][)}\'"]*$', before) and not any(word.endswith(a) or word.endswith(a + '}') for a in ABBREV) \
                    and re.match(r'[A-Z$\\(]', after) and not re.search(r'\\[a-zA-Z]+\.$', stripped):
                out.append((s, e, 'sentence'))
            elif before.endswith(';'):
                out.append((s, e, 'semicolon'))
            elif before.endswith(':'):
                out.append((s, e, 'colon'))
            elif after.startswith('-- ') or after.startswith('--- '):
                out.append((s, e, 'dash'))
            elif before.endswith(','):
                out.append((s, e, 'comma'))
            elif re.match(r'(and|or) \$', after) and before.endswith('$'):
                out.append((s, e, 'text'))
            elif re.match(r'(%s)\b' % '|'.join(CONJ), after) and depth[off + s] == depth[off + ind]:
                out.append((s, e, 'conj'))
            else:
                out.append((s, e, 'text'))
        else:
            rel = any(after.startswith(r) and (len(after) == len(r) or not after[len(r)].isalpha()) for r in REL) \
                or before.endswith(',') or before.endswith(':')
            if depth[off + s] != MATHBASE[off + s]:
                out.append((s, e, 'mathdeep'))
            elif SOFT[off + s] > 0:
                out.append((s, e, 'mathsoft' if rel else 'mathdeep'))
            elif rel:
                out.append((s, e, 'mathrel'))
            else:
                out.append((s, e, 'math'))
    return out


COST = {'semicolon': 0, 'colon': 1, 'dash': 1, 'comma': 2, 'conj': 3, 'text': 6, 'mathrel': 7, 'math': 10, 'mathsoft': 12, 'mathdeep': 40}


def split_line(line, off, math, depth, comment):
    """Return the pieces (without newline) that replace `line`."""
    ind_str = line[:len(line) - len(line.lstrip(' \t'))]
    cands = candidates(line, off, math, depth, comment)
    # 1. sentences
    cuts = [c for c in cands if c[2] == 'sentence']
    pieces = []
    prev = 0
    for s, e, _ in cuts:
        pieces.append((prev, s))
        prev = e
    pieces.append((prev, len(line)))
    # 2. long pieces: split at clause boundaries, recursively
    final = []
    first = line[len(ind_str):]
    all_math = (math[off + len(ind_str)] if len(ind_str) < len(line) else False) and not first.startswith(('$', '\\('))
    slack = 20 if all_math else 10
    def rec(a, b, top=True):
        seg_len = b if a == 0 else len(ind_str) + (b - a)
        if seg_len <= LIMIT + slack:
            final.append((a, b))
            return
        best = None
        for s, e, kind in cands:
            if kind == 'sentence' or s <= a or e >= b:
                continue
            left = s if a == 0 else len(ind_str) + (s - a)
            right = len(ind_str) + (b - e)
            cost = COST[kind] * 10
            if left > LIMIT:
                cost += (left - LIMIT) * 4 + (1000 if left > LIMIT + 25 else 0)
            else:
                cost += (LIMIT - left) / 8.0
            if left < 30 or right < 25:
                cost += 60
            if best is None or cost < best[0]:
                best = (cost, s, e)
        if best is None:
            final.append((a, b))
            return
        _, s, e = best
        rec(a, s, False)
        rec(e, b, False)
    for a, b in pieces:
        rec(a, b)
    out = []
    for k, (a, b) in enumerate(final):
        text = line[a:b]
        if k == 0:
            out.append(text.rstrip(' \t') if len(final) > 1 else text)
        else:
            out.append(ind_str + text.lstrip(' \t'))
    return out


def split_code(line):
    """TikZ code: break after '; ' (statement ends), greedily, continuation indented by two more spaces."""
    ind = line[:len(line) - len(line.lstrip(' '))]
    parts = re.split(r'(?<=;) +', line.strip())
    if len(parts) == 1:
        return [line]
    out, cur = [], parts[0]
    for p in parts[1:]:
        if len(ind) + len(cur) + 1 + len(p) <= LIMIT:
            cur += ' ' + p
        else:
            out.append(cur)
            cur = p
    out.append(cur)
    res = [ind + out[0]] + [ind + '  ' + o for o in out[1:]]
    norm = lambda t: re.sub(r'\s+', ' ', t.strip())
    assert norm(line) == norm(' '.join(res))
    return res


def main():
    src = open(sys.argv[1]).read()
    math, depth, comment = scan(src)
    lines = src.split('\n')
    out = []
    off = 0
    in_doc = False
    code = 0
    for line in lines:
        if '\\begin{document}' in line:
            in_doc = True
        opens = sum(line.count('\\begin{%s}' % e) for e in CODE_ENVS)
        closes = sum(line.count('\\end{%s}' % e) for e in CODE_ENVS)
        if code == 0 and opens:
            # keep the prose before the code environment on this line as is
            pass
        stripped = line.lstrip()
        if in_doc and code > 0 and not opens and not closes and len(line) > LIMIT + 20 and '%' not in line:
            out.append('\n'.join(split_code(line)))
        elif not in_doc or code > 0 or opens or stripped.startswith('%') or not stripped:
            out.append(line)
        else:
            pieces = split_line(line, off, math, depth, comment)
            # safety: only whitespace may change
            norm = lambda t: re.sub(r'\s+', ' ', t.strip())
            assert norm(line) == norm(' '.join(pieces)), (line, pieces)
            assert all(p.strip() for p in pieces), (line, pieces)
            out.append('\n'.join(pieces))
        code += opens - closes
        off += len(line) + 1
    open(sys.argv[2], 'w').write('\n'.join(out))


main()
