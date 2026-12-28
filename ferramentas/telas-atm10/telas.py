"""Telas do Rank-Up no estilo do ATM10: caminhos, seu rank, itens, confirmar e a grade e a confirmação do admin.
Uso: python telas.py <pacote-entrada.zip> <pacote-saida.zip> <skin-isiuz.png> <skin-wesley.png> <minecraft-1.21.1.jar>
A entrada é a saída do icones-hd.py. Posições em pixels da tela (188x231); o texto que muda é escrito pelo SiriusRanks 1.19.0. Só precisa de Pillow."""
import hashlib, io, json, math, os, random, sys, zipfile
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import classes
from rig import hexa
ENTRADA, SAIDA, SK_SIUZ, SK_WES, JAR = sys.argv[1:6]; AQUI = os.path.dirname(os.path.abspath(__file__))
classes.SIUZ, classes.WES = Image.open(SK_SIUZ).convert('RGBA'), Image.open(SK_WES).convert('RGBA')
PACK = zipfile.ZipFile(ENTRADA); JOGO = zipfile.ZipFile(JAR)
def abre(z, n): return Image.open(io.BytesIO(z.read(n))).convert('RGBA')
def cor(h, a=255): return hexa(h) + (a,)
def tom(c, k): return tuple(max(0, min(255, int(v * k))) for v in c[:3]) + (255,)
def mist(a, b, k): return tuple(int(x + (y - x) * k) for x, y in zip(a[:3], b[:3])) + (255,)
CL = {'guerreiro': 'FF5468', 'comerciante': '5BE08A', 'mago': 'B06CFF', 'engenheiro': 'FF9A3D', 'explorador': '4DD8F5', 'normal': '8FB4FF'}
P1, P2, P3, P4, P5, PK = map(cor, ('5E8C8A', '3D6466', '2A4A4E', '1B3438', '12262A', '070F12'))       # pedra ancestral do ATM
O1, O2, O3, O4, O5 = map(cor, ('FFF3A0', 'FFCB3A', 'F09A1A', 'C46A0C', '7E3A08'))      # Allthemodium

# ------------------------------------------------------------ letras
MINI = "_ABCDEFGHIJLMNOPQRSTUVXZWKY0123456789%+-.,$/:"
folha_mini = abre(PACK, 'assets/sirius/textures/gui/v2/mini.png'); LM = folha_mini.width // 45
def mini(im, s, cx, y, c, k=1, sombra='0C0818', lado='c'):
    gl = []
    for ch in s:
        if ch == ' ': gl.append(None); continue
        g = folha_mini.crop((MINI.index(ch) * LM, 0, MINI.index(ch) * LM + LM, 5)); b = g.getbbox(); gl.append(g.crop((0, 0, b[2], 5)))
    w = sum((g.width if g else 2) + 1 for g in gl) - 1; x = cx - w * k // 2 if lado == 'c' else cx if lado == 'e' else cx - w * k
    for d, cc in ((1, sombra), (0, c)):
        xx = x
        for g in gl:
            if g:
                m = g.split()[3].resize((g.width * k, 5 * k), 0); im.paste(cor(cc), (xx + d * k, y + d * k), m)
            xx += ((g.width if g else 2) + 1) * k
    return w * k
ascii_, acc = abre(JOGO, 'assets/minecraft/textures/font/ascii.png'), abre(JOGO, 'assets/minecraft/textures/font/accented.png')
prov = json.loads(JOGO.read('assets/minecraft/font/include/default.json'))['providers']; TAB = {}
for p in prov:
    if p.get('type') == 'bitmap' and 'nonlatin' not in p['file']:
        im = ascii_ if 'ascii' in p['file'] else acc; cw, chh = im.width // len(p['chars'][0]), im.height // len(p['chars'])
        for j, l in enumerate(p['chars']):
            for i, ch in enumerate(l):
                if ch not in TAB and ch.strip('\0 '): TAB[ch] = (im.crop((i * cw, j * chh, i * cw + cw, j * chh + chh)), p['ascent'])
def jogo(im, s, x, y, c, lado='e', k=1):
    """Texto fixo na letra do jogo, pintado no fundo; y = topo da letra maiúscula."""
    w = sum(4 if ch == ' ' else TAB[ch][0].getbbox()[2] + 1 for ch in s) - 1; x = x - w // 2 if lado == 'c' else x - w if lado == 'd' else x
    for d, cc in ((1, tom(cor(c), .25)), (0, cor(c))):
        xx = x
        for ch in s:
            if ch == ' ': xx += 4; continue
            g, asc = TAB[ch]; im.paste(cc, ((xx + d) * k, (y + d + 7 - asc) * k), g.split()[3].resize((g.width * k, g.height * k), 0)); xx += g.getbbox()[2] + 1

# ------------------------------------------------------------ peças
def pt(im, x, y, c):
    if 0 <= x < im.width and 0 <= y < im.height: im.putpixel((x, y), c)
def viga(im, x, y, n, deitada, rnd, esp=6):
    """Moldura grande: pedra ancestral com filete de Allthemodium. Carta (esp 5): barra inteira de metal, com brilho diagonal."""
    for i in range(n):
        for j in range(esp):
            if esp == 6: c = (PK, P2, P3, O2 if i % 9 else O1, O4, PK)[j]; c = P5 if j in (1, 2) and i % 12 == 0 else c
            else: c = (PK, O1, O2, O4, PK)[j]; c = O1 if j in (2, 3) and (i + j) % 17 in (3, 4) else O5 if j == 3 and i % 11 == 0 else c
            pt(im, *((x + i, y + j) if deitada else (x + j, y + i)), c)
def no(im, cx, cy, ac, r=4):
    """Canto quadrado de bloco de metal, com a gema do caminho."""
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            m = max(abs(x), abs(y)); pt(im, cx + x, cy + y, PK if m == r else (O1 if x + y < 0 else O4) if m == r - 1 else PK if m == r - 2 and r > 3 else tom(cor(ac), 1.3 if x + y < 0 else .75))
    pt(im, cx, cy, cor('FFFFFF'))
def moldura(im, x, y, w, h, ac, rnd, esp=6):
    viga(im, x, y, w, True, rnd, esp); viga(im, x, y + h - esp, w, True, rnd, esp); viga(im, x, y, h, False, rnd, esp); viga(im, x + w - esp, y, h, False, rnd, esp)
    m = esp // 2; r = 4 if esp == 6 else 3
    for cx in (x + m, x + w - 1 - m):
        for cy in (y + m, y + h - 1 - m): no(im, cx, cy, ac, r)
def relevo(im, x, y, w, h, c, brilho=False):
    c = cor(c) if isinstance(c, str) else c
    for j in range(h):
        for i in range(w):
            if (i in (0, w - 1)) and (j in (0, h - 1)): continue
            b = i in (0, w - 1) or j in (0, h - 1)
            q = PK if b else tom(c, 1.55) if j == 1 else tom(c, .55) if j == h - 2 else tom(c, 1.25) if i == 1 else tom(c, .7) if i == w - 2 else tom(c, 1.12 - .34 * j / h)
            pt(im, x + i, y + j, q)
def placa(im, cx, y, w, h, ac):
    """Placa de nome: pedra ancestral com borda de Allthemodium."""
    x = cx - w // 2; relevo(im, x, y, w, h, '1B3438'); d = ImageDraw.Draw(im); d.rectangle((x + 1, y + 1, x + w - 2, y + h - 2), outline=O3); d.line((x + 1, y + 1, x + w - 2, y + 1), fill=O1); d.line((x + 1, y + h - 2, x + w - 2, y + h - 2), fill=O4)
    if h > 14:
        for sx in (x + 10, x + w - 11): estrela(im, sx, y + h // 2, ac)
ESTRELA = ('.....k.....', '....kyk....', '....kyk....', 'kkkkyyykkkk', 'koyyywyyyok', '.kooywyook.', '..kooyook..', '..kyoooyk..', '.kyookooyk.', '.kokk.kkok.', '.kk.....kk.')
def estrela(im, cx, cy, ac):
    """Estrela do All the Mods, desenho próprio."""
    for j, l in enumerate(ESTRELA):
        for i, ch in enumerate(l):
            if ch != '.': pt(im, cx - 5 + i, cy - 5 + j, {'k': cor('7E2408'), 'y': O2, 'o': O3, 'w': cor('FFFBE0')}[ch])
def fundo_menu(rnd, ac='FFB52E'):
    """Parede de tijolo ancestral, com pontos de minério dos três metais."""
    im = Image.new('RGBA', (188, 231)); p = im.load()
    for y in range(12, 226):
        for x in range(6, 182):
            f = (y - 12) // 9; bx = (x + f % 2 * 9) % 18; by = (y - 12) % 9; k = 1 - (y - 12) / 520
            c = cor('081416') if by == 8 or bx == 17 else cor('15302F') if by == 0 or bx == 0 else cor('102625'); p[x, y] = tom(c, k * rnd.choice((.94, 1, 1, 1.07)))
    for _ in range(26):
        x, y = rnd.randrange(10, 176), rnd.randrange(16, 220); c = cor(rnd.choice(('F09A1A', '2BC4AE', 'B24BE8'))); pt(im, x, y, tom(c, .8)); pt(im, x + 1, y, tom(c, .55)); pt(im, x, y + 1, tom(c, .45))
    return im
def rodape_escondido(im, y0=135, y1=147):
    """Faixa da cor do rótulo 'Inventário' (404040): é ela que esconde o texto do jogo."""
    d = ImageDraw.Draw(im); d.rectangle((6, y0, 181, y1), fill=PK); d.rectangle((6, y0 + 1, 181, y1 - 1), fill=(64, 64, 64, 255))
    for y, c in ((y0 - 2, PK), (y0 - 1, P1), (y0, P3), (y1, P3), (y1 + 1, P5), (y1 + 2, PK)): d.line((6, y, 181, y), fill=c)
    d.line((6, y0 + 1, 181, y0 + 1), fill=(38, 38, 44, 255))
    for x in (8, 179): no(im, x, (y0 + y1) // 2, 'F2B634', 3)
def letreiro(im, s, cx, y, ouro=True):
    """Título grande com volume: miolo dourado em degradê, contorno e sombra."""
    b = Image.new('RGBA', (200, 24)); w = mini(b, s, 100, 4, 'FFFFFF', 2, 'FFFFFF' if False else '000000'); m = Image.new('L', b.size)
    lim = Image.new('RGBA', (200, 24)); x = 100 - w // 2
    gl = Image.new('RGBA', (200, 24)); mini(gl, s, 100, 4, 'FFFFFF', 2, 'FF00FF')
    px = gl.load()
    for j in range(24):
        for i in range(200):
            m.putpixel((i, j), 255 if px[i, j][:3] == (255, 255, 255) and px[i, j][3] else 0)
    borda = m.filter(ImageFilter.MaxFilter(3)); im.paste(cor('5A1606'), (cx - 100, y - 4 + 1), borda); im.paste(cor('C23A0E'), (cx - 100, y - 4), borda)
    for j in range(4, 14):
        faixa = Image.new('L', b.size); faixa.paste(m.crop((0, j, 200, j + 1)), (0, j)); im.paste(mist(cor('FFF04A'), cor('FF9A0A'), (j - 4) / 9), (cx - 100, y - 4), faixa)

# ------------------------------------------------------------ cenários (em 2x, com três planos)
def grad(w, h, cs):
    im = Image.new('RGBA', (w, h)); d = ImageDraw.Draw(im); n = len(cs) - 1
    for y in range(h):
        t = y / (h - 1) * n; i = min(n - 1, int(t)); d.line((0, y, w, y), fill=mist(cor(cs[i]), cor(cs[i + 1]), t - i))
    return im
def raios(im, cx, cy, c, a=46, n=14):
    r = Image.new('RGBA', im.size); d = ImageDraw.Draw(r)
    for i in range(n):
        t = i * 2 * math.pi / n; e = math.pi / n * .5; d.polygon([(cx, cy)] + [(cx + 260 * math.cos(t + s), cy + 260 * math.sin(t + s)) for s in (-e, e)], fill=cor(c, a))
    im.alpha_composite(r.filter(ImageFilter.GaussianBlur(1.5)))
def halo(im, cx, cy, r, c, a):
    h = Image.new('RGBA', im.size, cor(c, 0)); ImageDraw.Draw(h).ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor(c, a)); im.alpha_composite(h.filter(ImageFilter.GaussianBlur(r * .45)))
def cenario(n, w, h):
    rnd = random.Random(n); d = lambda i: ImageDraw.Draw(i); L = Image.new('RGBA', (w, h)); M = Image.new('RGBA', (w, h)); cx = w // 2
    if n == 'guerreiro':
        im = grad(w, h, ['2A0B22', '7A1B34', 'E2563A', 'FFB45C']); halo(im, cx, 78, 34, 'FFE08A', 210); raios(im, cx, 78, 'FFD27A')
        a = d(L)
        for x, t, l in ((2, 62, 16), (24, 78, 12), (70, 70, 14), (86, 54, 16)):
            a.rectangle((x, t, x + l, h), fill=cor('6B1C38'))
            for q in range(x, x + l, 5): a.rectangle((q, t - 4, q + 2, t), fill=cor('6B1C38'))
            a.rectangle((x + l // 2 - 1, t + 9, x + l // 2 + 1, t + 15), fill=cor('FFD27A'))
        a = d(M); a.rectangle((0, 112, w, h), fill=cor('35102A'))
        for x in range(0, w, 9): a.rectangle((x, 106, x + 5, 112), fill=cor('35102A'))
        for x in (10, 82): a.line((x, 72, x, 112), fill=cor('1E0A1C'), width=2); a.polygon([(x + 1, 73), (x + 13, 76), (x + 9, 82), (x + 13, 89), (x + 1, 88)], fill=cor('D9304A'))
        brasas = ('FFB45C', 'FF6A4D')
    elif n == 'comerciante':
        im = grad(w, h, ['0C2B2A', '1F6B4A', '7CC268', 'FFE39A']); halo(im, cx, 72, 32, 'FFF3B8', 190); raios(im, cx, 72, 'FFF0B0', 38)
        a = d(L)
        for x, t, l in ((0, 58, 22), (26, 72, 18), (66, 66, 18), (86, 52, 22)): a.rectangle((x, t, x + l, h), fill=cor('256B50')); a.polygon([(x - 3, t), (x + l + 3, t), (x + l // 2, t - 13)], fill=cor('1C5442')); a.rectangle((x + 5, t + 8, x + 9, t + 13), fill=cor('FFE28A'))
        a = d(M); a.rectangle((0, 116, w, h), fill=cor('4A2A15')); a.line((0, 117, w, 117), fill=cor('8A5630'), width=2)
        for x0 in (-6, w - 34):                                          # toldos
            for i in range(5): a.polygon([(x0 + i * 8, 62), (x0 + i * 8 + 8, 62), (x0 + i * 8 + 8, 76), (x0 + i * 8 + 4, 80), (x0 + i * 8, 76)], fill=cor('F5F3FF' if i % 2 else 'E0364C'))
            a.rectangle((x0 + 4, 78, x0 + 6, 118), fill=cor('5A3320')); a.rectangle((x0 + 34, 78, x0 + 36, 118), fill=cor('5A3320'))
            for i, c in enumerate(('F2B634', 'E0364C', '7CC268', 'F2B634')): a.ellipse((x0 + 6 + i * 7, 109, x0 + 12 + i * 7, 115), fill=cor(c))
        brasas = ('FFE28A', 'FFF3B8')
    elif n == 'mago':
        im = grad(w, h, ['120626', '3A1068', '8A2FC8', 'F08BFF']); a = d(im)
        for _ in range(40): x, y = rnd.randrange(w), rnd.randrange(90); im.putpixel((x, y), cor(rnd.choice(('FFFFFF', 'B9A6FF', '4DFFF3'))))
        halo(im, cx, 80, 40, 'E3B5FF', 150); a = d(L)
        a.ellipse((cx - 46, 34, cx + 46, 126), outline=cor('4DFFF3', 230), width=2); a.ellipse((cx - 38, 42, cx + 38, 118), outline=cor('C79BFF', 230), width=1)
        for k in range(12):
            t = k * math.pi / 6; x, y = cx + 42 * math.cos(t), 80 + 42 * math.sin(t); a.rectangle((x - 2, y - 2, x + 2, y + 2), outline=cor('FFFFFF', 230))
        for k in range(3): a.polygon([(cx + 38 * math.cos(t + k * .7), 80 + 38 * math.sin(t + k * .7)) for t in (0, 2.09, 4.19)], outline=cor('C79BFF', 170))
        a = d(M)
        for x, y, s in ((8, 96, 10), (92, 88, 12), (80, 118, 8), (18, 124, 8)):
            a.polygon([(x, y - s * 1.6), (x + s * .6, y), (x, y + s), (x - s * .6, y)], fill=cor('8B46F5')); a.polygon([(x, y - s * 1.6), (x, y + s), (x - s * .6, y)], fill=cor('C79BFF'))
        a.polygon([(0, 136), (30, 128), (70, 131), (w, 126), (w, h), (0, h)], fill=cor('1D0F46')); brasas = ('4DFFF3', 'E3B5FF')
    elif n == 'engenheiro':
        im = grad(w, h, ['1C1420', '4A2520', 'B5561C', 'FFC25C']); halo(im, cx, 88, 34, 'FFD98A', 190); raios(im, cx, 88, 'FFC25C', 34)
        def roda(a, x, y, r, c, nn=10):
            for k in range(nn): t = k * 2 * math.pi / nn; q = [(x + (r + (5 if s2 else -1)) * math.cos(t + s), y + (r + (5 if s2 else -1)) * math.sin(t + s)) for s, s2 in ((-.17, 0), (-.13, 1), (.13, 1), (.17, 0))]; a.polygon(q, fill=c)
            a.ellipse((x - r, y - r, x + r, y + r), fill=c); a.ellipse((x - r * .5, y - r * .5, x + r * .5, y + r * .5), fill=(0, 0, 0, 0))
        a = d(L); roda(a, 14, 66, 22, cor('7A3A1E')); roda(a, 88, 52, 26, cor('7A3A1E'), 12); a = d(M); roda(a, 92, 112, 16, cor('3E1F1C')); roda(a, 6, 116, 14, cor('3E1F1C'))
        for x in (24, 78): a.rectangle((x, 0, x + 5, 60), fill=cor('3E2A33')); a.line((x + 1, 0, x + 1, 60), fill=cor('8A6A6E')); a.rectangle((x - 2, 56, x + 7, 61), fill=cor('5A3D46'))
        halo(im, cx, 60, 26, 'FFD04A', 160); a.rectangle((0, 128, w, h), fill=cor('2A1A22')); [a.rectangle((x, 128, x + 6, 131), fill=cor('F2B634')) for x in range(0, w, 12)]; brasas = ('FFE07A', 'FF9A3D')
    else:
        im = grad(w, h, ['123A6B', '2C8AC0', '8FE0EA', 'FFF0C2']); halo(im, 74, 44, 16, 'FFFBE0', 255); raios(im, 74, 44, 'FFFFFF', 30); a = d(im)
        for x, y in ((6, 40), (62, 28), (34, 54)): [a.rectangle((x + p, y + q, x + p + l, y + q + 4), fill=cor('FFFFFF', 255)) for p, q, l in ((0, 4, 24), (5, 0, 13))]
        a = d(L)
        for x, y, r in ((18, 56, 44), (62, 72, 34), (96, 50, 46)): a.polygon([(x, y), (x + r, y + r * 1.5), (x - r, y + r * 1.5)], fill=cor('3D7FA6')); a.polygon([(x, y), (x + r * .28, y + r * .42), (x + r * .08, y + r * .34), (x - r * .1, y + r * .46), (x - r * .28, y + r * .42)], fill=cor('F2FBFF'))
        a = d(M); a.polygon([(0, 116), (36, 108), (72, 114), (w, 104), (w, h), (0, h)], fill=cor('1F6B4A'))
        for x, y in ((6, 120), (20, 126), (88, 114), (98, 122)): [a.polygon([(x, y - 30 + k * 7), (x + 5 + k * 2, y - 16 + k * 7), (x - 5 - k * 2, y - 16 + k * 7)], fill=cor('14503A')) for k in range(3)]
        brasas = ('FFFFFF', 'FFF0C2')
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(1.1))); neb = Image.new('RGBA', (w, h), im.getpixel((2, int(h * .7)))[:3] + (46,)); im.alpha_composite(neb); im.alpha_composite(M)
    return im, brasas, rnd

def carta(n, w=54, h=78, dy=-14):
    """Carta em 2x: cenário, sombra do boneco, boneco saindo da moldura, moldura e placa. Margem de 2 pixels da tela de cada lado."""
    W, H = w * 2, h * 2; ac = CL[n]; x, y, cw, ch = 3, 7, w - 6, h - 11; o = Image.new('RGBA', (W, H))
    ix, iy, iw, ih = (x + 4) * 2, (y + 4) * 2, (cw - 8) * 2, (ch - 8) * 2
    s = Image.new('RGBA', (W, H)); ImageDraw.Draw(s).rectangle((x * 2 + 3, y * 2 + 5, (x + cw) * 2 + 2, (y + ch) * 2 + 4), fill=(0, 0, 0, 170)); o.alpha_composite(s.filter(ImageFilter.GaussianBlur(2)))
    cen, brasas, rnd = cenario(n, W, H); fig = ImageChops.offset(dict(classes.FIG)[n](), 0, dy); fig = fig.crop((0, 0, W, H)) if fig.height >= H else fig
    for _ in range(26): a, b = rnd.randrange(12, W - 12), rnd.randrange(22, H - 40); cen.putpixel((a, b), cor(rnd.choice(brasas))); cen.putpixel((a + 1, b), cor(rnd.choice(brasas)))
    A = fig.split()[3]; sm = Image.new('RGBA', (W, H)); sm.paste((10, 4, 24, 190), (-5, 6), A.crop((0, 0, W, H))); cen.alpha_composite(sm.filter(ImageFilter.GaussianBlur(3)))
    vin = Image.new('L', (W, H), 80); ImageDraw.Draw(vin).ellipse((-6, 6, W + 6, H - 16), fill=0); esc = Image.new('RGBA', (W, H), (4, 10, 12, 255)); esc.putalpha(vin.filter(ImageFilter.GaussianBlur(14))); cen.alpha_composite(esc)
    o.paste(cen.crop((ix, iy, ix + iw, iy + ih)), (ix, iy))
    f1 = Image.new('RGBA', (w, h)); moldura(f1, x, y, cw, ch, ac, random.Random(n + 'm'), 5); f2 = f1.resize((W, H), 0)
    dentro = Image.new('L', (W, H)); ImageDraw.Draw(dentro).rectangle((ix, iy, ix + iw - 1, iy + ih - 1), fill=255)
    sombra = Image.new('RGBA', (W, H)); sombra.paste((0, 0, 0, 200), (2, 3), f2.split()[3]); sombra = sombra.filter(ImageFilter.GaussianBlur(1.6)); o.paste(Image.alpha_composite(o, sombra), (0, 0), dentro)
    # atrás da moldura vai só o pé; do cinto para cima o boneco passa na frente dela
    corte = Image.new('L', (W, H)); ImageDraw.Draw(corte).rectangle((0, 0, W, iy + ih - 26), fill=255)
    baixo = Image.composite(fig, Image.new('RGBA', (W, H)), dentro); o.alpha_composite(baixo); o.alpha_composite(f2)
    frente = Image.composite(fig, Image.new('RGBA', (W, H)), corte); sf = Image.new('RGBA', (W, H)); sf.paste((0, 0, 0, 150), (2, 3), frente.split()[3]); sf = sf.filter(ImageFilter.GaussianBlur(1.5))
    o.paste(Image.alpha_composite(o, sf), (0, 0), f2.split()[3].point(lambda v: 255 if v else 0)); o.alpha_composite(frente)
    pl = Image.new('RGBA', (w, h)); placa(pl, w // 2, h - 15, w - 2, 12, ac); mini(pl, n.upper(), w // 2, h - 12, 'FFFFFF'); o.alpha_composite(pl.resize((W, H), 0))
    return o

# ------------------------------------------------------------ peças das telas
def caixa_escura(im, x, y, w, h, c='071113', luz=None):
    d = ImageDraw.Draw(im); d.rectangle((x, y, x + w - 1, y + h - 1), fill=cor(c)); d.line((x, y, x + w - 1, y), fill=PK); d.line((x, y, x, y + h - 1), fill=PK)
    d.line((x + 1, y + h - 1, x + w - 1, y + h - 1), fill=P5); d.line((x + w - 1, y + 1, x + w - 1, y + h - 1), fill=P5)
def galho(im, x0, y0, x1, y1, rnd, vivo=True):
    """Cabo de energia: capa de pedra e miolo aceso (ou apagado)."""
    n = max(abs(x1 - x0), abs(y1 - y0)); v = abs(y1 - y0) > abs(x1 - x0)
    for k, c in ((2, PK), (1, None)):
        for i in range(n + 1):
            x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for q in range(-k, k + 1):
                cc = c or ((cor('9BFFF0') if i % 6 < 2 else cor('2BC4AE')) if vivo and q == 0 else P2 if q == 0 else P3 if q < 0 else P4); pt(im, x + (q if v else 0), y + (0 if v else q), cc)
def medalhao(im, cx, cy, r, ac, aceso=True, dentro='0A1A1B'):
    """Casa quadrada de máquina: aro de metal, cantos com parafuso e fundo afundado."""
    a = cor(ac)
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            m = max(abs(x), abs(y)); q = abs(x) + abs(y)
            if q == 2 * r: continue
            c = PK if m == r else ((tom(a, 1.35) if x + y < 0 else tom(a, .7)) if aceso else (P2 if x + y < 0 else P4)) if m == r - 1 else (tom(a, .5) if aceso else P5) if m == r - 2 and r > 9 else mist(cor(dentro), a, .22 * (1 - m / r) if aceso else 0)
            pt(im, cx + x, cy + y, c)
def base(titulo, seed, ac='B24BE8', larg=118):
    r = random.Random(seed); im = fundo_menu(r); moldura(im, 0, 8, 188, 222, ac, r); rodape_escondido(im); placa(im, 94, 0, larg, 18, ac); letreiro(im, titulo, 94, 3); return im, r
def seta(im, cx, y):
    for j, l in enumerate(('....k....', '...kwk...', '..kwgwk..', '.kwgggwk.', 'kwgggggwk', 'kkkgggkkk', '..kgggk..', '..kgggk..', '..kGGGk..', '..kkkkk..')):
        for i, ch in enumerate(l):
            if ch != '.': pt(im, cx - 4 + i, y + j, {'k': PK, 'w': cor('FFFFFF'), 'g': cor('FFF0B0'), 'G': cor('FFD04A')}[ch])
def visto(im, x, y, ok=True):
    P = ((0, 2), (1, 3), (2, 4), (3, 3), (4, 2), (5, 1), (6, 0)) if ok else ((0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (4, 0), (3, 1), (1, 3), (0, 4))
    for a, b in P: pt(im, x + a, y + b + 1, PK); pt(im, x + a, y + b, cor('5BE08A' if ok else 'FF7A6B'))

def icone_peca(im, nome, x, y): im.alpha_composite(Image.open(os.path.join(AQUI, nome + '.png')).convert('RGBA'), (x, y))
def ampliado(f, w, h, k, *a):
    q = Image.new('RGBA', (w, h)); f(q, 1, 0, *a); return q.resize((w * k, h * k), 0)
def rodape(im, rotulo=None, x1=175):
    caixa_escura(im, 13, 206, x1 - 13, 16)
    if rotulo: jogo(im, rotulo, 19, 211, 'B8D4D2')
def cabecalho(im, peca=None):
    caixa_escura(im, 13, 25, 162, 29)
    if peca: icone_peca(im, peca, 22, 31)
def sim_nao(im):
    relevo(im, 13, 150, 71, 52, '17806F'); relevo(im, 103, 150, 71, 52, '7A2E46')
    im.alpha_composite(ampliado(visto, 9, 8, 3), (36, 156)); im.alpha_composite(ampliado(visto, 9, 8, 3, False), (127, 156))
    jogo(im, 'Sim', 48, 187, 'FFFFFF', 'c'); jogo(im, 'Não', 138, 187, 'FFFFFF', 'c')
def esquerda(im, x, y): [pt(im, x + abs(a), y + a, cor('FFFFFF')) for a in range(-3, 4)]; [pt(im, x + a, y, cor('FFFFFF')) for a in range(8)]
MEDALHAS = [(22 + 18 * (i % 2), 35 + 18 * i) for i in range(6)]          # espaços 0, 10, 18, 28, 36 e 46 do menu
def tela_caminhos():
    im, _ = base('CAMINHOS', 3); relevo(im, 157, 206, 18, 17, '7A2E46'); esquerda(im, 162, 214); return im
def tela_rank():
    im, r = base('SEU RANK', 11)
    for i in range(5): galho(im, *MEDALHAS[i], *MEDALHAS[i + 1], r, i >= 4)
    for i, (x, y) in enumerate(MEDALHAS): medalhao(im, x, y, 10, 'FFC93C' if i == 4 else '2BC4AE' if i == 5 else '3D6466', i >= 4)
    galho(im, 55, 24, 55, 131, r); medalhao(im, 78, 46, 20, 'FFC93C'); galho(im, 62, 72, 174, 72, r)
    d = ImageDraw.Draw(im); d.rectangle((102, 56, 173, 61), fill=PK); d.rectangle((103, 57, 172, 60), fill=cor('1B3438'))
    for x in DIVISAS: d.line((103 + x, 57, 103 + x, 60), fill=PK)
    for i, n in enumerate(('moeda', 'caixa', 'bandeira')): caixa_escura(im, 62, 78 + i * 18, 113, 17); icone_peca(im, n, 63, 78 + i * 18)
    relevo(im, 13, 150, 106, 34, 'D9820F'); d.line((16, 152, 115, 152), fill=O1); seta(im, 29, 162); jogo(im, 'Subir de rank', 40, 163, 'FFFFFF')
    relevo(im, 121, 150, 54, 34, '17806F'); jogo(im, 'Itens', 148, 163, 'FFFFFF', 'c')
    for x, w, c, n in ((13, 52, '8A35BE', 'Prêmios'), (67, 52, '17806F', 'Caminho'), (121, 54, '7A2E46', 'Sair')): relevo(im, x, 186, w, 17, c); jogo(im, n, x + w // 2, 191, 'FFFFFF', 'c')
    rodape(im, 'Saldo'); return im
def tela_itens():
    im, _ = base('ITENS', 5, larg=100); cabecalho(im, 'caixa')
    for i in range(6):
        x, y = 13 + i % 3 * 54, 60 + i // 3 * 36; caixa_escura(im, x + 1, y, 52, 34); medalhao(im, x + 27, y + 11, 9, '3F7F80')
    relevo(im, 13, 150, 106, 52, 'D9820F'); ImageDraw.Draw(im).line((16, 152, 115, 152), fill=O1); icone_peca(im, 'caixa', 57, 159); jogo(im, 'Entregar itens', 66, 184, 'FFFFFF', 'c')
    relevo(im, 121, 150, 54, 52, '7A2E46'); esquerda(im, 144, 168); jogo(im, 'Voltar', 148, 184, 'FFFFFF', 'c'); rodape(im); return im
def tela_confirmar():
    im, _ = base('RANK-UP', 7); cabecalho(im); seta(im, 31, 35); caixa_escura(im, 13, 62, 162, 64); medalhao(im, 46, 94, 21, 'FFC93C'); sim_nao(im); rodape(im, 'Saldo'); return im
def tela_admin_confirmar():
    im, r = base('RANKS', 9, larg=100); caixa_escura(im, 13, 21, 162, 30); medalhao(im, 40, 35, 10, 'FFC93C')
    for x, c, n in ((13, '3F7F80', 'HOJE'), (115, 'FFC93C', 'VIRA')): caixa_escura(im, x, 58, 60, 70); mini(im, n, x + 30, 62, 'B8D4D2'); medalhao(im, x + 30, 91, 20, c)
    galho(im, 74, 91, 114, 91, r); im.alpha_composite(deitada(), (89, 86)); sim_nao(im); rodape(im); return im
def deitada():
    q = Image.new('RGBA', (11, 11)); seta(q, 5, 0); return q.rotate(-90)
ABAS = ('normal', 'guerreiro', 'comerciante', 'mago', 'engenheiro', 'explorador')
def tela_grade(k):
    ac = CL[ABAS[k]]; im, r = base('RANKS', 21, ac, 100); caixa_escura(im, 13, 21, 162, 30); medalhao(im, 40, 35, 10, ac)
    for i in range(36):
        n = (1 if k == 0 else 11) + i; medalhao(im, 22 + i % 9 * 18, 71 + i // 9 * 18, 9, 'FFC93C' if n % 10 == 0 else '3F7F80')
    for i, a in enumerate(ABAS):
        x, y = 13 + i % 3 * 54, 149 + i // 3 * 18; relevo(im, x, y, 53, 17, tom(cor(CL[a]), .72 if i == k else .3))
        if i == k: ImageDraw.Draw(im).rectangle((x + 1, y + 1, x + 51, y + 15), outline=cor('FFE28A'))
        mini(im, a.upper(), x + 27, y + 6, 'FFFFFF' if i == k else 'CFC8E8')
    for x, v in ((49, 1), (121, -1)):
        relevo(im, x, 185, 17, 17, '17806F')
        for a in range(5):
            for b in range(-a, a + 1): pt(im, x + (6 if v > 0 else 10) + a * v, 193 + b, cor('FFFFFF'))
    caixa_escura(im, 68, 185, 51, 17); rodape(im, None, 118); jogo(im, 'Clique no rank', 19, 211, 'FFE28A'); relevo(im, 121, 206, 54, 17, '7A2E46'); jogo(im, 'Voltar', 148, 211, 'FFFFFF', 'c'); return im

# ------------------------------------------------------------ pacote
T, F = 'assets/sirius/textures/gui/v2/', 'assets/sirius/font/v2/'
arq = {n: PACK.read(n) for n in PACK.namelist() if not n.endswith('/')}
def grava(n, im): b = io.BytesIO(); im.save(b, 'PNG', optimize=True); arq[T + n] = b.getvalue()
def bitmap(n, y, h, chars): return {'type': 'bitmap', 'file': 'sirius:gui/v2/' + n, 'height': h, 'ascent': 22 - y, 'chars': chars}   # y na imagem de 188x231
def fixa(im, x, y): im.putpixel((x, y), im.getpixel((x, y)) if im.getpixel((x, y))[3] else (0, 0, 0, 1))   # o jogo mede a letra pela última coluna pintada
DIVISAS = [71 * i // 5 - 1 for i in range(1, 5)]
if __name__ == '__main__':
    for n, f in (('rankup', tela_rank), ('rankup-itens', tela_itens), ('rankup-confirmar', tela_confirmar), ('rankup-caminho', tela_caminhos), ('rankup-admin-confirmar', tela_admin_confirmar)): grava(n + '.png', f())
    for k in range(6): grava(f'rankup-admin-abas{k}.png', tela_grade(k))
    rank = []
    for i, n in enumerate(ABAS[1:]):                                      # cartas em 2x: E0C4 a E0C8
        c = carta(n); fixa(c, 107, 80); grava(f'carta-{n}.png', c); rank.append(bitmap(f'carta-{n}.png', 50 if i < 3 else 147, 78, [chr(0xE0C4 + i)]))
    b = Image.new('RGBA', (70, 4 * 35))                                   # progresso: E781 a E7A3, de 2 em 2 pixels, cinza para o servidor pintar
    for k in range(1, 36):
        for x in range(2 * k):
            if x not in DIVISAS:
                for j, v in enumerate((255, 225, 190, 140)): b.putpixel((x, 4 * k - 4 + j), (v, v, v, 255))
        fixa(b, 2 * k - 1, 4 * k - 4)
    grava('rank-barra.png', b); rank.append(bitmap('rank-barra.png', 57, 4, [chr(0xE780 + k) for k in range(1, 36)]))
    v = Image.new('RGBA', (16, 8)); visto(v, 0, 1); visto(v, 8, 1, False); fixa(v, 7, 0); fixa(v, 15, 0); grava('rank-visto.png', v)
    rank += [bitmap('rank-visto.png', 82 + 18 * i, 8, [chr(0xE7B0 + 2 * i) + chr(0xE7B1 + 2 * i)]) for i in range(3)]
    arq[F + 'rank.json'] = json.dumps({'providers': rank}).encode()
    # símbolos de rank em alta: folha de 72 para o ícone grande (36 pixels), folha de 36 para a escada (18 pixels)
    INI = {'normal': 0xE100, 'mago': 0xE200, 'engenheiro': 0xE300, 'guerreiro': 0xE600, 'comerciante': 0xE640, 'explorador': 0xE680}
    L = [(c, n) for c in INI for n in range(1 if c == 'normal' else 11, 51)]; linhas = -(-len(L) // 16); g, p = Image.new('RGBA', (16 * 72, linhas * 72)), Image.new('RGBA', (16 * 36, linhas * 36))
    for i, (c, n) in enumerate(L):
        x, y = i % 16, i // 16; ic = abre(PACK, f'assets/sirius/textures/item/rank/{c}_{n:02d}.png'); assert ic.size == (64, 64), 'use a saída do icones-hd.py'
        g.paste(ic, (x * 72 + 4, y * 72 + 4)); fixa(g, x * 72 + 71, y * 72 + 36); p.paste(ic.resize((32, 32), Image.BOX), (x * 36 + 2, y * 36 + 2)); fixa(p, x * 36 + 35, y * 36 + 18)
    grava('rank-grande.png', g); grava('rank-escada.png', p); ch = [chr(INI[c] + n) for c, n in L] + ['\0'] * (16 * linhas - len(L)); chars = [''.join(ch[i:i + 16]) for i in range(0, len(ch), 16)]
    for n in (19, 64, 67): arq[f'{F}r{n}.json'] = json.dumps({'providers': [bitmap('rank-grande.png', n + 9, 36, chars)]}).encode()
    for i in range(6): arq[f'{F}t{17 + 18 * i}.json'] = json.dumps({'providers': [bitmap('rank-escada.png', 26 + 18 * i, 18, chars)]}).encode()
    # alturas de texto que o SiriusRanks usa e o pacote ainda não tinha (o número da fonte é y - 9)
    for t, ns in (('j', (20, 21, 34, 74, 92, 110, 202)), ('m', (21, 22, 35, 70, 75, 93, 111, 203))):
        for n in ns:
            if f'{F}{t}{n}.json' in arq: continue
            m = 33 if t == 'j' else 34; d = json.loads(arq[f'{F}{t}{m}.json'])
            for q in d['providers']:
                if 'ascent' in q: q['ascent'] += m - n
            arq[f'{F}{t}{n}.json'] = json.dumps(d).encode()
    with zipfile.ZipFile(SAIDA, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as o:
        for n in sorted(arq): i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; o.writestr(i, arq[n])
    print('sha1', hashlib.sha1(open(SAIDA, 'rb').read()).hexdigest(), os.path.getsize(SAIDA))
