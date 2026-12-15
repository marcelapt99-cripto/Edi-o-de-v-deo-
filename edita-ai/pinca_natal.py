"""Reels: pinça dourada com gorrinho de Mamãe Noel fechando até 'isso aqui', sobre a foto do estúdio, com neve."""
import sys, random; sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
G = '/home/user/edita-ai/grinch/'
VERM, VERM_E = (190, 40, 45), (140, 25, 32)

bg = Image.open(G + 'estudio.jpg').convert('RGB')
s = max(W / bg.width, H / bg.height); bg = bg.resize((int(bg.width * s + 1), int(bg.height * s + 1)), Image.LANCZOS)
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
bg = bg.filter(ImageFilter.GaussianBlur(3)).convert('RGBA')               # fundo levemente desfocado
veu = Image.new('RGBA', (W, H), (60, 35, 20, 0)); dv = ImageDraw.Draw(veu)
for i in range(H):                                                          # escurece de leve as bordas de cima/baixo
    a = int(70 * (abs(i - H * 0.55) / (H * 0.55)) ** 1.6); dv.line((0, i, W, i), fill=(45, 28, 18, a))
bg.alpha_composite(veu)

SS = 2                                                                      # supersample p/ bordas lisas
PW, PH = 700, 1250
JX, JY = PW // 2, 300                                                       # junta (em cima), pontas embaixo
L = 820

def braco(d, ang, lado):
    """Um braço da pinça: da junta até a ponta, afinando. ang = abertura (graus) a partir da vertical."""
    a = math.radians(ang * lado)
    dx, dy = math.sin(a), math.cos(a)                                       # direção para baixo
    nx, ny = dy, -dx                                                        # normal
    pts_e, pts_d = [], []
    for k in range(41):
        u = k / 40; w0 = 44 * (1 - u) + 11 * u
        bow = 22 * math.sin(math.pi * u) * lado                             # leve curva para fora
        cx = JX + dx * L * u + nx * bow * 0.0 + (bow if lado else 0) * 0 ; cy = JY + dy * L * u
        cx += lado * 18 * math.sin(math.pi * u)
        pts_e.append(((cx - nx * w0) * SS, (cy - ny * w0) * SS)); pts_d.append(((cx + nx * w0) * SS, (cy + ny * w0) * SS))
    poly = pts_e + pts_d[::-1]
    d.polygon(poly, fill=(170, 112, 40, 255))                               # borda escura
    inner = [((x - JX * SS) * 0.92 + JX * SS, y) for x, y in poly]
    d.polygon(poly, fill=DOURADO + (255,))
    # brilho central
    mid = [((pts_e[k][0] + pts_d[k][0]) / 2 - nx * 6 * SS, (pts_e[k][1] + pts_d[k][1]) / 2 - ny * 6 * SS) for k in range(2, 38)]
    d.line(mid, fill=DCLARO + (255,), width=9 * SS, joint='curve')
    d.line(pts_e[1:39], fill=(150, 98, 35, 255), width=2 * SS)
    return pts_e[-1], pts_d[-1]

def gorro(d):
    """Gorrinho de Mamãe Noel sobre a junta."""
    bx0, bx1, by = JX - 95, JX + 95, JY - 20
    cone = [(bx0 + 10, by), (bx1 - 10, by), (JX + 70, by - 150), (JX + 150, by - 205), (JX + 40, by - 185), (JX - 60, by - 120)]
    d.polygon([(x * SS, y * SS) for x, y in cone], fill=VERM + (255,))
    d.line([(x * SS, y * SS) for x, y in [(JX - 20, by - 10), (JX + 30, by - 150), (JX + 130, by - 200)]], fill=VERM_E + (255,), width=10 * SS, joint='curve')
    d.ellipse(((JX + 125) * SS, (by - 240) * SS, (JX + 190) * SS, (by - 175) * SS), fill=(250, 248, 245, 255))
    d.rounded_rectangle(((bx0 - 15) * SS, (by - 30) * SS, (bx1 + 15) * SS, (by + 30) * SS), 30 * SS, fill=(250, 248, 245, 255))
    for k in range(9):                                                      # textura do pelinho
        x = bx0 + 5 + k * 22; d.ellipse(((x - 13) * SS, (by - 34) * SS, (x + 13) * SS, (by - 10) * SS), fill=(255, 255, 255, 255))

def pinca(abertura):
    im = Image.new('RGBA', (PW * SS, PH * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    te = braco(d, abertura, -1); td = braco(d, abertura, 1)
    d.ellipse(((JX - 34) * SS, (JY - 34) * SS, (JX + 34) * SS, (JY + 34) * SS), fill=DOURADO + (255,))
    gorro(d)
    im = im.resize((PW, PH), Image.LANCZOS)
    tips = ((te[0][0] + te[1][0]) / 2 / SS if False else None)
    return im

def ponta_x(abertura, lado):
    a = math.radians(abertura * lado); return JX + math.sin(a) * L + lado * 0, JY + math.cos(a) * L

OX, OY = (W - PW) // 2 + 40, 470                                            # posição da pinça na tela
ROT = -12
def sombra(im):
    a = im.getchannel('A').point(lambda v: int(v * 0.45)); s_ = Image.new('RGBA', im.size, (40, 25, 15, 255)); s_.putalpha(a)
    return s_.filter(ImageFilter.GaussianBlur(14))

random.seed(7)
neve = [(random.uniform(0, W), random.uniform(-H, H), random.uniform(3, 9), random.uniform(60, 160), random.uniform(0, 6.28)) for _ in range(110)]

f1, f2, f3 = pf(700, s=66), pf(700, True, 76), pf(600, s=50)
def texto_topo(d, l):
    def linha(y, partes):
        tw = sum(d.textlength(t, font=f) for t, f, c in partes); x = (W - tw) / 2
        for t, f, c in partes: d.text((x, y), t, font=f, fill=c, anchor='lm'); x += d.textlength(t, font=f)
    sombra_card(l, (110, 170, 970, 400), r=34, fill=FUNDO + (238,))
    d = ImageDraw.Draw(l)
    linha(250, [('Você tá a ', f1, MARROM), ('isso aqui', f2, DOURADO)])
    linha(335, [('pra perder o horário do Natal', f3, MARROM)])
TOPO = layer(texto_topo)

def estrela(d, x, y, r, a):
    pts = []
    for k in range(8):
        rr = r if k % 2 == 0 else r * 0.28; ang = math.pi / 4 * k - math.pi / 2
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    d.polygon(pts, fill=(255, 245, 220, int(255 * a)))

def fr(t):
    im = bg.copy()
    p = ease((t - 0.9) / 0.9); ab = 9.5 - 7.9 * p + 0.6 * math.sin(min(max((t - 1.8) / 0.25, 0), 1) * math.pi) * (t > 1.8)
    pc = pinca(ab).rotate(ROT, resample=Image.BICUBIC, center=(JX, JY), expand=False)
    ent = ease(t / 0.6)
    oy = OY + 260 * (1 - ent)
    sh = sombra(pc); im.alpha_composite(sh, (OX + 22, int(oy) + 18)); im.alpha_composite(pc, (OX, int(oy)))
    d = ImageDraw.Draw(im)
    # pontas (após rotação) para marcar o "isso aqui"
    r = math.radians(-ROT)
    def rot(x, y): return (JX + (x - JX) * math.cos(r) - (y - JY) * math.sin(r), JY + (x - JX) * math.sin(r) + (y - JY) * math.cos(r))
    tx, ty = rot(JX, JY + L); gx, gy = OX + tx, oy + ty
    if t > 2.0:
        a = ease((t - 2.0) / 0.3)
        estrela(d, gx + 46, gy - 10, 34 * a, a); estrela(d, gx - 40, gy + 26, 18 * a, a)
        put(im, layer(lambda dd, l: dd.text((gx + 110, gy + 60), 'isso aqui', font=pf(700, True, 56), fill=BR, anchor='lm',
                                             stroke_width=0)), a)
        sh2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh2).text((gx + 110, gy + 63), 'isso aqui', font=pf(700, True, 56), fill=(40, 25, 15, int(200 * a)), anchor='lm')
        im.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(5)))
        ImageDraw.Draw(im).text((gx + 110, gy + 60), 'isso aqui', font=pf(700, True, 56), fill=(255, 250, 240, int(255 * a)), anchor='lm')
        ImageDraw.Draw(im).line((gx + 18, gy + 20, gx + 98, gy + 56), fill=(255, 250, 240, int(255 * a)), width=4)
    put(im, TOPO, ease((t - 0.2) / 0.45), dy=-25 * (1 - ease((t - 0.2) / 0.45)))
    # neve
    sn = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sn)
    for x0, y0, rr, v, ph in neve:
        y = (y0 + v * t) % (H + 40) - 20; x = x0 + 18 * math.sin(t * 1.3 + ph)
        ds.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(255, 255, 255, 210))
    im.alpha_composite(sn.filter(ImageFilter.GaussianBlur(1.2)))
    return im

OUT = '/home/user/edita-ai/grinch/'
encode('pinca_natal', fr, 6 * FPS, sfx=[('whoosh', 0.1), ('tique', 1.75), ('ding', 2.0), ('pop', 0.3)])
