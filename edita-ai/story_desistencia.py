import sys, math
sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
OUT = '/home/user/edita-ai/stories/'
LOGO = Image.open('/home/user/edita-ai/logos/dourado_simbolo.png').convert('RGBA')
def esp_(t): return ' '.join(t)


def story():
    base = Image.new('RGBA', (W, H), FUNDO + (255,)); d0 = ImageDraw.Draw(base)
    d0.rounded_rectangle((48, 48, W - 48, H - 48), 36, outline=DCLARO + (255,), width=2)
    lg = LOGO.resize((240, int(240 * LOGO.height / LOGO.width)), Image.LANCZOS)
    base.alpha_composite(lg, (W // 2 - lg.width // 2, 1560))
    d0.text((W / 2, 1700), '@materencelash', font=ms(600, 28), fill=SUAVE, anchor='mm')

    tag = layer(lambda d, l: d.text((W / 2, 340), esp_('VAGA DE ÚLTIMA HORA'), font=ms(700, 30), fill=DOURADO, anchor='mm'))
    t1 = layer(lambda d, l: d.text((W / 2, 460), 'Rolou uma', font=pf(700, s=100), fill=MARROM, anchor='mm'))
    t2 = layer(lambda d, l: d.text((W / 2, 585), 'desistência!', font=pf(700, True, 120), fill=DOURADO, anchor='mm'))

    CW, CH, X, Y = 560, 420, (W - 560) // 2, 720
    def card(d, l):
        sombra_card(l, (X, Y, X + CW, Y + CH), r=34)
        d = ImageDraw.Draw(l)
        d.rounded_rectangle((X, Y, X + CW, Y + 80), 34, fill=DCLARO + (255,))
        d.rectangle((X, Y + 40, X + CW, Y + 80), fill=DCLARO + (255,))
        d.text((X + CW / 2, Y + 42), 'HORÁRIO LIVRE', font=ms(700, 34), fill=MARROM, anchor='mm')
        d.text((X + CW / 2, Y + 180), 'Hoje', font=pf(700, True, 120), fill=MARROM, anchor='mm')
    C = layer(card)
    hora = layer(lambda d, l: (d.rounded_rectangle((X + 140, Y + 285, X + CW - 140, Y + 375), 45, fill=DOURADO + (255,)),
                               d.text((W / 2, Y + 330), '14h', font=ms(800, 54), fill=BR, anchor='mm')))
    sub = layer(lambda d, l: d.text((W / 2, 1270), 'Quem chamar primeiro, leva!', font=pf(700, True, 66), fill=MARROM, anchor='mm'))
    cta = layer(lambda d, l: d.text((W / 2, 1380), 'Me chama no WhatsApp', font=ms(600, 42), fill=SUAVE, anchor='mm'))

    def fr(t):
        im = base.copy()
        p = ease(t / 0.4); put(im, tag, p, dy=-15 * (1 - p))
        p = ease((t - 0.25) / 0.4); put(im, t1, p, dy=30 * (1 - p))
        p = ease((t - 0.55) / 0.45); put(im, t2, p, sc=0.8 + 0.2 * p + 0.06 * math.sin(math.pi * p), center=(W / 2, 585))
        p = ease((t - 1.1) / 0.45); put(im, C, p, dy=50 * (1 - p))
        if t > 1.7:  # horário "pulsando"
            u = t - 1.7; sc = (0.6 + 0.4 * ease(u / 0.3)) * (1 + 0.04 * math.sin(max(0, u - 0.3) * 5))
            put(im, hora, min(1, u / 0.2), sc=sc, center=(W / 2, Y + 330))
        p = ease((t - 2.4) / 0.4); put(im, sub, p, dy=25 * (1 - p))
        p = ease((t - 3.0) / 0.4); put(im, cta, p, dy=20 * (1 - p))
        return im
    encode('story_desistencia_17dez', fr, 6 * FPS, sfx=[('whoosh', 0.2), ('impacto', 0.55), ('pop', 1.1), ('ding', 1.7), ('pop', 2.4)])

story()
