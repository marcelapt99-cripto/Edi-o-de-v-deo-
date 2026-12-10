"""Cartão de brinde HORIZONTAL: A6 deitado (14,8 x 10,5 cm) a 300 dpi + A4 deitada com 4 cartões."""
import sys; sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
W, H = 1748, 1240
im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)
d.rounded_rectangle((45, 45, W - 45, H - 45), 36, outline=DCLARO, width=4)
d.rounded_rectangle((66, 66, W - 66, H - 66), 26, outline=DCLARO, width=1)
LX = 470   # centro da coluna esquerda
olho(d, LX, 250, 75, 1.0, w=6)
d.text((LX, 370), 'B O A S   F E S T A S', font=ms(700, 32), fill=DOURADO, anchor='mm')
d.text((LX, 530), 'Um novo ano pede', font=pf(700, s=74), fill=MARROM, anchor='mm')
d.text((LX, 650), 'um novo olhar', font=pf(700, True, 98), fill=DOURADO, anchor='mm')
d.text((LX, 920), 'Com carinho,', font=pf(500, True, 40), fill=MARROM, anchor='mm')
d.text((LX, 975), 'Marcela Pilegi Terence', font=pf(600, True, 44), fill=MARROM, anchor='mm')
d.text((LX, 1040), '@materencelash', font=ms(600, 28), fill=SUAVE, anchor='mm')
d.line((880, 200, 880, 1040), fill=DCLARO, width=2)       # divisória
RX = 940; f = ms(500, 38); y = 255
corpo = ['Obrigada por confiar o seu olhar', 'a mim em 2026! Cada atendimento,', 'cada conversa e cada risada',
         'deixaram o meu ano muito', 'mais lindo.', '', 'Esse mimo é pra você guardar', 'os óculos, adoçar as festas e',
         'enxergar 2027 com outros olhos.']
for t in corpo:
    if t: d.text((RX, y), t, font=f, fill=MARROM, anchor='lm')
    y += 60 if t else 36
# vale discreto: só uma linha fina e um texto pequeno
d.line((RX, 875, RX + 160, 875), fill=DOURADO, width=2)
d.text((RX, 930), 'Seu presente: 10% OFF no seu', font=ms(600, 32), fill=DOURADO, anchor='lm')
d.text((RX, 977), 'primeiro agendamento de janeiro.', font=ms(600, 32), fill=DOURADO, anchor='lm')
d.text((RX, 1035), 'Válido até 31/01/2027.', font=ms(500, 28), fill=SUAVE, anchor='lm')
im.save('/home/user/edita-ai/posts/cartao_brinde_horizontal.png', dpi=(300, 300))
A4 = Image.new('RGB', (3508, 2480), (255, 255, 255))
ox, oy = (3508 - 2 * W) // 2, 0
for i in range(2):
    for j in range(2): A4.paste(im, (ox + i * W, oy + j * H))
dd = ImageDraw.Draw(A4)
for x in (ox, ox + W, ox + 2 * W - 1): dd.line((x, 0, x, 2 * H), fill=(200, 200, 200), width=1)
for y in (0, H, 2 * H - 1): dd.line((0, y, 3508, y), fill=(200, 200, 200), width=1)
A4.save('/home/user/edita-ai/posts/cartao_brinde_horizontal_A4.pdf', resolution=300)
