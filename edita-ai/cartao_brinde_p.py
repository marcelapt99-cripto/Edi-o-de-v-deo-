"""Cartão de brinde horizontal 10 x 7 cm (300 dpi) + A4 com 8 cartões."""
import sys; sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
W, H = 1181, 827
im = Image.new('RGB', (W, H), FUNDO); d = ImageDraw.Draw(im)
d.rounded_rectangle((30, 30, W - 30, H - 30), 26, outline=DCLARO, width=3)
d.rounded_rectangle((45, 45, W - 45, H - 45), 18, outline=DCLARO, width=1)
LX = 300
olho(d, LX, 150, 50, 1.0, w=4)
d.text((LX, 228), 'B O A S   F E S T A S', font=ms(700, 24), fill=DOURADO, anchor='mm')
d.text((LX, 330), 'Um novo ano pede', font=pf(700, s=50), fill=MARROM, anchor='mm')
d.text((LX, 412), 'um novo olhar', font=pf(700, True, 66), fill=DOURADO, anchor='mm')
d.text((LX, 600), 'Com carinho,', font=pf(500, True, 32), fill=MARROM, anchor='mm')
d.text((LX, 645), 'Marcela Pilegi Terence', font=pf(600, True, 34), fill=MARROM, anchor='mm')
d.text((LX, 700), '@materencelash', font=ms(600, 24), fill=SUAVE, anchor='mm')
d.line((568, 120, 568, 710), fill=DCLARO, width=2)
RX = 605; f = ms(500, 29); y = 150
corpo = ['Obrigada por confiar o seu', 'olhar a mim em 2026! Cada', 'atendimento, cada conversa', 'e cada risada deixaram o meu',
         'ano muito mais lindo.', '', 'Esse mimo é pra você guardar', 'os óculos, adoçar as festas e', 'enxergar 2027 com outros olhos.']
for t in corpo:
    if t: d.text((RX, y), t, font=f, fill=MARROM, anchor='lm')
    y += 42 if t else 22
d.line((RX, 578, RX + 110, 578), fill=DOURADO, width=2)
d.text((RX, 618), 'Seu presente: 10% OFF no seu', font=ms(600, 26), fill=DOURADO, anchor='lm')
d.text((RX, 656), 'primeiro agendamento de janeiro.', font=ms(600, 26), fill=DOURADO, anchor='lm')
d.text((RX, 700), 'Válido até 31/01/2027.', font=ms(500, 24), fill=SUAVE, anchor='lm')
im.save('/home/user/edita-ai/posts/cartao_brinde_10x7.png', dpi=(300, 300))
A4 = Image.new('RGB', (2480, 3508), (255, 255, 255))
ox, oy = (2480 - 2 * W) // 2, (3508 - 4 * H) // 2
for i in range(2):
    for j in range(4): A4.paste(im, (ox + i * W, oy + j * H))
dd = ImageDraw.Draw(A4)
for x in (ox, ox + W, ox + 2 * W): dd.line((x, 0, x, 3508), fill=(200, 200, 200), width=1)
for j in range(5): dd.line((0, oy + j * H, 2480, oy + j * H), fill=(200, 200, 200), width=1)
A4.save('/home/user/edita-ai/posts/cartao_brinde_10x7_A4.pdf', resolution=300)
print(max(d.textlength(t, font=f) for t in corpo) + RX, W)
