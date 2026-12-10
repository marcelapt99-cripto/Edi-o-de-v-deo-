"""Cartão de brinde de fim de ano: A6 (10,5 x 14,8 cm) a 300 dpi + folha A4 com 4 cartões."""
import sys; sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
W, H = 1240, 1748
im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)
d.rounded_rectangle((50, 50, W - 50, H - 50), 40, outline=DCLARO, width=4)
d.rounded_rectangle((72, 72, W - 72, H - 72), 30, outline=DCLARO, width=1)
def c(y, t, f, cor): d.text((W / 2, y), t, font=f, fill=cor, anchor='mm')
olho(d, W / 2, 175, 80, 1.0, w=6)
c(300, 'B O A S   F E S T A S', ms(700, 34), DOURADO)
c(420, 'Um novo ano pede', pf(700, s=92), MARROM)
c(530, 'um novo olhar', pf(700, True, 108), DOURADO)
d.line((470, 620, 770, 620), fill=DCLARO, width=3)
corpo = ['Queriiida, obrigada por confiar',
         'o seu olhar a mim em 2026!',
         'Cada atendimento, cada conversa',
         'e cada risada deixaram o meu ano',
         'muito mais lindo.',
         '',
         'Esse mimo é pra você guardar os óculos,',
         'adoçar as festas e enxergar 2027',
         'com outros olhos.']
f = ms(500, 40); y = 690
for t in corpo:
    if t: c(y, t, f, MARROM)
    y += 58 if t else 30
# vale-desconto com borda tracejada
bx0, by0, bx1, by1 = 170, 1250, W - 170, 1500
d.rounded_rectangle((bx0, by0, bx1, by1), 28, fill=BR)
def dash(p0, p1, n=8, g=8):
    (x0, y0), (x1, y1) = p0, p1; L = math.hypot(x1 - x0, y1 - y0); k = 0
    while k < L:
        a = k / L; b = min(k + n, L) / L
        d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=DOURADO, width=3); k += n + g
r = 28
dash((bx0 + r, by0), (bx1 - r, by0), 16, 10); dash((bx0 + r, by1), (bx1 - r, by1), 16, 10)
dash((bx0, by0 + r), (bx0, by1 - r), 16, 10); dash((bx1, by0 + r), (bx1, by1 - r), 16, 10)
for (cx, cy, a0) in ((bx0 + r, by0 + r, 180), (bx1 - r, by0 + r, 270), (bx1 - r, by1 - r, 0), (bx0 + r, by1 - r, 90)):
    d.arc((cx - r, cy - r, cx + r, cy + r), a0, a0 + 90, fill=DOURADO, width=3)
c(by0 + 55, 'S E U   P R E S E N T E', ms(700, 28), DOURADO)
c(by0 + 125, '10% OFF', pf(800, s=96), MARROM)
c(by0 + 200, 'no seu primeiro agendamento de janeiro', ms(500, 32), SUAVE)
c(1590, 'Com carinho, Marcela Pilegi Terence', pf(500, True, 42), MARROM)
c(1650, '@materencelash', ms(600, 30), SUAVE)
im.save('/home/user/edita-ai/posts/cartao_brinde.png', dpi=(300, 300))
# folha A4 com 4 cartões (corte nas linhas)
A4 = Image.new('RGB', (2480, 3508), (255, 255, 255))
for i in range(2):
    for j in range(2): A4.paste(im, (i * W, j * H))
dd = ImageDraw.Draw(A4)
for x in (0, W, 2 * W - 1): dd.line((x, 0, x, 2 * H), fill=(200, 200, 200), width=1)
for y in (0, H, 2 * H - 1): dd.line((0, y, 2 * W, y), fill=(200, 200, 200), width=1)
A4.save('/home/user/edita-ai/posts/cartao_brinde_A4.pdf', resolution=300)
