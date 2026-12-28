"""Desenha a tela de escolha dos 5 caminhos e os ícones de rank dos caminhos e regrava o pacote.
Uso: python gerar-caminhos.py <pacote-entrada.zip> <pacote-saida.zip> <skin-isiuz.png> <skin-wesley.png>
Rodar de novo sobre a própria saída dá o mesmo pacote. Precisa de Pillow."""
import colorsys, hashlib, io, json, sys, zipfile
from PIL import Image

ENTRADA, SAIDA, SIUZ, WESLEY = sys.argv[1:5]
z = zipfile.ZipFile(ENTRADA)
arq = {n: z.read(n) for n in z.namelist() if not n.endswith('/')}
T = 'assets/sirius/textures/'
def abre(n): return Image.open(io.BytesIO(arq[n])).convert('RGBA')
def grava(n, im):
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True); arq[n] = b.getvalue()
def cor(h, a=255): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

# ------------------------------------------------------------------ personagens (frente da skin real + roupa por cima)
LX, LY, LW, LH = 5, 6, 26, 26   # margem para chapéu e ferramentas; o corpo aparece até a cintura

def frente(skin):
    s = Image.open(skin).convert('RGBA'); o = Image.new('RGBA', (LW, LH))
    a = 3 if s.getpixel((54, 20))[3] == 0 else 4
    def p(x, y, w, h, dx, dy): o.alpha_composite(s.crop((x, y, x + w, y + h)), (LX + dx, LY + dy))
    for camada in (0, 1):
        k = 16 * camada
        p(20, 20 + k, 8, 12, 4, 8); p(44, 20 + k, a, 12, 4 - a, 8)
        p(36 + 16 * camada, 52, a, 12, 12, 8)
        p(8 + 32 * camada, 8, 8, 8, 4, 0)
    return o

def r(im, c, x, y, w=1, h=1):
    for i in range(w):
        for j in range(h):
            if 0 <= LX + x + i < LW and 0 <= LY + y + j < LH: im.putpixel((LX + x + i, LY + y + j), cor(c))

def atras(im, desenha):
    f = Image.new('RGBA', im.size); desenha(f); f.alpha_composite(im); return f

def guerreiro():
    im = frente(SIUZ)
    def espadas(f):
        for i in range(11):                       # duas espadas cruzadas nas costas
            for x, s in ((-4 + i, 1), (19 - i, -1)):
                r(f, 'DDE6F2', x, -3 + i); r(f, '8C9BB5', x + s, -3 + i)
    im = atras(im, espadas)
    r(im, '5B6478', 4, 8, 8, 9); r(im, '9AA6BC', 5, 9, 6, 6); r(im, 'C9D3E4', 5, 9, 6, 1); r(im, '5B6478', 7, 10, 2, 6)
    r(im, 'E0364C', 7, 10, 2, 2); r(im, 'FFB0A8', 7, 10)
    r(im, '3E4557', 4, 17, 8, 2); r(im, 'F2B634', 7, 17, 2, 2)
    for x in (-1, 12):                            # ombreiras
        r(im, '5B6478', x, 7, 5, 4); r(im, 'C9D3E4', x, 7, 5, 1); r(im, '9AA6BC', x + 1, 8, 3, 2); r(im, 'E0364C', x, 11, 5, 1)
    return im

def comerciante():
    im = frente(SIUZ)
    r(im, '6B3F22', 4, 8, 3, 11); r(im, '6B3F22', 9, 8, 3, 11); r(im, '8A5630', 4, 8, 1, 11); r(im, '4A2A15', 6, 9, 1, 10); r(im, '4A2A15', 9, 9, 1, 10)
    for y in (12, 15): r(im, 'F2B634', 6, y); r(im, 'F2B634', 9, y)
    r(im, 'F2B634', 10, 13, 2, 1); r(im, 'FFE28A', 11, 14)
    r(im, 'B8863B', 12, 14, 7, 6); r(im, 'E0B25A', 13, 14, 4, 5); r(im, '7A5520', 14, 12, 3, 2); r(im, 'F2D08A', 13, 13, 5, 1)  # saco de moedas
    r(im, 'FFE28A', 14, 15, 3, 3); r(im, 'B8863B', 15, 16)
    r(im, 'C98F1E', -3, 15, 4, 4); r(im, 'FFD75E', -3, 15, 3, 3); r(im, 'FFF3B8', -2, 16)                                       # moeda
    return im

def mago():
    im = frente(WESLEY)
    def cajado(f): r(f, '7A4A22', 17, 0, 1, 20); r(f, 'A8703A', 18, 0, 1, 20)
    im = atras(im, cajado)
    r(im, '18C7C0', 16, -4, 4, 4); r(im, '4DFFF3', 16, -4, 3, 3); r(im, 'FFFFFF', 17, -3); r(im, 'F2B634', 16, 0, 4, 1)
    r(im, '5B21B6', 2, 0, 12, 1); r(im, 'A855F7', 3, 0, 10, 1)                                                                 # chapéu
    r(im, 'F2B634', 4, -1, 8, 1); r(im, 'FFE28A', 7, -1, 2, 1)
    r(im, 'A855F7', 4, -2, 8, 1); r(im, 'A855F7', 5, -3, 6, 1); r(im, 'A855F7', 6, -4, 5, 1); r(im, 'C084FC', 7, -5, 5, 1)
    r(im, 'C084FC', 4, -2, 2, 1); r(im, 'C084FC', 5, -3, 2, 1); r(im, '7C3AED', 10, -2, 2, 1); r(im, '7C3AED', 10, -3, 1, 1); r(im, '7C3AED', 11, -5, 1, 1)
    r(im, '7C3AED', 12, 11, 1, 1); r(im, '4DFFF3', 7, 12, 2, 2); r(im, 'FFFFFF', 7, 12)
    return im

def engenheiro():
    im = frente(WESLEY)
    r(im, 'E8791E', 4, 8, 8, 11); r(im, 'FF9A3D', 4, 8, 1, 11); r(im, '2A2F3D', 7, 8, 2, 11)
    r(im, 'F5F3FF', 4, 12, 3, 1); r(im, 'F5F3FF', 9, 12, 3, 1)
    r(im, '6B3F22', 4, 16, 8, 2); r(im, 'F2B634', 7, 16, 2, 2); r(im, '9AA6BC', 5, 17, 1, 2); r(im, '9AA6BC', 10, 17, 1, 2)
    r(im, '3A2A20', 4, 1, 8, 2); r(im, '7A5A3A', 5, 0, 3, 3); r(im, '7A5A3A', 8, 0, 3, 3); r(im, '4DFFF3', 6, 1); r(im, '4DFFF3', 9, 1)  # óculos
    r(im, '8C9BB5', 15, 6, 2, 13); r(im, 'C9D3E4', 15, 6, 1, 13)                                                                # chave inglesa
    r(im, '8C9BB5', 14, 4, 4, 2); r(im, 'C9D3E4', 14, 1, 1, 4); r(im, 'C9D3E4', 17, 1, 1, 4); r(im, 'C9D3E4', 14, 4, 3, 1)
    return im

def explorador():
    a, b = frente(SIUZ), frente(WESLEY)
    for im in (a, b):
        r(im, '5C4A2E', 4, 8, 2, 11); r(im, '5C4A2E', 10, 8, 2, 11); r(im, '8A7146', 4, 8, 1, 11); r(im, '8A7146', 10, 8, 1, 11)
        r(im, 'F2B634', 5, 12); r(im, 'F2B634', 10, 12)
    r(b, '7A5A32', 1, 0, 14, 1); r(b, 'A47C48', 4, -3, 8, 2); r(b, '3FA34D', 4, -1, 8, 1); r(b, 'C49A60', 5, -4, 6, 1)               # chapéu
    a = a.crop((3, 0, 23, LH)); b = b.crop((4, 0, 24, LH))
    o = Image.new('RGBA', (34, LH)); o.alpha_composite(b, (14, 0)); o.alpha_composite(a, (0, 0))
    m = Image.new('RGBA', (13, 8), cor('E9D6A2'))                                                                              # mapa aberto na frente
    for x in range(13): m.putpixel((x, 0), cor('FFF3CF')); m.putpixel((x, 7), cor('A8874C'))
    for y in range(8): m.putpixel((4, y), cor('C9AF74')); m.putpixel((8, y), cor('C9AF74'))
    for x, y in ((1, 5), (2, 4), (3, 4), (5, 3), (6, 3), (7, 4)): m.putpixel((x, y), cor('6B3F22'))
    for x, y in ((9, 2), (11, 2), (10, 3), (9, 4), (11, 4)): m.putpixel((x, y), cor('E0364C'))
    o.alpha_composite(m, (11, LH - 8)); return o

# ------------------------------------------------------------------ fundo da escolha
# letras de 6 de altura: a fonte do jogo não cabe em 54 pixels ("Comerciante" pede 62)
LETRAS = {'A': '.##.|#..#|#..#|####|#..#|#..#', 'C': '.###|#...|#...|#...|#...|.###', 'D': '###.|#..#|#..#|#..#|#..#|###.', 'E': '###|#..|##.|#..|#..|###',
          'G': '.###|#...|#.##|#..#|#..#|.###', 'H': '#..#|#..#|####|#..#|#..#|#..#', 'I': '#|#|#|#|#|#', 'L': '#..|#..|#..|#..|#..|###',
          'M': '#...#|##.##|#.#.#|#...#|#...#|#...#', 'N': '#..#|##.#|##.#|#.##|#.##|#..#', 'O': '.##.|#..#|#..#|#..#|#..#|.##.', 'P': '###.|#..#|#..#|###.|#...|#...',
          'R': '###.|#..#|#..#|###.|#.#.|#..#', 'T': '###|.#.|.#.|.#.|.#.|.#.', 'U': '#..#|#..#|#..#|#..#|#..#|.##.', 'X': '#..#|#..#|.##.|.##.|#..#|#..#'}
def texto(im, s, cx, y):
    gl = [LETRAS[c].split('|') for c in s.upper()]
    x0 = cx - (sum(len(g[0]) + 1 for g in gl) - 1) // 2
    for d, c in ((1, cor('0C0818')), (0, cor('F5F3FF'))):
        x = x0
        for g in gl:
            for j, l in enumerate(g):
                for i, ch in enumerate(l):
                    if ch == '#': im.putpixel((x + i + d, y + j + d), c)
            x += len(g[0]) + 1

def contorno(im):
    o = im.copy()
    for x in range(im.width):
        for y in range(im.height):
            if im.getpixel((x, y))[3] == 0 and any(0 <= x + a < im.width and 0 <= y + b < im.height and im.getpixel((x + a, y + b))[3] > 200 for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                o.putpixel((x, y), cor('120A22'))
    return o

def cartao(im, x, y, w, h, c, nome, boneco):
    R, G, B, _ = cor(c)
    def t(k): return tuple(min(255, int(v * k)) for v in (R, G, B)) + (255,)
    im.paste(cor('120A22'), (x, y, x + w, y + h)); im.paste(t(.45), (x + 1, y + 1, x + w - 1, y + h - 1))
    for j in range(h - 5): im.paste(t(.95 - .12 * (j * 5 // (h - 5))), (x + 2, y + 2 + j, x + w - 2, y + 3 + j))
    im.paste(t(1.35), (x + 1, y + 1, x + w - 1, y + 2)); im.paste(t(1.15), (x + 1, y + 1, x + 2, y + h - 3))
    for i, (px, py) in enumerate(((6, 8), (w - 9, 12), (9, 26), (w - 7, 30))): im.putpixel((x + px, y + py), cor('F5F3FF', 200))
    boneco = contorno(boneco); g = boneco.resize((boneco.width * 2, boneco.height * 2), 0)
    if g.height > h - 14: g = g.crop((0, 0, g.width, h - 14))
    px = x + w // 2 - g.width // 2; py = y + h - 13 - g.height
    area = Image.new('RGBA', im.size); area.alpha_composite(g, (max(px, 0), py)); corte = Image.new('L', im.size); corte.paste(255, (x + 2, y + 2, x + w - 2, y + h - 13))
    im.paste(area, (0, 0), Image.composite(area.split()[3], Image.new('L', im.size), corte))
    im.paste(t(.32), (x + 2, y + h - 13, x + w - 2, y + h - 3)); im.paste(cor('F2B634'), (x + 2, y + h - 13, x + w - 2, y + h - 12))
    texto(im, nome, x + w // 2, y + h - 11)

fundo = abre(T + 'gui/v2/rankup-caminho.png')
liso = [fundo.getpixel((8, y)) for y in range(231)]      # a coluna 8 tem só o degradê de fundo
voltar = fundo.crop((69, 168, 119, 222)) if fundo.getpixel((40, 180)) == liso[180] else None
CARTOES = [('Guerreiro', 'C2384A', guerreiro), ('Comerciante', '3F8F4E', comerciante), ('Mago', '5A34C2', mago), ('Engenheiro', 'C56A1E', engenheiro), ('Explorador', '2C8AA8', explorador)]
XS = (13, 67, 121)   # as colunas do menu: 54 pixels cada
for y0, y1 in ((60, 133), (150, 226)):
    for y in range(y0, y1): fundo.paste(liso[y], (6, y, 182, y + 1))
if voltar: arq[T + 'gui/v2/rankup-voltar.png'] = b''; grava(T + 'gui/v2/rankup-voltar.png', voltar)
voltar = abre(T + 'gui/v2/rankup-voltar.png')
for i, (nome, c, f) in enumerate(CARTOES):
    cartao(fundo, XS[i % 3], 64 if i < 3 else 152, 54, 68 if i < 3 else 60, c, nome, f())
fundo.alpha_composite(voltar.resize((50, 54), 0), (XS[2] + 2, 155))
grava(T + 'gui/v2/rankup-caminho.png', fundo)

# ------------------------------------------------------------------ quadros 5 e 6 da tela de itens e abas do admin
itens = abre(T + 'gui/v2/rankup-itens.png')
quadro = itens.crop((13, 97, 67, 134))
for x in (67, 121): itens.paste(quadro, (x, 97))
grava(T + 'gui/v2/rankup-itens.png', itens)
fundos = json.loads(arq['assets/sirius/font/v2/fundos.json'])
ABAS = [('Normal', '3D6B9E')] + [(n, c) for n, c, _ in CARTOES]
fundos['providers'] = [p for p in fundos['providers'] if 'rankup-admin-abas' not in p.get('file', '')]
for k in range(6):
    im = abre(T + 'gui/v2/rankup-admin-niveis.png')
    im.paste(cor('0B0E14'), (10, 148, 178, 184)); im.paste(cor('161B26'), (11, 149, 177, 183))
    for i, (nome, c) in enumerate(ABAS):
        R, G, B, _ = cor(c); f = 1 if i == k else .42
        def t(v): return tuple(min(255, int(q * v * f)) for q in (R, G, B)) + (255,)
        x, y = 13 + i % 3 * 54, 150 + i // 3 * 16
        im.paste(cor('FFE28A') if i == k else cor('0B0E14'), (x, y, x + 54, y + 16)); im.paste(t(1), (x + 1, y + 1, x + 53, y + 15)); im.paste(t(1.3), (x + 1, y + 1, x + 53, y + 2))
        texto(im, nome, x + 27, y + 5)
    grava(f'{T}gui/v2/rankup-admin-abas{k}.png', im)
    fundos['providers'].append({'type': 'bitmap', 'file': f'sirius:gui/v2/rankup-admin-abas{k}.png', 'height': 231, 'ascent': 22, 'chars': [chr(0xE0E8 + k)]})
arq['assets/sirius/font/v2/fundos.json'] = json.dumps(fundos).encode()

# ------------------------------------------------------------------ ícones de rank (16x16): 4 desenhos por caminho, um por dezena
DES = {
'guerreiro': ["""
.............###
............#aa#
...........#aab#
..........#aab#.
.........#aab#..
........#aab#...
.......#aab#....
......#aab#.....
.##..#aab#......
.#g##aab#.......
..#ggab#........
...#gg#.........
..#r#gg#........
.#r#.#gg#.......
#r#...###.......
##..............""", """
.##############.
#aaaaaaggaaaaab#
#abbbbbggbbbbbc#
#abbbbbggbbbbbc#
#abbbbbggbbbbbc#
#abbbbbggbbbbbc#
#gggggggggggggg#
#gggggggggggggg#
#abbbbbggbbbbbc#
#abbbbbggbbbbbc#
.#abbbbggbbbbc#.
.#abbbbggbbbbc#.
..#abbbggbbbc#..
...#abbggbbc#...
....##bggb##....
......####......""", """
......#ww#......
.....#wwww#.....
....##wwww##....
...#aa#ww#bb#...
..#aaab##bbbc#..
.#aaabbbbbbbcc#.
.#aabbbbbbbbcc#.
.#aabbbbbbbbcc#.
.#gggggggggggg#.
.#a####gg####c#.
.#a#..#gg#..#c#.
.#ab#.#gg#.#bc#.
.#abb##gg##bbc#.
.#abb#.gg.#bbc#.
..#ab#.##.#bc#..
...##......##...""", """
#..............#
##............##
#g#....##....#g#
#gg#..#gg#..#gg#
#ggg##gggg##ggg#
#gggggwwggggggg#
.#gg########gg#.
.#g#aaaabbbc#g#.
..#aaabbbbbcc#..
..#a###bb###c#..
..#a#w#bb#w#c#..
..#aa##bb##cc#..
...#aab##bcc#...
...#a#a#b#c#....
....#a#b#c#.....
.....######....."""],
'comerciante': ["""
.....######.....
...##aaaaaa##...
..#aabbbbbbbc#..
.#abbbb##bbbbc#.
.#abbb#gg#bbbc#.
#abbb#gggg#bbbc#
#abbb#gg##bbbbc#
#abbbb#ggg#bbbc#
#abbbbb##gg#bbc#
#abbb#gggg#bbbc#
#abbbb#gg#bbbbc#
.#abbbb##bbbbc#.
.#abbbbbbbbbcc#.
..#cbbbbbbccc#..
...##cccccc##...
.....######.....""", """
................
..############..
.#aaaaaaaaaabb#.
#aabbbbbbbbbbbc#
#abbbbbbbbbbbbc#
#abbbbb##bbbbbc#
#gggggg##gggggg#
#######gg#######
#abbbb#gg#bbbbc#
#abbbbb##bbbbbc#
#abbbbbbbbbbbbc#
#abbbbbbbbbbbbc#
#gbbbbbbbbbbbbg#
#ggcccccccccccg#
################
................""", """
.......##.......
......#gg#......
.##############.
#gggggggggggggg#
.#a###.gg.###a#.
.#a#...gg...#a#.
#a#a#..gg..#a#a#
#a#a#..gg..#a#a#
a#.#a#.gg.#a#.#a
#######gg#######
#bbbbb#gg#bbbbb#
.#ccc#.gg.#ccc#.
..###..gg..###..
......#gg#......
....##gggg##....
....########....""", """
................
#......##......#
g#....#gg#....#g
#g#...#gg#...#g#
#gg#.#gggg#.#gg#
#ggg##gwwg##ggg#
#ggggggwwgggggg#
.#gggggggggggg#.
.#gaagggggaagg#.
.#gabgabbgabgg#.
.#ggggabbggggg#.
.##############.
.#aabbbbbbbbcc#.
.#aabbbbbbbbcc#.
..############..
................"""],
'explorador': ["""
.....######.....
...##gggggg##...
..#ggwwwwwwgg#..
.#gwwwwwwwwwwg#.
.#gwwwwwww#wwg#.
#gwwwwwww##wwwg#
#gwwwwwwa#wwwwg#
#gwwwwaaa#wwwwg#
#gwwww#ccc#wwwg#
#gwwww#cc#wwwwg#
#gwww##c#wwwwwg#
.#gww##wwwwwwg#.
.#gwwwwwwwwwwg#.
..#ggwwwwwwgg#..
...##gggggg##...
.....######.....""", """
................
.####..####..##.
#wwww##wwww##ww#
#wwww#awwww#wwa#
#waaw#awwrw#wwa#
#waaw#awrww#wwa#
#wwww#arwww#c#c#
#wrww#awwww#wcw#
#wwrw#awwww#c#c#
#wwwrrrwbbw#wwa#
#wwww#awbbw#wwa#
#wwww#awwww#wwa#
#wwww##wwww##ww#
.####..####..##.
................
................""", """
.......###......
.......#gg##....
.......#gggg#...
.......#gg##....
......###.......
.....#ww#.......
....#wwww#......
....#wwwwa#.##..
...#aw#wba##ww#.
..#aaab#bbb#wwa#
..#aabbbbbbbaba#
.#aabbbbbcbbbbbc
#aabbbbbccbbbbcc
#abbbbbccbbbbccc
#bbbbbccccbbcccc
################""", """
......####......
....##aabb##....
...#aabbbbcc#.g#
..#abbwwbbbcc#g#
..#abwwwwbbbc#g#
.#abbbwwwbbbbg#.
.#abbbbwwbbbgg#.
.#bbbbbbbbbgbc#.
.#bbwbbbbgggcc#.
.#bbwwbgggbbcc#.
.#gggggbbbwbc#..
#gg#bbbbbwwcc#..
#g#.#bbbbcccc#..
.#...##cccc##...
.......####.....
................"""]}
RAMPA = {'guerreiro': [('8A5A5A', 'C24A4A'), ('B0BAC9', 'E4ECF7'), ('D0453F', 'FF6A4D'), ('B02BD0', 'FF3D7F')],
         'comerciante': [('B87333', 'E89A4A'), ('8A5630', 'C98A3E'), ('2F9E57', '5BE08A'), ('12B5A6', '5FFFD0')],
         'explorador': [('4A7A8C', '4DB8D8'), ('4C8F5A', '6BD87E'), ('6E7FA8', '9DB6FF'), ('2B6CF0', '4DFFF3')]}
def mistura(a, b, k): return tuple(int(x + (y - x) * k) for x, y in zip(cor(a)[:3], cor(b)[:3]))
def icone(cam, n):
    d = (n - 11) // 10; k = ((n - 11) % 10) / 9
    base = mistura(*RAMPA[cam][d], k)
    def t(f): return tuple(max(0, min(255, int(v * f))) for v in base) + (255,)
    ouro = mistura('9A7A4A', 'FFD23E', k) + (255,)
    P = {'#': t(.22), 'a': t(1.3), 'b': t(1), 'c': t(.68), 'w': (245, 243, 255, 255), 'g': ouro, 'r': cor('8A5630')}
    im = Image.new('RGBA', (16, 16))
    for y, l in enumerate(DES[cam][d].strip('\n').split('\n')):
        for x, ch in enumerate(l[:16]):
            if ch in P: im.putpixel((x, y), P[ch])
    if n % 10 == 0:                                        # marco: brilho ciano no canto
        for x, y, c in ((13, 0, '4DFFF3'), (12, 1, '4DFFF3'), (13, 1, 'FFFFFF'), (14, 1, '4DFFF3'), (13, 2, '4DFFF3')): im.putpixel((x, y), cor(c))
    return im
def aprendiz(cam, n):
    """Mago e Engenheiro 11 a 19: o desenho do nível n + 10, mais apagado (os de 21 a 50 já existiam)."""
    im = abre(f'{T}item/rank/{cam}_{n + 10}.png'); k = .45 + (n - 11) * .04
    for x in range(16):
        for y in range(16):
            R, G, B, A = im.getpixel((x, y)); h, s, v = colorsys.rgb_to_hsv(R / 255, G / 255, B / 255)
            im.putpixel((x, y), tuple(int(c * 255) for c in colorsys.hsv_to_rgb(h, s * k, v * (.7 + k * .3))) + (A,))
    return im
BASE = {'mago': (0xE200, 7400), 'engenheiro': (0xE300, 7500), 'guerreiro': (0xE600, 7700), 'comerciante': (0xE640, 7800), 'explorador': (0xE680, 7900)}
novos = [(c, n, aprendiz(c, n)) for c in ('mago', 'engenheiro') for n in range(11, 20)] + [(c, n, icone(c, n)) for c in DES for n in range(11, 51)]
chars, ranks = [], json.loads(arq['assets/sirius/font/ranks.json'])
papel = json.loads(arq['assets/minecraft/models/item/paper.json'])
ranks['providers'] = [p for p in ranks['providers'] if not any(ord(c) in {BASE[a][0] + b for a, b, _ in novos} for l in p.get('chars', []) for c in l)]
papel['overrides'] = [o for o in papel['overrides'] if o['predicate']['custom_model_data'] not in {BASE[a][1] + b for a, b, _ in novos}]
folha = Image.new('RGBA', (16 * 18, -(-len(novos) // 16) * 18))
for i, (c, n, im) in enumerate(novos):
    m = Image.new('RGBA', (18, 18)); m.paste(im, (1, 1)); m.putpixel((17, 17), (0, 0, 0, 1))   # largura fixa para a fonte
    folha.paste(m, (i % 16 * 18, i // 16 * 18)); grava(f'{T}font/rank_{c}/{n}.png', m); grava(f'{T}item/rank/{c}_{n}.png', im)
    ch = chr(BASE[c][0] + n); chars.append(ch)
    ranks['providers'].append({'type': 'bitmap', 'file': f'sirius:font/rank_{c}/{n}.png', 'height': 9, 'ascent': 8, 'chars': [ch]})
    arq[f'assets/sirius/models/item/rank/{c}_{n}.json'] = json.dumps({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'sirius:item/rank/{c}_{n}'}}).encode()
    papel['overrides'].append({'predicate': {'custom_model_data': BASE[c][1] + n}, 'model': f'sirius:item/rank/{c}_{n}'})
papel['overrides'].sort(key=lambda o: o['predicate']['custom_model_data'])   # o cliente usa o último que serve
arq['assets/sirius/font/ranks.json'] = json.dumps(ranks).encode(); arq['assets/minecraft/models/item/paper.json'] = json.dumps(papel).encode()
grava(T + 'gui/v2/simb_caminhos.png', folha)
chars += ['\0'] * (-len(chars) % 16); linhas = [''.join(chars[i:i + 16]) for i in range(0, len(chars), 16)]
for n in [n for n in arq if n.startswith('assets/sirius/font/v2/') and n.endswith('.json')]:
    d = json.loads(arq[n]); base = next((p for p in d['providers'] if any('\ue214' in l for l in p.get('chars', []))), None)
    if not base: continue
    d['providers'] = [p for p in d['providers'] if 'simb_caminhos' not in p.get('file', '')] + [{'type': 'bitmap', 'file': 'sirius:gui/v2/simb_caminhos.png', 'height': base['height'], 'ascent': base['ascent'], 'chars': linhas}]
    arq[n] = json.dumps(d).encode()
with zipfile.ZipFile(SAIDA, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as o:
    for n in sorted(arq): o.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), arq[n], zipfile.ZIP_DEFLATED)
print('sha1', hashlib.sha1(open(SAIDA, 'rb').read()).hexdigest(), 'ícones', len(novos))
