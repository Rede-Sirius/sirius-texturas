from rig import *
"""Os cinco personagens das cartas. SIUZ e WES (skins 64x64) são preenchidos pelo telas.py."""
SIUZ = WES = None
W, H = 108, 188      # 54x94 pixels da tela, em dobro
def lamina():   # espada grande, na vertical, ponta para cima
    L = ['...#...'] + ['..#a#..'] + ['.#aab#.'] * 15 + ['.#aab#.', 'ggggggg', 'g.grg.g', '...m...', '...n...', '...m...', '...n...', '..ggg..']
    return '\n'.join(L)
PAL = {'#': '7424B4', 'a': 'F6C2FF', 'b': 'C257F5', 'g': '2BC4AE', 'r': 'FFE07A', 'm': '7A3B22', 'n': '55260F'}
def guerreiro():
    c = Cena(W, H, 4.25, 56, 88, yaw=-22, pitch=9)
    o = boneco(c, SIUZ, corpo=(4, 0, 0), cabeca=(6, 14, 3), bd=(-62, 14, -2), be=(10, 0, 8), pd=(-14, 0, -4), pe=(12, 0, 5))
    M, T = o['corpo']                                                                       # peitoral, cinto e capa
    c.solido(M, T, 9.4, 8.4, 5.6, 'E08E18', (-4.7, -8.4, -2.8)); c.solido(M, T, 7, 5, .5, 'FFD04A', (-3.5, -6.6, 2.8)); c.solido(M, T, 1.2, 7, .6, '2BC4AE', (-.6, -7.8, 3.0))
    c.solido(M, T, 2.4, 2.4, .7, 'C257F5', (-1.2, -4.6, 3.3), .95); c.solido(M, T, 9.2, 2, 5.4, '5A3320', (-4.6, -11.6, -2.7)); c.solido(M, T, 2.4, 2.4, .6, 'F2B634', (-1.2, -11.8, 2.7))
    c.solido(mul(M, rot(-9)), T, 10.5, 21, .7, 'B3213A', (-5.25, -21, -3.8)); c.solido(M, T, 11, 1.6, 6.4, 'D9304A', (-5.5, -.9, -3.2))
    for b, x in (('bd', -3.1), ('be', -2.1)):                                              # ombreiras e manoplas
        M2, T2 = o[b]; c.solido(M2, T2, 5.2, 3.6, 5.6, 'F5A623', (x, -1.2, -2.8)); c.solido(M2, T2, 5.6, 1, 6, 'FFF0A0', (x - .2, -1.9, -3)); c.solido(M2, T2, 4.9, 3.4, 4.9, 'C9740E', (-2.45, -8.2, -2.45))
    M2, T2 = o['bd']; R = mul(M2, rot(78, 0, 8)); P = [a + b for a, b in zip(T2, ap(M2, (0, -9.4, .5)))]
    c.pixels(R, P, lamina(), PAL, .98, 1, (3.5, 21), {'a': .9})
    M2, T2 = o['be']                                                                        # escudo
    R = mul(M2, rot(-14, 28, 0)); P = [a + b for a, b in zip(T2, ap(M2, (1.5, -7, 3)))]
    esc = '''
.sssssss.
sddddddds
sdddgddds
sddgggdds
sdggrggds
sddgggdds
sdddgddds
sddddddds
.sddddds.
..sddds..
...sss...
'''
    c.pixels(R, P, esc, {'s': 'FFD04A', 'd': 'A81F38', 'g': 'F2B634', 'r': 'FFE9A8'}, 1.05, 1.2, (4.5, 5))
    return acaba(c.pronto(), (255, 150, 120))
def comerciante():
    c = Cena(W, H, 4.4, 54, 88, yaw=20, pitch=9)
    o = boneco(c, SIUZ, corpo=(0, 0, 0), cabeca=(4, -14, -3), bd=(-30, 4, -4), be=(-72, -20, 6), pd=(-6, 0, -4), pe=(8, 0, 4))
    M, T = o['corpo']
    for x in (-4.5, 1.7): c.solido(M, T, 2.8, 11.6, 5, '6B3F22', (x, -11.8, -2.5)); c.solido(M, T, 2.2, 10.8, .5, '8F5A32', (x + .3, -11.3, 2.5))
    c.solido(M, T, 9.4, 1.8, 5.2, '3A2412', (-4.7, -10.4, -2.6)); c.solido(M, T, 2, 2, .7, 'FFD75E', (-1, -10.5, 2.7))
    for y in (-3, -6): c.solido(M, T, 1, 1, .5, 'FFD75E', (-2.6, y, 2.9)); c.solido(M, T, 1, 1, .5, 'FFD75E', (1.8, y, 2.9))
    c.solido(M, T, 3.4, 3.8, 2.4, 'B8863B', (-5.4, -13.8, 2)); c.solido(M, T, 2.4, 1, 1.8, '7A5520', (-4.9, -10.4, 2.3))
    M2, T2 = o['cabeca']                                                                    # chapéu com pena
    c.solido(M2, T2, 11.5, 1, 11.5, '2C6B3C', (-5.75, 6.6, -5.75)); c.solido(M2, T2, 8.8, 3.2, 8.8, '3F8F4E', (-4.4, 7.6, -4.4)); c.solido(M2, T2, 9.1, 1.1, 9.1, 'F2B634', (-4.55, 7.6, -4.55))
    c.solido(mul(M2, rot(-20, 0, -24)), T2, 1.4, 7, .8, 'FFF3D0', (0.2, 9.4, 4)); c.solido(mul(M2, rot(-20, 0, -24)), T2, .7, 5, 1, 'FF8A5B', (.5, 10.4, 4.1))
    M2, T2 = o['be']; P = [a + b for a, b in zip(T2, ap(M2, (0, -11.2, 0)))]; R = rot(0, -10, 0)      # moeda grande girando na mão
    moeda = '''
..kkkkk..
.kaaaaak.
kaabbbagk
kabgggagk
kabgwgagk
kabgggagk
kaaggggck
.kgggcck.
..kkkkk..
'''
    c.pixels(R, [P[0] + .5, P[1] + 5.4, P[2] + 1], moeda, {'k': 'A8650F', 'a': 'FFF0A6', 'b': 'FFE07A', 'g': 'FFC93C', 'c': 'E09A22', 'w': 'FFFFFF'}, .95, 1.3, (4.5, 4), {'a': 1, 'w': 1, 'b': 1})
    M2, T2 = o['bd']; P = [a + b for a, b in zip(T2, ap(M2, (0, -10.5, 1)))]                # saco de moedas
    c.solido(rot(0, 20), P, 7, 4.6, 6.4, 'C08F44', (-3.5, -7.8, -3.2)); c.solido(rot(0, 20), P, 5.6, 6.6, 5.2, 'CF9F54', (-2.8, -8.8, -2.6)); c.solido(rot(0, 20), P, 3.4, 1, 3.4, 'E0364C', (-1.7, -2.4, -1.7)); c.solido(rot(0, 20), P, 5, 1.2, 4.6, 'E3B763', (-2.5, -1.4, -2.3))
    c.solido(rot(0, 20), P, 3, 3, .5, 'FFE28A', (-1.5, -7, 3.2), 1)
    return acaba(c.pronto(), (255, 226, 130))
def mago():
    c = Cena(W, H, 3.95, 50, 105, yaw=20, pitch=9)
    o = boneco(c, WES, corpo=(0, 0, 0), cabeca=(2, -12, 2), bd=(-86, -12, -12), be=(-26, 0, 6), pd=(-4, 0, -2), pe=(4, 0, 2))
    M2, T2 = o['cabeca']                                                                    # chapéu pontudo
    c.solido(M2, T2, 14, 1, 14, '4C1D95', (-7, 6.4, -7)); c.solido(M2, T2, 9.4, 1.6, 9.4, 'F2B634', (-4.7, 7.4, -4.7))
    for k, (l, y, dx) in enumerate(((8.8, 9, 0), (7, 11.4, .3), (5, 13.6, 1), (3.2, 15.6, 2)), 0): c.solido(M2, T2, l, 2.6, l, ('7C3AED', '8B46F5', '7C3AED', 'A855F7')[k], (-l / 2 + dx, y, -l / 2 - k * .5))
    c.solido(M2, T2, 2, 2, .6, 'FFE28A', (-1, 7.2, 4.8), 1)
    M, T = o['corpo']; c.solido(M, T, 2, 2, .8, '4DFFF3', (-1, -2.6, 2.6), 1)
    M2, T2 = o['be']; P = [a + b for a, b in zip(T2, ap(M2, (0, -9.4, 1)))]; R = rot(4, 0, -5)       # cajado
    c.solido(R, P, 1.4, 29, 1.4, '7A4A22', (-.7, -13, -.7)); c.solido(R, P, .7, 29, 1.6, 'A8703A', (-.7, -13, -.6))
    for x, y, h in ((-3.6, 16, 5), (2.4, 16, 5)): c.solido(R, P, 1.2, h, 1.2, 'F2B634', (x, y, -.6))
    c.solido(R, P, 7.2, 1.3, 1.6, 'F2B634', (-3.6, 15, -.8))
    G = mul(R, rot(30, 40, 0)); PG = [a + b for a, b in zip(P, ap(R, (0, 20, 0)))]; c.solido(G, PG, 3.8, 3.8, 3.8, '4DFFF3', (-1.9, -1.9, -1.9), .9)
    M2, T2 = o['bd']; P = [a + b for a, b in zip(T2, ap(M2, (0, -13, 0)))]                  # orbe na mão
    for r, cor in ((3.6, 'A855F7'), (2.4, 'E9D5FF')): c.solido(rot(35, 40, 20), P, r, r, r, cor, (-r / 2, -r / 2, -r / 2 + (3.6 - r)), 1)
    return acaba(c.pronto(), (120, 250, 245))
def engenheiro():
    c = Cena(W, H, 4.3, 56, 90, yaw=-20, pitch=9)
    o = boneco(c, WES, corpo=(0, 0, 0), cabeca=(5, 14, 0), bd=(-24, 8, -4), be=(-118, 0, 4), pd=(-6, 0, -4), pe=(8, 0, 4))
    M, T = o['corpo']
    c.solido(M, T, 9, 9.4, 5.2, 'E8791E', (-4.5, -11.8, -2.6)); c.solido(M, T, 6, 4.4, .5, 'FF9A3D', (-3, -6.6, 2.6)); c.solido(M, T, 4, 2.4, .5, 'C45F10', (-2, -6.2, 3))
    for x in (-3.8, 2.2): c.solido(M, T, 1.6, 3.6, 5.4, 'C45F10', (x, -3, -2.7)); c.solido(M, T, 1.2, 1.2, .5, 'FFE28A', (x + .2, -3.4, 2.9))
    c.solido(M, T, 9.8, 1.8, 5.8, '4A2A15', (-4.9, -11.4, -2.9)); c.solido(M, T, 2.2, 2.2, .7, 'FFD75E', (-1.1, -11.6, 3)); c.solido(M, T, 2.4, 3, 1.4, '6B3F22', (2.4, -13.4, 2.4)); c.solido(M, T, .8, 3, .8, 'C9D3E4', (3, -11.4, 2.8))
    M2, T2 = o['cabeca']                                                                    # capacete com óculos
    c.solido(M2, T2, 9.6, 3.4, 9.6, 'FFC02E', (-4.8, 5.7, -4.8)); c.solido(M2, T2, 7.4, 1.2, 7.4, 'FFD75E', (-3.7, 9.1, -3.7)); c.solido(M2, T2, 9.6, 1, 2.4, 'E09A22', (-4.8, 5.5, 4.2)); c.solido(M2, T2, 1.8, 1.2, 9.8, 'FFF0A6', (-.9, 9.6, -4.9))
    for x in (-3.9, .5): c.solido(M2, T2, 3.4, 2.6, 1.2, '5A3A20', (x, 6.4, 4.8)); c.solido(M2, T2, 2.2, 1.5, .5, '4DFFF3', (x + .6, 6.95, 6), 1)
    M2, T2 = o['be']; P = [a + b for a, b in zip(T2, ap(M2, (0, -9.4, 0)))]                 # chave inglesa no ombro
    chave = '''
.kk...kk.
kak...kbk
kak...kbk
kaak.kabk
kaaakaabk
.kaaaabk.
..kaabk..
...kak...
...kak...
...kbk...
...kak...
...kak...
...kbk...
...kak...
...krk...
...krk...
...krk...
...kkk...
'''
    c.pixels(rot(0, -10, -24), P, chave, {'k': '6F7F9E', 'a': 'E8EFFA', 'b': 'AAB8D0', 'r': 'D94A2B'}, 1.0, 1.5, (4.5, 14))
    M2, T2 = o['bd']; P = [a + b for a, b in zip(T2, ap(M2, (0, -9, 2.2)))]                 # engrenagem
    eng = '''
...kk.kk...
.kkaakaakk.
.kaaaaaaak.
kaaabbbaaak
kaab...baak
.kab...bak.
kaab...bbak
kaaabbbabbk
.kaaaaabbk.
.kkabkabkk.
...kk.kk...
'''
    c.pixels(rot(0, 24, 10), [P[0] - 1, P[1] - 3, P[2] + 1.5], eng, {'k': '8A5A14', 'a': 'FFCF52', 'b': 'D9962A'}, .95, 1.8, (5.5, 5))
    return acaba(c.pronto(), (255, 200, 110))
def explorador():
    c = Cena(W, H, 3.75, 50, 98, yaw=0, pitch=9)
    a = boneco(c, WES, pos=(5.2, 3, -7), corpo=(0, -20, 0), cabeca=(-6, -12, 0), bd=(-14, 0, -4), be=(-160, 0, 10), pd=(0, 0, 0), pe=(0, 0, 0))
    M2, T2 = a['cabeca']
    c.solido(M2, T2, 13, 1, 13, '8A5F32', (-6.5, 6.4, -6.5)); c.solido(M2, T2, 8.8, 3.2, 8.8, 'B98545', (-4.4, 7.4, -4.4)); c.solido(M2, T2, 9.1, 1.1, 9.1, '3FA34D', (-4.55, 7.4, -4.55))
    M2, T2 = a['be']; P = [q + b for q, b in zip(T2, ap(M2, (0, -10, 0)))]                  # lanterna erguida
    c.solido(rot(0, 20), P, .6, 2, .6, '3A2A20', (-.3, -1.4, -.3)); c.solido(rot(0, 20), P, 3.8, .9, 3.8, '3A4660', (-1.9, -2.2, -1.9)); c.solido(rot(0, 20), P, 3, 3.4, 3, 'FFE07A', (-1.5, -5.6, -1.5), 1.1); c.solido(rot(0, 20), P, 3.8, .9, 3.8, '3A4660', (-1.9, -6.5, -1.9))
    b = boneco(c, SIUZ, pos=(-4.6, 0, 3), corpo=(0, 18, 0), cabeca=(12, 8, 0), bd=(-58, -26, 0), be=(-58, 26, 0), pd=(-8, 0, -2), pe=(8, 0, 2))
    M, T = b['corpo']; c.solido(M, T, 7.6, 9.6, 3.8, '7A4E28', (-3.8, -10, -6.2)); c.solido(M, T, 9, 3, 3, 'C24A3A', (-4.5, .2, -5.8))
    for x in (-3.6, 2.2): c.solido(M, T, 1.4, 10, 4.8, '8A5F32', (x, -10, -2.4))
    mapa = '''
.mmmmmmmmmmm.
mppppqpppqppm
mpvvpqppqqppm
mpvvrqppqxpxm
mppprrpppqxpm
mpppprrrrxpxm
mpgppqpppqppm
mppppqpppqppm
.mmmmmmmmmmm.
'''
    P = [T[0] + 1.6, T[1] - 8.6, T[2] + 9.2]
    c.pixels(rot(-34, 12, 0), P, mapa, {'m': 'A8874C', 'p': 'F1DFAE', 'q': 'D9C189', 'v': '6FBF73', 'g': '6FBF73', 'r': 'B5673A', 'x': 'E0364C'}, .95, .7, (6.5, 4))
    return acaba(c.pronto(), (140, 235, 255))
FIG = [('guerreiro', guerreiro), ('comerciante', comerciante), ('mago', mago), ('engenheiro', engenheiro), ('explorador', explorador)]
