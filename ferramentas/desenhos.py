"""Os 12 desenhos dos caminhos Guerreiro, Comerciante e Explorador em 256x256, cores chapadas (a luz vem do hd.py)."""
import math
from PIL import Image, ImageDraw, ImageFilter
N = 256
def tela(n=N): im = Image.new('RGBA', (n, n)); return im, ImageDraw.Draw(im)
def fecha(im, c, e=13):   # contorno escuro por fora
    m = im.split()[3].filter(ImageFilter.MaxFilter(e)); o = Image.new('RGBA', im.size); o.paste(c, (0, 0), m); o.paste(im, (0, 0), im.split()[3]); return o
def estrela(d, x, y, R, c, r=.26):
    d.polygon([(x + math.sin(i * math.pi / 4) * R * (1 if i % 2 == 0 else r), y - math.cos(i * math.pi / 4) * R * (1 if i % 2 == 0 else r)) for i in range(8)], fill=c)
def espelha(im, d, pts, c): d.polygon(pts, fill=c); d.polygon([(N - x, y) for x, y in pts], fill=c)

def espada(P):
    im, d = tela(340); x = 170
    d.polygon([(x, 4), (x + 22, 40), (x + 22, 222), (x - 22, 222), (x - 22, 40)], fill=P['b']); d.polygon([(x, 4), (x - 22, 40), (x - 22, 222), (x, 222)], fill=P['a']); d.rectangle((x - 4, 46, x + 4, 206), fill=P['c'])
    d.rectangle((x - 11, 240, x + 11, 296), fill=P['r'])
    for y in (250, 266, 282): d.rectangle((x - 11, y, x + 11, y + 5), fill=P['#'])
    d.rounded_rectangle((x - 58, 218, x + 58, 244), 11, fill=P['g']); d.ellipse((x - 70, 212, x - 42, 250), fill=P['g']); d.ellipse((x + 42, 212, x + 70, 250), fill=P['g'])
    d.ellipse((x - 20, 292, x + 20, 332), fill=P['g']); d.ellipse((x - 13, 218, x + 13, 244), fill=P['w'])
    im = im.rotate(-45, Image.NEAREST); return fecha(im.crop((42, 42, 298, 298)), P['#'])
def escudo(P):
    im, d = tela()
    def forma(m):
        a = [(128 + (x - 128) * m, 124 + (y - 124) * m) for x, y in [(24, 26), (128, 12), (232, 26)]]
        for i in range(1, 25): t = i / 24; a.append((128 + 104 * m * math.cos(t * math.pi / 2) ** .8, 124 + (-6 + 126 * math.sin(t * math.pi / 2)) * m))
        for i in range(24, 0, -1): t = i / 24; a.append((128 - 104 * m * math.cos(t * math.pi / 2) ** .8, 124 + (-6 + 126 * math.sin(t * math.pi / 2)) * m))
        return a
    d.polygon(forma(1), fill=P['g']); d.polygon(forma(.84), fill=P['#']); M = Image.new('L', im.size); ImageDraw.Draw(M).polygon(forma(.79), fill=255)
    q = Image.new('RGBA', im.size, P['a']); e = ImageDraw.Draw(q); e.rectangle((128, 0, 256, 256), fill=P['b']); e.rectangle((128, 112, 256, 256), fill=P['c']); e.rectangle((0, 112, 128, 256), fill=P['b'])
    e.rectangle((112, 0, 144, 256), fill=P['g']); e.rectangle((0, 92, 256, 122), fill=P['g']); im.paste(q, (0, 0), M); d.ellipse((94, 73, 162, 141), fill=P['#']); d.ellipse((101, 80, 155, 134), fill=P['g']); estrela(d, 128, 107, 24, P['w'])
    return fecha(im, P['#'], 11)
def elmo(P):
    im, d = tela()
    d.pieslice((46, 4, 210, 170), 180, 360, fill=P['w']); d.pieslice((74, 34, 182, 150), 180, 360, fill=P['#'])
    d.pieslice((48, 34, 208, 206), 180, 360, fill=P['b']); d.rectangle((48, 118, 208, 176), fill=P['b']); d.polygon([(48, 170), (112, 170), (104, 246), (66, 226)], fill=P['b']); d.polygon([(208, 170), (144, 170), (152, 246), (190, 226)], fill=P['c'])
    d.pieslice((48, 34, 208, 206), 180, 262, fill=P['a']); d.rectangle((48, 118, 116, 128), fill=P['a']); d.rectangle((48, 112, 208, 128), fill=P['g'])
    espelha(im, d, [(66, 138), (112, 144), (112, 166), (78, 166)], P['#']); d.rectangle((113, 160, 143, 252), fill=P['#']); d.polygon([(118, 112), (138, 112), (134, 196), (122, 196)], fill=P['g'])
    d.rectangle((120, 36, 136, 112), fill=P['g']); return fecha(im, P['#'])
def caveira(P):
    im, d = tela()
    espelha(im, d, [(74, 74), (40, 62), (18, 8), (12, 60), (30, 104), (66, 116)], P['g']); d.ellipse((46, 44, 210, 186), fill=P['b']); d.pieslice((46, 44, 210, 186), 150, 270, fill=P['a'])
    d.rounded_rectangle((80, 150, 176, 240), 20, fill=P['b']); d.ellipse((64, 100, 120, 152), fill=P['#']); d.ellipse((136, 100, 192, 152), fill=P['#']); espelha(im, d, [(60, 96), (122, 122), (122, 104), (76, 84)], P['c'])
    d.ellipse((86, 118, 106, 138), fill=P['w']); d.ellipse((150, 118, 170, 138), fill=P['w']); d.polygon([(128, 146), (142, 172), (114, 172)], fill=P['#'])
    for x in (84, 108, 132, 156): d.rounded_rectangle((x, 188, x + 18, 224), 6, fill=P['w'])
    estrela(d, 128, 70, 22, P['g']); return fecha(im, P['#'])
def moeda(P):
    im, d = tela(); d.ellipse((12, 12, 244, 244), fill=P['a']); d.ellipse((34, 34, 222, 222), fill=P['#']); d.ellipse((41, 41, 215, 215), fill=P['b'])
    for i in range(24): a = i * math.pi / 12; d.ellipse((128 + math.cos(a) * 105 - 4, 128 + math.sin(a) * 105 - 4, 128 + math.cos(a) * 105 + 4, 128 + math.sin(a) * 105 + 4), fill=P['c'])
    estrela(d, 128, 128, 82, P['#'], .36); estrela(d, 128, 128, 70, P['g'], .34); return fecha(im, P['#'], 11)
def bau(P):
    im, d = tela(); d.rounded_rectangle((14, 40, 242, 226), 14, fill=P['b']); d.rounded_rectangle((14, 34, 242, 130), 42, fill=P['a']); d.rectangle((14, 90, 242, 118), fill=P['a'])
    for y in (66, 152, 188): d.rectangle((14, y, 242, y + 6), fill=P['c'])
    d.rectangle((14, 112, 242, 124), fill=P['#'])
    for x in (36, 194): d.rectangle((x, 36, x + 26, 226), fill=P['g']); d.rectangle((x, 112, x + 26, 124), fill=P['#']); [d.ellipse((x + 8, y, x + 18, y + 10), fill=P['w']) for y in (62, 146, 200)]
    d.rounded_rectangle((98, 88, 158, 164), 12, fill=P['#']); d.rounded_rectangle((105, 95, 151, 157), 8, fill=P['g']); d.ellipse((118, 106, 138, 126), fill=P['#']); d.polygon([(128, 112), (138, 146), (118, 146)], fill=P['#']); return fecha(im, P['#'], 11)
def balanca(P):
    im, d = tela(); d.rounded_rectangle((119, 30, 137, 222), 6, fill=P['g']); d.rounded_rectangle((74, 216, 182, 242), 10, fill=P['g']); d.rounded_rectangle((94, 202, 162, 220), 8, fill=P['g']); d.rounded_rectangle((26, 48, 230, 64), 8, fill=P['g']); d.ellipse((108, 14, 148, 54), fill=P['g']); estrela(d, 128, 34, 14, P['w'])
    for x in (48, 208):
        d.line((x, 60, x - 32, 148), fill=P['a'], width=7); d.line((x, 60, x + 32, 148), fill=P['a'], width=7); d.pieslice((x - 42, 106, x + 42, 190), 0, 180, fill=P['b']); d.rounded_rectangle((x - 44, 142, x + 44, 156), 6, fill=P['a'])
    d.ellipse((26, 116, 58, 144), fill=P['g']); d.ellipse((46, 122, 72, 146), fill=P['g']); return fecha(im, P['#'], 11)
def coroa(P):
    im, d = tela(); d.polygon([(26, 176), (14, 66), (72, 122), (128, 28), (184, 122), (242, 66), (230, 176)], fill=P['g']); d.rounded_rectangle((24, 168, 232, 226), 12, fill=P['b']); d.rectangle((24, 174, 232, 182), fill=P['a']); d.rectangle((24, 212, 232, 220), fill=P['c'])
    for x, y in ((16, 60), (128, 26), (240, 60)): d.ellipse((max(x - 17, 8), y - 17, min(x + 17, 248), y + 17), fill=P['w'])
    for x in (72, 128, 184): d.polygon([(x, 126), (x + 16, 146), (x, 166), (x - 16, 146)], fill=P['b']); d.ellipse((x - 11, 186, x + 11, 208), fill=P['g'])
    return fecha(im, P['#'], 11)
def bussola(P):
    im, d = tela(); d.rounded_rectangle((108, 6, 148, 40), 12, fill=P['g']); d.ellipse((16, 24, 240, 248), fill=P['g']); d.ellipse((36, 44, 220, 228), fill=P['#']); d.ellipse((43, 51, 213, 221), fill=P['w'])
    for i in range(8): a = i * math.pi / 4; r = 9 if i % 2 == 0 else 6; X, Y = 128 + math.cos(a) * 70, 136 + math.sin(a) * 70; d.ellipse((X - r, Y - r, X + r, Y + r), fill=P['c'])
    d.polygon([(178, 82), (142, 150), (114, 122)], fill=P['v']); d.polygon([(78, 190), (142, 150), (114, 122)], fill=P['b']); d.ellipse((114, 122, 142, 150), fill=P['#']); d.ellipse((120, 128, 136, 144), fill=P['g']); return fecha(im, P['#'], 11)
def mapa(P):
    im, d = tela(); p = (233, 214, 162, 255); s = (206, 180, 120, 255)
    d.polygon([(14, 44), (90, 22), (90, 212), (14, 234)], fill=p); d.polygon([(90, 22), (166, 44), (166, 234), (90, 212)], fill=s); d.polygon([(166, 44), (242, 22), (242, 212), (166, 234)], fill=p)
    d.polygon([(26, 66), (70, 52), (84, 86), (60, 122), (26, 116)], fill=P['b']); d.polygon([(176, 142), (232, 120), (232, 196), (190, 212)], fill=P['b']); d.polygon([(106, 60), (146, 70), (138, 104), (112, 96)], fill=P['a'])
    for x, y in ((38, 190), (62, 172), (86, 160), (112, 166), (136, 160), (156, 138), (170, 112)): d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=P['r'])
    for a, b in (((184, 62), (224, 100)), ((224, 62), (184, 100))): d.line((*a, *b), fill=P['v'], width=17)
    return fecha(im, P['#'])
def montanha(P):
    im, d = tela(); d.polygon([(120, 238), (190, 104), (250, 238)], fill=P['c']); d.polygon([(190, 104), (212, 150), (196, 142), (184, 156), (166, 150)], fill=P['w'])
    d.polygon([(8, 238), (106, 58), (204, 238)], fill=P['b']); d.polygon([(8, 238), (106, 58), (98, 238)], fill=P['a']); d.polygon([(106, 58), (142, 124), (124, 114), (108, 136), (90, 116), (70, 126)], fill=P['w'])
    d.rectangle((102, 8, 110, 66), fill=P['r']); d.polygon([(110, 8), (174, 26), (110, 46)], fill=P['g']); return fecha(im, P['#'])
def planeta(P):
    im, d = tela(); n = Image.new('RGBA', (N, N)); e = ImageDraw.Draw(n)
    e.ellipse((2, 98, 254, 158), fill=P['g']); e.ellipse((26, 110, 230, 146), fill=(0, 0, 0, 0)); anel = n.rotate(24, Image.NEAREST); d.bitmap((0, 0), Image.new('L', (N, N)))
    im.alpha_composite(anel); d = ImageDraw.Draw(im); M = Image.new('L', (N, N)); ImageDraw.Draw(M).ellipse((44, 44, 212, 212), fill=255); q = Image.new('RGBA', (N, N), P['b']); e = ImageDraw.Draw(q)
    e.ellipse((24, 20, 150, 104), fill=P['a']); e.ellipse((130, 60, 196, 104), fill=(63, 163, 90, 255)); e.ellipse((58, 118, 126, 176), fill=(63, 163, 90, 255)); e.ellipse((150, 160, 214, 214), fill=P['c']); e.ellipse((66, 60, 104, 80), fill=P['w'])
    d.ellipse((38, 38, 218, 218), fill=P['#']); im.paste(q, (0, 0), M); frente = Image.new('L', (N, N)); ImageDraw.Draw(frente).rectangle((0, 128, 256, 256), fill=255); frente = frente.rotate(24, Image.NEAREST)
    im.paste(anel, (0, 0), Image.composite(anel.split()[3], Image.new('L', (N, N)), frente)); d = ImageDraw.Draw(im); estrela(d, 34, 42, 22, P['w']); return fecha(im, P['#'], 11)
DESENHO = {'guerreiro': (espada, escudo, elmo, caveira), 'comerciante': (moeda, bau, balanca, coroa), 'explorador': (bussola, mapa, montanha, planeta)}
def marco(im):   # níveis 20, 30, 40 e 50
    b, d = tela(); estrela(d, 214, 42, 40, (77, 255, 243, 255), .3); estrela(d, 214, 42, 18, (255, 255, 255, 255), .5); im = im.copy(); im.alpha_composite(fecha(b, (12, 40, 60, 255), 9)); return im

# ------------------------------------------------------------------ brasões dos VIPs
def _c(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
def _facetas(d, borda, centro, cores):   # um triângulo por lado, cada um com o seu tom
    for i in range(len(borda)): d.polygon([borda[i], borda[(i + 1) % len(borda)], centro], fill=_c(cores[i]))
def _miolo(d, borda, centro, m, cores): _facetas(d, [(centro[0] + (x - centro[0]) * m, centro[1] + (y - centro[1]) * m) for x, y in borda], centro, cores)
def _brilho(d, x, y, R, meio): estrela(d, x, y, R, _c(meio), .34); estrela(d, x, y, R * .8, (255, 255, 255, 255), .34)
def _coroa(d, y, pedra):
    d.polygon([(70, y + 48), (62, y + 2), (96, y + 26), (128, y - 12), (160, y + 26), (194, y + 2), (186, y + 48)], fill=_c('FFD95E')); d.rectangle((70, y + 42, 186, y + 56), fill=_c('D98A1E'))
    for x, yy in ((64, y + 2), (128, y - 10), (192, y + 2)): d.ellipse((x - 8, yy - 8, x + 8, yy + 8), fill=_c('FFF3B8'))
    for x in (98, 128, 158): d.polygon([(x, y + 22), (x + 8, y + 32), (x, y + 42), (x - 8, y + 32)], fill=_c(pedra))
ESCUDO = [(128, 44), (190, 66), (190, 142), (164, 194), (128, 226), (92, 194), (66, 142), (66, 66)]
def vip_copper():
    im, d = tela(); b = [(128, 24), (216, 74), (216, 180), (128, 232), (40, 180), (40, 74)]
    _facetas(d, b, (128, 128), ['FFB08A', 'C9683F', '8F4526', 'B4623C', 'E88A5A', 'FFCDB0']); _miolo(d, b, (128, 128), .72, ['FFC7A6', 'DB7C50', 'A9573A', 'CF7A4E', 'FFA679', 'FFE0CC']); _brilho(d, 128, 128, 62, 'FFD9C2'); return fecha(im, _c('2A120A'), 15)
def vip_osmium():
    im, d = tela(); espelha(im, d, [(60, 58), (26, 44), (34, 96), (60, 104)], _c('E4F2FF')); espelha(im, d, [(60, 150), (30, 170), (32, 210), (72, 200)], _c('9FB4CC'))
    b = [(128, 14), (208, 60), (208, 186), (128, 240), (48, 186), (48, 60)]
    _facetas(d, b, (128, 128), ['C4E0FA', '5A86B8', '3F628E', '6E94BE', '9CCBF2', 'F2F9FF']); _miolo(d, b, (128, 128), .72, ['DDF0FF', '7AA6D6', '557FB0', '84AEDA', 'B4DAF8', 'FFFFFF']); _brilho(d, 128, 128, 66, 'D6EBFF'); return fecha(im, _c('0C1624'), 15)
def _asas(im, d, cores, pontas):
    for (a, b, c), h in zip(pontas, cores): espelha(im, d, [a, b, c, (100, 190)], _c(h))
def vip_platinum():
    im, d = tela(); _asas(im, d, ['8FA8AE', 'C9DCE0', 'F4FAFC'], [((74, 150), (18, 140), (60, 196)), ((74, 116), (8, 92), (44, 156)), ((74, 76), (14, 34), (26, 116))])
    b = [(128, 16)] + ESCUDO[1:]; _facetas(d, b, (128, 130), ['D2F7F7', '6FC0C4', '3F8E94', '58A9AE', '7CC8CC', 'A8E8EA', 'C6F4F5', 'FFFFFF']); _miolo(d, b, (128, 130), .74, ['E8FDFD', '92DCDF', '5FB3B8', '79C8CC', '9ADFE2', 'C2F3F4', 'DDFBFB', 'FFFFFF']); _brilho(d, 128, 130, 62, 'DDFBFB'); return fecha(im, _c('0C1E20'), 15)
def vip_allthemodium():
    im, d = tela(); _asas(im, d, ['C25A10', 'FF8A1E', 'FFC23C'], [((74, 150), (24, 150), (68, 206)), ((74, 122), (8, 104), (46, 166)), ((74, 86), (18, 48), (28, 124))])
    b = [(128, 62), (190, 74)] + ESCUDO[2:7] + [(66, 74)]; _facetas(d, b, (128, 140), ['FFE08A', 'E08A1E', 'B4600E', 'C9760F', 'E89A26', 'FFB83A', 'FFD062', 'FFF0B8']); _miolo(d, b, (128, 140), .74, ['FFF0B8', 'FFA83A', 'E0781A', 'F0921E', 'FFB042', 'FFCE62', 'FFE28A', 'FFF8DC']); _brilho(d, 128, 142, 56, 'FFF0C0'); _coroa(d, 28, 'FF6A1E'); return fecha(im, _c('2A1204'), 15)
def vip_unobtainium():
    im, d = tela(); _asas(im, d, ['5B2BC4', '9A5CFF', '4DE8FF'], [((74, 150), (22, 156), (68, 210)), ((74, 122), (4, 108), (44, 170)), ((74, 86), (12, 36), (24, 124))])
    b = [(128, 62), (190, 74)] + ESCUDO[2:7] + [(66, 74)]; _facetas(d, b, (128, 140), ['F0A8FF', '7C3AED', '5A24B8', '6D2FD0', 'A23CE8', 'D83CF0', 'C06BFF', 'FAD8FF']); _miolo(d, b, (128, 140), .74, ['FAD0FF', 'A06BFF', '7C3AED', '9348F5', 'C654FA', 'F060FF', 'DB9CFF', 'FFF0FF']); _brilho(d, 128, 142, 56, 'FBE4FF'); _coroa(d, 28, '35D6F5')
    for x, y, R in ((26, 214, 20), (230, 214, 20), (32, 18, 16), (224, 18, 16), (128, 240, 14)): estrela(d, x, y, R, _c('5FF0FF'), .36)
    return fecha(im, _c('170A33'), 13)
VIPS = {'copper': vip_copper, 'osmium': vip_osmium, 'platinum': vip_platinum, 'allthemodium': vip_allthemodium, 'unobtainium': vip_unobtainium}
