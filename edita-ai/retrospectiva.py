"""Retrospectiva 2026 personalizada por cliente (1080x1920, ~35s).
Uso: python3 retrospectiva.py  (gera para todas as clientes de CLIENTES)"""
import sys; sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
import os, wave
OUTR = '/home/user/edita-ai/retro/'
os.makedirs(OUTR, exist_ok=True)

CLIENTES = [
    dict(nome='Cristielli', visitas=20, mais_de=True, meses=list(range(12)),
         servico='extensão de cílios', ranking=1, desde=2024),
    dict(nome='Mariana', visitas=20, mais_de=True, meses=list(range(12)),
         servico='extensão de cílios', ranking=2, desde=2025),
    dict(nome='Glaucia', visitas=18, mais_de=True, meses=[m for m in range(12) if m not in (2, 4)],
         servico='extensão de cílios', ranking=3, desde=2024),
    dict(nome='Júlia', visitas=12, mais_de=True, meses=[m for m in range(12) if m not in (7, 8)],
         servico='extensão de cílios', ranking=4, desde=2025),
    dict(nome='Larissa', visitas=9, mais_de=False, meses=[8, 9, 10, 11],
         servico='extensão de cílios', ranking=5, desde=2026),
    dict(nome='Mayra', visitas=8, mais_de=False, meses=[7, 8, 9, 10, 11],
         servico='extensão de cílios', ranking=6, desde=2026),
    dict(nome='Franciele', visitas=7, mais_de=False, meses=[m for m in range(12) if m not in (1, 2, 5, 9)],
         servico='extensão de cílios', ranking=7, desde=2024),
    dict(nome='Cristina', visitas=4, mais_de=False, meses=[10, 11],
         servico='extensão de cílios', ranking=8, desde=2024),
    dict(nome='Debora', visitas=6, mais_de=False, meses=[3, 5, 7, 8, 9, 11],
         servico='design com henna', ranking=10, desde=2024),
]

ESCURO = (38, 25, 19); CAFE = (62, 40, 29)
MESES = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ']


def esp(t): return ' '.join(t)  # letras espaçadas


def grad(c1, c2):
    a = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(c1)[None, None] * (1 - a) + np.array(c2)[None, None] * a).repeat(W, 1)
    return Image.fromarray(arr.astype(np.uint8)).convert('RGBA')


def brilho(im, cx, cy, r, cor, forca=0.35):
    g = Image.new('RGBA', (W, H), cor + (0,))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor + (int(255 * forca),))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.45)))


def estrela(d, x, y, s, cor):
    d.polygon([(x, y - s), (x + s * .22, y - s * .22), (x + s, y), (x + s * .22, y + s * .22),
               (x, y + s), (x - s * .22, y + s * .22), (x - s, y), (x - s * .22, y - s * .22)], fill=cor)


def txt(im, xy, t, f, cor, a=1.0, dy=0, anchor='mm'):
    if a <= 0: return
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(l).text((xy[0], xy[1]), t, font=f, fill=cor + (255,), anchor=anchor)
    put(im, l, min(a, 1), dy=dy)


def ap(t, t0, d=0.5): return ease((t - t0) / d)


def anel(im, cy, r, cor, a=1.0):
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(l).ellipse((W / 2 - r, cy - r, W / 2 + r, cy + r), outline=cor + (int(90 * a),), width=2)
    im.alpha_composite(l)


# ------------------------------------------------------------------ cenas
def c_abertura(c, t):
    im = grad(ESCURO, (24, 16, 12)); brilho(im, W / 2, 820, 380, DOURADO, 0.10 * ap(t, 0.3, 1.2))
    anel(im, 820, 330, DOURADO, ap(t, 0.6, 1))
    p = ap(t, 0.2); txt(im, (W / 2, 610), 'Sua retrospectiva', pf(500, s=78), BEGE, p, 30 * (1 - p))
    p = ap(t, 0.8, 0.7); put_zoom(im, (W / 2, 790), 'de 2026', pf(700, True, 150), DCLARO, p)
    p = ap(t, 1.5); txt(im, (W / 2, 960), 'aqui no studio', pf(500, s=68), BEGE, p, 30 * (1 - p))
    p = ap(t, 2.1); txt(im, (W / 2, 1070), 'chegou.', pf(500, True, 64), DCLARO, p, 20 * (1 - p))
    return im


def put_zoom(im, xy, t, f, cor, p):
    if p <= 0: return
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(l).text(xy, t, font=f, fill=cor + (255,), anchor='mm')
    put(im, l, min(p, 1), sc=0.82 + 0.18 * p, center=xy)


def c_visitas(c, t):
    im = grad(CAFE, ESCURO); anel(im, 900, 300, DOURADO, ap(t, 0.3, 1))
    p = ap(t, 0.1); txt(im, (W / 2, 560), 'Você esteve aqui', pf(500, s=64), BEGE, p, 30 * (1 - p))
    if c['mais_de']:
        p = ap(t, 0.5); txt(im, (W / 2, 660), 'mais de', pf(500, True, 56), DCLARO, p)
    q = ease((t - 0.6) / 1.6); n = int(round(c['visitas'] * q))
    if t > 0.6:
        brilho(im, W / 2, 880, 230, DOURADO, 0.12 * q)
        txt(im, (W / 2, 880), str(n), pf(700, s=300), DCLARO, min(1, (t - 0.6) / 0.3))
    p = ap(t, 2.3); txt(im, (W / 2, 1110), 'vezes em 2026.', pf(500, True, 60), BEGE, p, 20 * (1 - p))
    return im


def c_meses(c, t):
    im = grad((244, 236, 228), FUNDO)
    p = ap(t, 0.1); txt(im, (W / 2, 600), 'De janeiro a dezembro:', pf(500, s=62), MARROM, p, 20 * (1 - p))
    d = ImageDraw.Draw(im); f = ms(700, 26)
    for i, m in enumerate(MESES):
        r, k = divmod(i, 4); x = W / 2 + (k - 1.5) * 200; y = 760 + r * 110
        ok = i in c['meses']; ti = 0.7 + i * 0.16; q = ease((t - ti) / 0.25)
        box = (x - 85, y - 38, x + 85, y + 38)
        if ok and q > 0:
            fill = tuple(int(FUNDO[j] * (1 - q) + MARROM[j] * q) for j in range(3))
            d.rounded_rectangle(box, 38, fill=fill, outline=MARROM, width=2)
            d.text((x, y), m, font=f, fill=tuple(int(MARROM[j] * (1 - q) + DCLARO[j] * q) for j in range(3)), anchor='mm')
        else:
            d.rounded_rectangle(box, 38, outline=(200, 180, 165), width=2)
            d.text((x, y), m, font=f, fill=(170, 145, 130), anchor='mm')
    p = ap(t, 2.9)
    ms_ = sorted(c['meses']); seguido = ms_ == list(range(ms_[0], 12))
    if len(ms_) == 12: frase = 'Todos os meses!'
    elif c['desde'] == 2026 and seguido: frase = 'Desde que chegou, todo mês!'
    elif len(ms_) >= 9: frase = '%d de 12 meses!' % len(ms_)
    else: frase = 'Que venham mais em 2027!'
    sz = 76
    while ImageDraw.Draw(im).textlength(frase, font=pf(600, True, sz)) > 900: sz -= 2
    put_zoom(im, (W / 2, 1150), frase, pf(600, True, sz), DOURADO, p)
    return im


def olho_ext(im, cx, cy, s, t):
    """Olho fechado; cílios naturais curtos e depois a extensão 'crescendo' fio a fio."""
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    us = np.linspace(0, 1, 80)
    pts = [(cx - s + 2 * s * u, cy + 0.30 * s * math.sin(math.pi * u)) for u in us]
    m = max(2, int(len(pts) * min(t / 0.7, 1)))
    d.line(pts[:m], fill=MARROM, width=8, joint='curve')
    # sobrancelha suave
    if t > 0.3:
        q = min(1, (t - 0.3) / 0.7)
        bp = [(cx - s * 1.0 + 2.1 * s * u, cy - 0.62 * s - 0.22 * s * math.sin(math.pi * (u * 0.8 + 0.08))) for u in us]
        for j in range(max(2, int(80 * q)) - 1):
            u = j / 79; wd = int(6 + 12 * math.sin(math.pi * min(1, u * 1.4)) ** 0.7)
            d.line([bp[j], bp[j + 1]], fill=(150, 110, 90), width=wd)
    nl = 26
    for j in range(nl):
        u = 0.06 + 0.88 * j / (nl - 1)
        x, y = cx - s + 2 * s * u, cy + 0.30 * s * math.sin(math.pi * u)
        dx, dy = (u - 0.5) * 1.5, 1.0; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
        base = s * (0.10 + 0.04 * math.sin(math.pi * u))
        ext = s * (0.20 + 0.14 * math.sin(math.pi * u)) * ease((t - 1.0 - j * 0.035) / 0.35)
        L = base + ext if t > 0.6 else base * min(1, max(0, (t - 0.4) / 0.2))
        if L <= 1: continue
        # leve curvatura para fora
        mx, my = x + dx * L * 0.55 + (u - 0.5) * 6, y + dy * L * 0.55
        ex, ey = x + dx * L + (u - 0.5) * 18, y + dy * L * 0.92
        d.line([(x, y), (mx, my), (ex, ey)], fill=ESCURO, width=4, joint='curve')
    im.alpha_composite(l)
    if t > 2.2:
        q = min(1, (t - 2.2) / 0.4); d2 = ImageDraw.Draw(im)
        for (ox, oy, ss) in [(s * 1.15, -s * 0.2, 22), (-s * 1.2, s * 0.1, 16), (s * 0.9, s * 0.75, 14)]:
            estrela(d2, cx + ox, cy + oy, ss * q, DOURADO)


def sobrancelha(im, cx, cy, s, t, henna=True):
    """Olho fechado discreto + mapeamento dourado + sobrancelha preenchida (henna) e fios."""
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    us = np.linspace(0, 1, 80); ey = cy + 0.25 * s
    olhop = [(cx - s * 0.85 + 1.7 * s * u, ey + 0.26 * s * math.sin(math.pi * u)) for u in us]
    d.line(olhop[:max(2, int(80 * min(1, t / 0.6)))], fill=MARROM + (255,), width=7, joint='curve')
    if t > 0.4:
        for j in range(14):
            u = 0.1 + 0.8 * j / 13; x, y = olhop[int(u * 79)]
            L = s * (0.07 + 0.05 * math.sin(math.pi * u)) * min(1, (t - 0.4) / 0.3)
            d.line((x, y, x + (u - 0.5) * L * 1.2, y + L), fill=ESCURO + (255,), width=3)
    # forma da sobrancelha (início, arco, cauda)
    def borda(u, cima):
        x = cx - s * 1.0 + 2.05 * s * u
        arco = math.sin(math.pi * min(1, u / 0.72) * 0.5) if u < 0.72 else 1 - (u - 0.72) / 0.28 * 0.55
        y = cy - 0.55 * s - 0.30 * s * arco
        esp_ = s * (0.15 * (1 - u) ** 0.7 + 0.018) * (0.55 + 0.45 * sm(u / 0.09))
        return (x, y - esp_ / 2) if cima else (x, y + esp_ / 2)
    sup = [borda(u, True) for u in us]; inf = [borda(u, False) for u in us]
    # mapeamento dourado
    q = min(1, max(0, (t - 0.3) / 0.8))
    if q > 0:
        a0 = borda(0, False); a1 = borda(0.72, True); a2 = borda(1, True)
        for (p0, p1) in [((cx - s * 0.62, ey + 0.1 * s), (a0[0], a0[1] - 0.5 * s)),
                         ((cx - s * 0.62, ey + 0.1 * s), a1), ((cx - s * 0.62, ey + 0.1 * s), a2)]:
            d.line((p0[0], p0[1], p0[0] + (p1[0] - p0[0]) * q, p0[1] + (p1[1] - p0[1]) * q), fill=DOURADO + (150,), width=2)
        for pt in [a0, a1, a2]:
            d.ellipse((pt[0] - 7 * q, pt[1] - 7 * q, pt[0] + 7 * q, pt[1] + 7 * q), fill=DOURADO + (255,))
    # contorno e preenchimento da esquerda para a direita
    q = min(1, max(0, (t - 0.9) / 0.5))
    if q > 0: d.line(sup + inf[::-1] + [sup[0]], fill=(120, 80, 60, int(200 * q)), width=3)
    q = ease((t - 1.3) / 1.0)
    if q > 0:
        k = max(2, int(80 * q))
        cor = (112, 72, 52, 200) if henna else (130, 95, 75, 150)
        d.polygon(sup[:k] + inf[:k][::-1], fill=cor)
    # fios por cima
    q = (t - 1.6) / 1.0
    if q > 0:
        rs = np.random.default_rng(3)
        for j in range(int(70 * min(1, q))):
            u = rs.uniform(0.02, 0.98); a, b = borda(u, True), borda(u, False); f = rs.uniform(0.15, 0.95)
            x, y = a[0], b[1] + (a[1] - b[1]) * f
            ang = -1.25 + u * 1.0 + rs.normal(0, 0.12); L = s * rs.uniform(0.07, 0.12)
            d.line((x, y, x + L * math.cos(ang), y + L * math.sin(ang)), fill=(70, 42, 30, 220), width=2)
    im.alpha_composite(l)
    if t > 2.4:
        q = min(1, (t - 2.4) / 0.4); d2 = ImageDraw.Draw(im)
        for (ox, oy, ss) in [(s * 1.2, -s * 0.9, 22), (-s * 1.15, -s * 0.4, 16), (s * 0.9, s * 0.5, 14)]:
            estrela(d2, cx + ox, cy + oy, ss * q, DOURADO)


def c_servico(c, t):
    im = grad((236, 216, 204), (222, 196, 182)); brilho(im, W / 2, 1060, 320, BR, 0.35)
    p = ap(t, 0.1); txt(im, (W / 2, 560), 'Seu serviço favorito foi', pf(500, s=58), MARROM, p, 20 * (1 - p))
    p = ap(t, 0.6, 0.7); txt(im, (W / 2, 670), c['servico'], pf(600, True, 86), DOURADO, p, 30 * (1 - p))
    if t > 0.9:
        if 'sobrancelha' in c['servico'] or 'design' in c['servico'] or 'brow' in c['servico']:
            sobrancelha(im, W / 2, 1060, 240, t - 0.9, henna='henna' in c['servico'])
        else:
            olho_ext(im, W / 2, 1060, 240, t - 0.9)
    return im


def c_ranking(c, t):
    im = grad((246, 239, 232), FUNDO)
    p = ap(t, 0.1); txt(im, (W / 2, 520), 'Parabéns, %s!' % c['nome'], pf(600, True, 72), DOURADO, p, 20 * (1 - p))
    p = ap(t, 0.6); txt(im, (W / 2, 640), 'Você está na', pf(500, s=56), MARROM, p, 20 * (1 - p))
    p = ap(t, 1.1, 0.7)
    if p > 0:
        brilho(im, W / 2, 870, 220, DCLARO, 0.45 * p)
        l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
        n = str(c['ranking']); fN = pf(700, s=300); wN = d.textlength(n, font=fN)
        d.text((W / 2 - 25, 880), n, font=fN, fill=DOURADO + (255,), anchor='mm')
        d.text((W / 2 - 25 + wN / 2 + 8, 790), 'a', font=pf(700, s=90), fill=DOURADO + (255,), anchor='lm')
        d.line((W / 2 - 25 + wN / 2 + 12, 830, W / 2 - 25 + wN / 2 + 58, 830), fill=DOURADO + (255,), width=5)
        put(im, l, p, sc=0.7 + 0.3 * p, center=(W / 2, 880))
    if t > 1.6:
        q = ease((t - 1.6) / 0.5); d = ImageDraw.Draw(im)
        for (ox, oy, ss) in [(-190, -110, 26), (200, -60, 20), (170, 150, 14), (-200, 120, 16)]:
            estrela(d, W / 2 + ox * (1.45 if c['ranking'] >= 10 else 1), 880 + oy, ss * q, DOURADO)
    p = ap(t, 1.8); txt(im, (W / 2, 1100), 'colocação no ranking', pf(500, s=56), MARROM, p, 20 * (1 - p))
    txt(im, (W / 2, 1170), 'de clientes do ano', pf(500, s=56), MARROM, p, 20 * (1 - p))
    return im


def c_desde(c, t):
    im = grad(CAFE, ESCURO)
    p = ap(t, 0.1); txt(im, (W / 2, 700), 'Juntas desde', pf(500, s=66), BEGE, p, 20 * (1 - p))
    # ano "rolando" até o certo
    q = ease((t - 0.5) / 1.3); ini = c['desde'] - 4
    yr = ini + q * (c['desde'] - ini); a, frac = int(yr), yr - int(yr)
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l); f = pf(700, s=220)
    if t > 0.5:
        d.text((W / 2, 900 - frac * 230), str(a), font=f, fill=DCLARO + (255,), anchor='mm')
        if frac > 0.01: d.text((W / 2, 900 + (1 - frac) * 230), str(a + 1), font=f, fill=DCLARO + (255,), anchor='mm')
        mk = Image.new('L', (W, H), 0); ImageDraw.Draw(mk).rectangle((0, 780, W, 1020), fill=255)
        l.putalpha(Image.fromarray(np.minimum(np.asarray(l.getchannel('A')), np.asarray(mk.filter(ImageFilter.GaussianBlur(14))))))
        im.alpha_composite(l)
    p = ap(t, 2.0)
    if p > 0:
        d = ImageDraw.Draw(im); w = 150 * p
        d.line((W / 2 - w, 1060, W / 2 + w, 1060), fill=DOURADO, width=2)
        txt(im, (W / 2, 1110), esp('ATÉ HOJE'), ms(700, 28), BEGE, p)
    return im


def c_cartao(c, t):
    im = grad((228, 206, 192), (214, 186, 170))
    p = ease((t - 0.1) / 0.7); y0 = 300 + 120 * (1 - p)
    if p <= 0: return im
    card = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    box = (170, y0, W - 170, y0 + 1180)
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((box[0], box[1] + 20, box[2], box[3] + 20), 40, fill=(70, 40, 25, 70))
    card.alpha_composite(sh.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(card); d.rounded_rectangle(box, 40, fill=(248, 242, 236, 255))
    d.rounded_rectangle((box[0] + 22, box[1] + 22, box[2] - 22, box[3] - 22), 28, outline=DCLARO + (255,), width=2)
    put(im, card, p)
    y = y0
    itens = [('SEU 2026 NO STUDIO', None), (None, c['nome']),
             ('VISITAS', ('mais de %d' % c['visitas']) if c['mais_de'] else str(c['visitas'])),
             ('SERVIÇO FAVORITO', c['servico'].capitalize()),
             ('RANKING', '%dª colocação' % c['ranking']), ('CLIENTE DESDE', str(c['desde']))]
    txt(im, (W / 2, y + 100), esp('SEU 2026 NO STUDIO'), ms(700, 24), DOURADO, ap(t, 0.5))
    pn = ap(t, 0.7); txt(im, (W / 2, y + 200), c['nome'], pf(600, True, 90), MARROM, pn, 15 * (1 - pn))
    if pn > 0: ImageDraw.Draw(im).line((W / 2 - 70 * pn, y + 285, W / 2 + 70 * pn, y + 285), fill=DCLARO, width=3)
    for k, (lab, val) in enumerate(itens[2:]):
        q = ap(t, 1.1 + 0.45 * k); yy = y + 370 + k * 175
        txt(im, (W / 2, yy), esp(lab), ms(700, 22), DOURADO, q)
        txt(im, (W / 2, yy + 62), val, pf(500, s=58), ESCURO, q, 15 * (1 - q))
    q = ap(t, 3.0); txt(im, (W / 2, y + 1095), '@materencelash', ms(600, 26), SUAVE, q)
    return im


def c_final(c, t):
    im = grad((24, 16, 12), ESCURO); anel(im, 860, 330, DOURADO, ap(t, 0.3, 1))
    p = ap(t, 0.1); txt(im, (W / 2, 660), 'Obrigada por cada horário.', pf(500, True, 54), DCLARO, p, 20 * (1 - p))
    p = ap(t, 0.9); txt(im, (W / 2, 790), 'Que 2027 seja', pf(500, s=72), BEGE, p, 20 * (1 - p))
    txt(im, (W / 2, 880), 'ainda mais', pf(500, s=72), BEGE, p, 20 * (1 - p))
    p = ap(t, 1.7, 0.7)
    if p > 0: brilho(im, W / 2, 1010, 200, DOURADO, 0.15 * p)
    put_zoom(im, (W / 2, 1010), 'lindo.', pf(700, True, 140), DCLARO, p)
    q = ap(t, 2.6)
    if q > 0:
        l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
        olho(d, W / 2, 1170, 44, 1.0, cor=DOURADO, w=4)
        d.text((W / 2, 1270), '@materencelash', font=ms(600, 30), fill=DCLARO + (255,), anchor='mm')
        put(im, l, q)
    return im


CENAS = [(c_abertura, 4.0), (c_visitas, 4.0), (c_meses, 4.6), (c_servico, 4.8),
         (c_ranking, 4.4), (c_desde, 3.8), (c_cartao, 5.4), (c_final, 4.6)]
TR = 0.35  # duração da passagem entre telas


def barra(im, t, total):
    d = ImageDraw.Draw(im); n = len(CENAS); x0, x1, y = 60, W - 60, 110; g = 10
    w = (x1 - x0 - g * (n - 1)) / n; acc = 0
    for i, (_, du) in enumerate(CENAS):
        xa = x0 + i * (w + g); f = min(1, max(0, (t - acc) / du))
        d.rounded_rectangle((xa, y, xa + w, y + 5), 3, fill=(180, 160, 145, 255))
        if f > 0: d.rounded_rectangle((xa, y, xa + max(5, w * f), y + 5), 3, fill=DOURADO)
        acc += du


def quadro(c, t):
    acc = 0
    for i, (fn, du) in enumerate(CENAS):
        if t < acc + du or i == len(CENAS) - 1:
            lt = t - acc; im = fn(c, lt)
            if i > 0 and lt < TR:  # entra por cima da anterior
                pv, pdu = CENAS[i - 1]; prev = pv(c, pdu + lt)
                im = Image.blend(prev.convert('RGB'), im.convert('RGB'), sm(lt / TR)).convert('RGBA')
            barra(im, t, sum(d for _, d in CENAS)); return im
        acc += du


# ------------------------------------------------------------------ trilha própria (sem direitos autorais)
def trilha(path, dur):
    sr = 48000; n = int(sr * dur); tt = np.arange(n) / sr; out = np.zeros((n, 2))
    nota = lambda m: 440 * 2 ** ((m - 69) / 12)
    acordes = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
    cd = 4.4
    for k in range(int(dur / cd) + 1):
        ch = acordes[k % 4]; t0 = k * cd; i0 = int(t0 * sr); i1 = min(n, int((t0 + cd + 1.5) * sr))
        if i0 >= n: break
        lt = tt[i0:i1] - t0; env = np.minimum(1, lt / 1.2) * np.exp(-np.maximum(0, lt - cd) / 0.6)
        for j, m in enumerate(ch):
            f = nota(m); s = (np.sin(2 * np.pi * f * lt) + 0.3 * np.sin(2 * np.pi * 2 * f * lt + 0.5)) * env * 0.045
            out[i0:i1, 0] += s * (1 - j * 0.1); out[i0:i1, 1] += s * (0.7 + j * 0.1)
        # caixinha de música: arpejo suave
        arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 24, ch[1] + 12]
        for a, m in enumerate(arp):
            ta = t0 + a * cd / 8; ia = int(ta * sr); ib = min(n, ia + int(1.6 * sr))
            if ia >= n: break
            la = tt[ia:ib] - ta; f = nota(m)
            s = (np.sin(2 * np.pi * f * la) + 0.25 * np.sin(2 * np.pi * 3 * f * la)) * np.exp(-la * 3.2) * np.minimum(1, la / 0.005) * 0.06
            pan = 0.5 + 0.3 * math.sin(a)
            out[ia:ib, 0] += s * (1 - pan) * 1.6; out[ia:ib, 1] += s * pan * 1.6
    fade = np.minimum(1, np.minimum(tt / 1.0, (dur - tt) / 2.0))[:, None]
    out = np.tanh(out * fade * 1.4) * 0.6
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


def gerar(c):
    total = sum(d for _, d in CENAS); N = int(total * FPS)
    import unicodedata
    nome = 'retrospectiva_' + unicodedata.normalize('NFKD', c['nome'].lower()).encode('ascii', 'ignore').decode().replace(' ', '_')
    trilha(OUTR + nome + '_trilha.wav', total)
    v = OUTR + nome + '_v.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', v], stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(np.array(quadro(c, k / FPS).convert('RGB')).tobytes())
    p.stdin.close(); p.wait()
    # efeitos: entrada de cada tela + "ding" no ranking
    sfx = []; acc = 0
    for i, (fn, du) in enumerate(CENAS):
        if i: sfx.append(('whoosh', acc - 0.15, -20))
        if fn is c_ranking: sfx.append(('ding', acc + 1.1, -14))
        if fn is c_meses: sfx += [('tique', acc + 0.7 + j * 0.16, -24) for j in c['meses']]
        acc += du
    ins = ['-i', OUTR + nome + '_trilha.wav']; flt = []
    for k, (kind, t, vol) in enumerate(sfx, start=2):
        ins += ['-i', '/home/user/edita-ai/v1/%s.wav' % kind]
        ms_ = int(max(0, t) * 1000)
        flt.append('[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=%ddB,adelay=%d|%d[s%d]' % (k, vol, ms_, ms_, k))
    mix = '[1:a]' + ''.join('[s%d]' % k for k in range(2, 2 + len(sfx))) + 'amix=inputs=%d:normalize=0:duration=first[a]' % (1 + len(sfx))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v] + ins + ['-filter_complex', ';'.join(flt + [mix]), '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUTR + nome + '.mp4'], check=True)
    os.remove(v)
    return OUTR + nome + '.mp4'


if __name__ == '__main__':
    if os.environ.get('PREVIA'):
        c = CLIENTES[0]; acc = 0; ims = []
        for fn, du in CENAS:
            ims.append(quadro(c, acc + du - 0.2).convert('RGB').resize((270, 480))); acc += du
        g = Image.new('RGB', (270 * 4, 480 * 2))
        for i, x in enumerate(ims): g.paste(x, ((i % 4) * 270, (i // 4) * 480))
        g.save(OUTR + 'previa.jpg', quality=90)
    else:
        so = os.environ.get('SO')
        for c in CLIENTES:
            if not so or c['nome'] == so: print(gerar(c))
