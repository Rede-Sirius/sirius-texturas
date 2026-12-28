"""Refaz ícones em alta: contorno curvo no lugar dos degraus, volume e luz.
Uso (só precisa de numpy; o Python que vem no Blender serve): python hd.py <entrada> <saida> < icones.rgba > icones-hd.rgba
entrada = lado do desenho pequeno (16, 24) ou 256 para desenho já grande, que só ganha a luz. saida divide entrada x 16 (ou 256)."""
import sys
import numpy as np

def epx(a):
    h, w = a.shape[:2]; p = np.pad(a, ((1, 1), (1, 1)), mode='edge')
    P, A, B, C, D = p[1:-1, 1:-1], p[:-2, 1:-1], p[1:-1, 2:], p[1:-1, :-2], p[2:, 1:-1]
    o = np.empty((h * 2, w * 2), a.dtype)
    o[::2, ::2] = np.where((C == A) & (C != D) & (A != B), A, P); o[::2, 1::2] = np.where((A == B) & (A != C) & (B != D), B, P)
    o[1::2, ::2] = np.where((D == C) & (D != B) & (C != A), C, P); o[1::2, 1::2] = np.where((B == D) & (B != A) & (D != C), D, P)
    return o

def borra(m, s):
    r = int(s * 3); k = np.exp(-np.arange(-r, r + 1) ** 2 / (2 * s * s)); k = np.fft.rfft(k / k.sum(), 512); m = m.astype(float)
    for eixo in (0, 1):
        m = np.moveaxis(m, eixo, -1); n = m.shape[-1]; m = np.moveaxis(np.fft.irfft(np.fft.rfft(m, 512) * k, 512)[..., r:r + n], -1, eixo)
    return m

def hd(a, lado):
    a = a.astype(int); a[a[..., 3] < 128] = 0
    cores, idx = np.unique(a.reshape(-1, 4), axis=0, return_inverse=True); idx = np.pad(idx.reshape(a.shape[:2]), 1, constant_values=int(np.where(cores[:, 3] == 0)[0][0]) if (cores[:, 3] == 0).any() else 0)
    if len(a) == 256: g = np.pad(idx, 15, mode='edge')
    else:
        g = np.kron(epx(epx(idx)), np.ones((4, 4), int))
        g = np.stack([borra(g == k, 4.2) for k in range(len(cores))]).argmax(0)
    rgb = cores[g][..., :3].astype(float); vivo = cores[g][..., 3] > 0; lum = rgb @ (.3, .59, .11); traco = lum < 62
    # dentro da mesma família de cor as faixas viram degradê; o traco escuro fica nítido
    miolo = vivo & ~traco; peso = borra(miolo, 5); suave = np.stack([borra(rgb[..., c] * miolo, 5) for c in range(3)], -1) / np.maximum(peso, 1e-3)[..., None]
    perto = np.exp(-(np.abs(suave - rgb).max(-1) / 60) ** 2)[..., None] * miolo[..., None]; rgb = rgb * (1 - perto) + suave * perto
    alt = sum(borra(miolo, s) for s in (3, 6, 11)) * miolo; alt = borra(alt, 2.5); gy, gx = np.gradient(alt)
    luz = np.clip((gx + gy) * 14, -1, 1) * miolo
    sobe, desce = np.clip(luz, 0, 1)[..., None], np.clip(-luz, 0, 1)[..., None]
    rgb = rgb + (255 - rgb) * sobe * .55; rgb = rgb * (1 - desce * .42)
    rgb = np.clip(rgb, 0, 255); A = vivo * 255.
    pre = np.dstack([rgb * (A[..., None] / 255), A]); n = pre.shape[0]; b = 16; pre = pre[b:-b, b:-b]                  # tira a borda: 256
    f = pre.shape[0] // lado; p = pre.reshape(lado, f, lado, f, 4).mean((1, 3)); al = p[..., 3:]
    cor = np.where(al > 0, p[..., :3] * 255 / np.maximum(al, 1), 0)
    return np.dstack([cor, al]).round().clip(0, 255).astype('uint8')

if __name__ == '__main__':
    e = np.frombuffer(sys.stdin.buffer.read(), 'uint8').reshape(-1, int(sys.argv[1]), int(sys.argv[1]), 4)
    for i in e: sys.stdout.buffer.write(hd(i, int(sys.argv[2])).tobytes())
