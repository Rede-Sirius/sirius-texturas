"""Bonecos 3D das skins, em pose, com luz e volume. Projeção ortográfica com z-buffer; só precisa de Pillow."""
import math
from PIL import Image, ImageFilter, ImageChops
SS = 3
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def ap(A, v): return [sum(A[i][k] * v[k] for k in range(3)) for i in range(3)]
def rot(x=0, y=0, z=0):
    x, y, z = map(math.radians, (x, y, z)); c, s = math.cos, math.sin
    X = [[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]]; Y = [[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]; Z = [[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]]
    return mul(Y, mul(X, Z))
def hexa(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
class Cena:
    def __init__(s, w, h, esc, cx, cy, yaw=0, pitch=8):
        s.w, s.h, s.e, s.cx, s.cy = w * SS, h * SS, esc * SS, cx * SS, cy * SS
        s.V = mul(rot(pitch), rot(0, yaw)); s.z = [-1e9] * (s.w * s.h); s.im = Image.new('RGBA', (s.w, s.h)); s.px = s.im.load()
    def face(s, M, T, o, du, dv, nu, nv, tex, brilho=0):
        O = ap(s.V, [a + b for a, b in zip(ap(M, o), T)]); U = ap(s.V, ap(M, du)); W = ap(s.V, ap(M, dv))
        n = [U[1] * W[2] - U[2] * W[1], U[2] * W[0] - U[0] * W[2], U[0] * W[1] - U[1] * W[0]]
        L = math.sqrt(sum(a * a for a in n)) or 1; n = [-a / L for a in n]
        if n[2] <= 0.001: return
        luz = max(brilho, .56 + .62 * max(0, n[0] * -.42 + n[1] * .48 + n[2] * .77))
        X, Y = s.cx + O[0] * s.e, s.cy - O[1] * s.e; ux, uy, vx, vy = U[0] * s.e, -U[1] * s.e, W[0] * s.e, -W[1] * s.e
        det = ux * vy - uy * vx
        if abs(det) < 1e-6: return
        xs = [X, X + ux, X + vx, X + ux + vx]; ys = [Y, Y + uy, Y + vy, Y + uy + vy]
        for y in range(max(0, int(min(ys))), min(s.h, int(max(ys)) + 2)):
            for x in range(max(0, int(min(xs))), min(s.w, int(max(xs)) + 2)):
                a, b = x + .5 - X, y + .5 - Y; u = (a * vy - b * vx) / det; v = (b * ux - a * uy) / det
                if not (0 <= u < 1 and 0 <= v < 1): continue
                z = O[2] + U[2] * u + W[2] * v; k = y * s.w + x
                if z <= s.z[k]: continue
                c = tex(int(u * nu), int(v * nv))
                if c is None: continue
                s.z[k] = z; s.px[x, y] = tuple(min(255, int(q * luz)) for q in c[:3]) + (255,)
    def caixa(s, M, T, w, h, d, tex, infla=0, base=(0, 0, 0), brilho=0):
        """tex(face, u, v); base = canto (x0, y0, z0) no espaço do osso."""
        x, y, z = base; i = infla; a, b, c = x - i, y + h + i, z + d + i; W, H, D = w + 2 * i, h + 2 * i, d + 2 * i
        for f, o, du, dv, nu, nv in (('f', (a, b, c), (W, 0, 0), (0, -H, 0), w, h), ('l', (a, b, c - D), (0, 0, D), (0, -H, 0), d, h), ('r', (a + W, b, c), (0, 0, -D), (0, -H, 0), d, h),
                                     ('t', (a, b, c - D), (W, 0, 0), (0, 0, D), w, d), ('b', (a, b - H, c), (W, 0, 0), (0, 0, -D), w, d), ('k', (a + W, b, c - D), (-W, 0, 0), (0, -H, 0), w, h)):
            s.face(M, T, o, du, dv, nu, nv, (lambda u, v, f=f: tex(f, u, v)), brilho)
    def solido(s, M, T, w, h, d, cor, base, brilho=0): s.caixa(M, T, w, h, d, lambda f, u, v, c=hexa(cor): c, 0, base, brilho)
    def pixels(s, M, T, linhas, pal, tam=1, esp=1, pega=(0, 0), brilho={}):
        """Desenho de pixels com espessura, como os itens do jogo. pega = pixel (coluna, linha) que fica na mão."""
        L = [l for l in linhas.strip('\n').split('\n')]
        for j, l in enumerate(L):
            for i, ch in enumerate(l):
                if ch in pal: s.solido(M, T, tam, tam, esp, pal[ch], ((i - pega[0]) * tam, (pega[1] - j) * tam, -esp / 2), brilho.get(ch, 0))
    def pronto(s): return s.im.resize((s.w // SS, s.h // SS), Image.BOX)

def boneco(c, skin, pos=(0, 0, 0), corpo=(0, 0, 0), cabeca=(0, 0, 0), bd=(0, 0, 0), be=(0, 0, 0), pd=(0, 0, 0), pe=(0, 0, 0), cabelo=True):
    """bd = braço direito do boneco (à esquerda de quem olha). Devolve os ossos para prender roupa e ferramenta."""
    S = skin.convert('RGBA').load(); B = rot(*corpo); O = {}
    def parte(nome, piv, r, u, v, w, h, d, base, ov, inf):
        M = mul(B, rot(*r)); T = [a + b for a, b in zip(ap(B, piv), pos)]; O[nome] = (M, T)
        for (a, b), i in (((u, v), 0), (ov, inf)):
            org = {'f': (a + d, b + d), 'l': (a, b + d), 'r': (a + d + w, b + d), 't': (a + d, b), 'b': (a + d + w, b), 'k': (a + 2 * d + w, b + d)}
            def tex(f, x, y):
                p = S[org[f][0] + x, org[f][1] + y]; return p if p[3] > 40 or (i == 0) else None
            c.caixa(M, T, w, h, d, tex, i, base)
    parte('corpo', (0, 0, 0), (0, 0, 0), 16, 16, 8, 12, 4, (-4, -12, -2), (16, 32), .3)
    parte('cabeca', (0, 0, 0), cabeca, 0, 0, 8, 8, 8, (-4, 0, -4), (32, 0), .5)
    parte('bd', (-6, -2, 0), bd, 40, 16, 4, 12, 4, (-2, -10, -2), (40, 32), .3)
    parte('be', (6, -2, 0), be, 32, 48, 4, 12, 4, (-2, -10, -2), (48, 48), .3)
    parte('pd', (-2, -12, 0), pd, 0, 16, 4, 12, 4, (-2, -12, -2), (0, 32), .25)
    parte('pe', (2, -12, 0), pe, 16, 48, 4, 12, 4, (-2, -12, -2), (0, 48), .25)
    O['raiz'] = (B, list(pos)); return O

def acaba(im, luz, forca=.75):
    """Contorno escuro, luz de recorte na cor do caminho e sombra suave atrás."""
    A = im.split()[3].point(lambda v: 255 if v > 110 else 0)
    dentro = ImageChops.subtract(A, ImageChops.offset(A, -2, 1)); beira = Image.composite(dentro, Image.new('L', im.size), A)   # borda da direita
    im = im.copy(); cl = Image.new('RGBA', im.size, luz + (255,)); im = Image.composite(Image.blend(im, cl, forca), im, beira)
    borda = A.filter(ImageFilter.MaxFilter(3)); out = Image.new('RGBA', im.size)
    out.paste((14, 8, 28, 255), (0, 0), borda); out.paste(im, (0, 0), A)
    return out
