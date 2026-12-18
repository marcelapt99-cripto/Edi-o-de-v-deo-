"""Arte para grupo de WhatsApp (público que não conhece o trabalho): vaga segunda 10h."""
import sys; sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
OUTP = '/home/user/edita-ai/posts/'
WA, HA = 1080, 1350
im = Image.new('RGBA', (WA, HA), FUNDO + (255,))
# foto de trabalho (extensão de cílios) no topo
ph = Image.open('/home/user/edita-ai/trabalhos/cilios_01.jpg').convert('RGB')
# foto da cliente girada para os olhos ficarem retos, recortada nos olhos (cor original)
ph = ph.rotate(-61, center=(780, 380), resample=Image.BICUBIC)
PH = 640; cw = 690; ch = int(cw * PH / WA)
ph = ph.crop((770 - cw // 2, 425 - ch // 2, 770 + cw // 2, 425 + ch // 2)).resize((WA, PH), Image.LANCZOS).convert('RGBA')
im.alpha_composite(ph, (0, 0))
# transição suave para o painel
g = Image.new('RGBA', (WA, 120), FUNDO + (0,)); a = np.linspace(0, 255, 120).astype(np.uint8)
g.putalpha(Image.fromarray(np.repeat(a[:, None], WA, 1)))
im.alpha_composite(g, (0, PH - 120))
d = ImageDraw.Draw(im)
# selo "vagou"
sb = (WA // 2 - 230, PH - 60, WA // 2 + 230, PH + 30)
sh = Image.new('RGBA', (WA, HA), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((sb[0], sb[1] + 8, sb[2], sb[3] + 8), 45, fill=(60, 35, 20, 60))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12))); d = ImageDraw.Draw(im)
d.rounded_rectangle(sb, 45, fill=DOURADO)
d.text((WA / 2, (sb[1] + sb[3]) / 2), 'VAGOU UM HORÁRIO!', font=ms(800, 36), fill=BR, anchor='mm')
d.text((WA / 2, 770), 'Segunda-feira', font=pf(700, s=78), fill=MARROM, anchor='mm')
d.text((WA / 2, 870), 'às 10h', font=pf(700, True, 92), fill=DOURADO, anchor='mm')
d.line((WA / 2 - 120, 945, WA / 2 + 120, 945), fill=DCLARO, width=3)
d.text((WA / 2, 1000), 'Extensão de cílios · Lash lifting', font=ms(600, 34), fill=SUAVE, anchor='mm')
d.text((WA / 2, 1050), 'Sobrancelhas · Brow lamination', font=ms(600, 34), fill=SUAVE, anchor='mm')
lg = Image.open('/home/user/edita-ai/logos/dourado_horizontal_2linhas.png').convert('RGBA')
lw = 620; lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
im.alpha_composite(lg, (WA // 2 - lw // 2, 1130))
d.text((WA / 2, 1275), '@materencelash', font=ms(600, 30), fill=SUAVE, anchor='mm')
im.convert('RGB').save(OUTP + 'arte_vaga_condominio.jpg', quality=94)
