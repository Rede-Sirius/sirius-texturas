"""Troca os ícones de rank e de cargo do pacote por versões em alta: 64x64 nos menus e 36x36 no chat e no tab.
Uso: python icones-hd.py <pacote-entrada.zip> <pacote-saida.zip> <pasta-vips> <python-com-numpy>
A entrada é a saída do gerar-caminhos.py (ícones de 16x16). Também grava os 5 brasões VIP do site (256x256). Precisa de Pillow; o hd.py roda no python-com-numpy."""
import hashlib, io, os, re, subprocess, sys, zipfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import desenhos as D
ENTRADA, SAIDA, VIPS, NUMPY = sys.argv[1:5]; AQUI = os.path.dirname(os.path.abspath(__file__)); T = 'assets/sirius/textures/'
z = zipfile.ZipFile(ENTRADA); arq = {n: z.read(n) for n in z.namelist() if not n.endswith('/')}
def abre(n): return Image.open(io.BytesIO(arq[n])).convert('RGBA')
def png(im): b = io.BytesIO(); im.save(b, 'PNG', optimize=True); return b.getvalue()
def cor(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

def alta(ims, lado):
    """Manda para o hd.py em 4 processos e devolve na mesma ordem."""
    if not ims: return []
    e, t = ims[0].width, lado * lado * 4; f = -(-len(ims) // 4)
    def um(p): return subprocess.run([NUMPY, os.path.join(AQUI, 'hd.py'), str(e), str(lado)], input=b''.join(i.tobytes() for i in p), stdout=subprocess.PIPE, check=True).stdout
    with ThreadPoolExecutor(4) as ex: b = b''.join(ex.map(um, [ims[i:i + f] for i in range(0, len(ims), f)]))
    assert len(b) == t * len(ims); return [Image.frombytes('RGBA', (lado, lado), b[i * t:i * t + t]) for i in range(len(ims))]

RAMPA = {'guerreiro': [('8A5A5A', 'C24A4A'), ('B0BAC9', 'E4ECF7'), ('D0453F', 'FF6A4D'), ('B02BD0', 'FF3D7F')],
         'comerciante': [('B87333', 'E89A4A'), ('8A5630', 'C98A3E'), ('2F9E57', '5BE08A'), ('12B5A6', '5FFFD0')],
         'explorador': [('4A7A8C', '4DB8D8'), ('4C8F5A', '6BD87E'), ('6E7FA8', '9DB6FF'), ('2B6CF0', '4DFFF3')]}
def desenho(cam, n):
    d, k = (n - 11) // 10, ((n - 11) % 10) / 9
    def m(a, b): return tuple(int(x + (y - x) * k) for x, y in zip(cor(a)[:3], cor(b)[:3]))
    b = m(*RAMPA[cam][d]); t = lambda f: tuple(min(255, int(v * f)) for v in b) + (255,)
    im = D.DESENHO[cam][d]({'#': t(.2), 'a': t(1.3), 'b': t(1), 'c': t(.68), 'w': cor('F5F3FF'), 'g': m('9A7A4A', 'FFC93E') + (255,), 'r': cor('8A5630'), 'v': cor('E0364C')})
    return D.marco(im) if n % 10 == 0 else im

nomes = sorted(n for n in arq if n.startswith((T + 'item/rank/', T + 'item/cargo/')) and n.endswith('.png'))
grupo = {16: [], 256: []}
for n in nomes:
    m = re.search(r'(guerreiro|comerciante|explorador)_(\d+)\.png$', n)
    if not m: assert abre(n).size == (16, 16), f'{n}: já está em alta; use o pacote do gerar-caminhos.py'
    grupo[256 if m else 16].append((n, desenho(m[1], int(m[2])) if m else abre(n)))
def glifo(n):
    p, b = n[len(T + 'item/'):].split('/'); b = b[:-4]
    if p == 'cargo': return f'{T}font/cargo/{b}.png'
    c, i = b.rsplit('_', 1); return f'{T}font/rank/{i}.png' if c == 'normal' else f'{T}font/rank_{c}/{i}.png'
def largura(im): return im.getbbox()[2]
trocados = 0
for e, l in grupo.items():
    for (n, _), im in zip(l, alta([i for _, i in l], 64)):
        g = glifo(n); velho = abre(g); assert velho.size == (18, 18), g
        arq[n] = png(im); p = im.resize((32, 32), Image.BOX); novo = Image.new('RGBA', (36, 36)); novo.alpha_composite(p, (2, 2))
        # o jogo mede a letra pela última coluna pintada: iguala à antiga para o texto ao lado não andar
        fim = largura(velho) * 2; novo.paste((0, 0, 0, 0), (fim, 0, 36, 36)); r = novo.getpixel((fim - 1, 18)); novo.putpixel((fim - 1, 18), r if r[3] else (0, 0, 0, 1))
        assert largura(novo) == fim; arq[g] = png(novo); trocados += 1
os.makedirs(VIPS, exist_ok=True)
for (n, _), im in zip(D.VIPS.items(), alta([f() for f in D.VIPS.values()], 256)):   # 82%: sobra espaço para a moldura do site
    q = Image.new('RGBA', (256, 256)); q.alpha_composite(im.resize((210, 210), Image.LANCZOS), (23, 23)); q.save(os.path.join(VIPS, f'vip-{n}.png'), optimize=True)
with zipfile.ZipFile(SAIDA, 'w', zipfile.ZIP_DEFLATED) as s:
    for n in sorted(arq): i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; s.writestr(i, arq[n])
print('sha1', hashlib.sha1(open(SAIDA, 'rb').read()).hexdigest(), 'ícones', trocados)
