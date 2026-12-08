"""Margin layout check for a tufte-handout PDF.
Usage: python3 layoutcheck.py file.pdf
For each page: lowest margin text (pdftotext -bbox, xMin >= 400), lowest margin ink
(pdftoppm -r 72 -gray, x >= 405, dark < 160), and whether the page has any margin note.
Flags text below 690pt or ink below 692pt."""
import subprocess, sys, re, tempfile, os
pdf = sys.argv[1]
info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
n = int(re.search(r'Pages:\s+(\d+)', info).group(1))
tmp = tempfile.mkdtemp()
def read_pgm(path):
    data = open(path, 'rb').read()
    # parse header: P5\n w h\n maxval\n
    parts = []; i = 0
    while len(parts) < 4:
        while data[i:i+1].isspace(): i += 1
        if data[i:i+1] == b'#':
            while data[i:i+1] != b'\n': i += 1
            continue
        j = i
        while not data[j:j+1].isspace(): j += 1
        parts.append(data[i:j]); i = j
    i += 1
    w, h = int(parts[1]), int(parts[2])
    return w, h, data[i:i+w*h]
bad = []
for p in range(1, n+1):
    xml = subprocess.run(['pdftotext', '-bbox', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout
    words = re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', xml)
    margin = [(float(a), float(b), float(c), float(d), t) for a, b, c, d, t in words if float(a) >= 400 and float(b) > 60]
    low_text = max((w[3] for w in margin), default=0)
    out = os.path.join(tmp, 'p')
    subprocess.run(['pdftoppm', '-r', '72', '-gray', '-f', str(p), '-l', str(p), pdf, out], check=True)
    f = [x for x in os.listdir(tmp) if x.startswith('p') and x.endswith('.pgm')][0]
    w, h, px = read_pgm(os.path.join(tmp, f)); os.remove(os.path.join(tmp, f))
    low_ink = 0
    for y in range(60, h):
        row = px[y*w:(y+1)*w]
        if any(v < 160 for v in row[405:w]):
            low_ink = y
    note = 'note' if margin or low_ink > 60 else 'BARE'
    flag = ''
    if low_text > 690: flag += ' TEXT-OVERFLOW'
    if low_ink > 692: flag += ' INK-OVERFLOW'
    if flag: bad.append(p)
    print(f'p{p:2d}: {note:4s} lowest margin text {low_text:6.1f}  ink {low_ink:4d}{flag}')
print('overflow pages:', bad or 'none')
