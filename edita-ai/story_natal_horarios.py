import sys, math
sys.argv = ['x']
exec(open('/home/user/edita-ai/scripts/stories.py').read())
OUT = '/home/user/edita-ai/stories/'
LOGO = Image.open('/home/user/edita-ai/logos/dourado_simbolo.png').convert('RGBA')


def story():
    base = Image.new('RGBA', (W, H), FUNDO + (255,)); d0 = ImageDraw.Draw(base)
    d0.rounded_rectangle((48, 48, W - 48, H - 48), 36, outline=DCLARO + (255,), width=2)
    lg = LOGO.resize((240, int(240 * LOGO.height / LOGO.width)), Image.LANCZOS)
    base.alpha_composite(lg, (W // 2 - lg.width // 2, 1560))
    d0.text((W / 2, 1700), '@materencelash', font=ms(600, 28), fill=SUAVE, anchor='mm')
    arv = emoji('🎄', 64)

    def topo(d, l):
        d.text((W / 2, 330), esp_('HORÁRIOS DISPONÍVEIS'), font=ms(700, 30), fill=DOURADO, anchor='mm')
        d.text((W / 2, 440), 'Semana', font=pf(700, s=100), fill=MARROM, anchor='mm')
        f = pf(700, True, 110); w = d.textlength('do Natal', font=f); x = W / 2 - (w + 84) / 2
        d.text((x, 565), 'do Natal', font=f, fill=DOURADO, anchor='lm')
        l.alpha_composite(arv, (int(x + w + 20), 565 - arv.height // 2))
    T = layer(topo)

    dias = [('SEG', '21', '10h'), ('TER', '22', None), ('QUA', '23', '13h')]
    CW, CH, GAP = 270, 330, 35
    X0 = (W - (3 * CW + 2 * GAP)) // 2; Y = 720
    cards, carimbos = [], []
    for k, (dw, dn, hora) in enumerate(dias):
        x = X0 + k * (CW + GAP)
        def card(d, l, x=x, dw=dw, dn=dn, hora=hora):
            cheio = hora is None
            sombra_card(l, (x, Y, x + CW, Y + CH), r=28, fill=((246, 240, 235, 255) if cheio else BR + (255,)))
            d = ImageDraw.Draw(l); top = DCLARO if not cheio else BEGE
            d.rounded_rectangle((x, Y, x + CW, Y + 66), 28, fill=top + (255,))
            d.rectangle((x, Y + 34, x + CW, Y + 66), fill=top + (255,))
            d.text((x + CW / 2, Y + 35), dw, font=ms(700, 30), fill=MARROM if not cheio else SUAVE, anchor='mm')
            d.text((x + CW / 2, Y + 145), dn, font=pf(700, s=96), fill=MARROM if not cheio else (190, 170, 158), anchor='mm')
            if not cheio:
                d.rounded_rectangle((x + 50, Y + 225, x + CW - 50, Y + 295), 35, fill=DOURADO + (255,))
                d.text((x + CW / 2, Y + 260), hora, font=ms(700, 40), fill=BR, anchor='mm')
        cards.append(layer(card))
        if hora is None:
            def car(d, l, x=x):
                st = Image.new('RGBA', (232, 84), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
                ds.rounded_rectangle((6, 6, 226, 78), 9, outline=(178, 84, 60, 235), width=6)
                ds.text((116, 43), 'ESGOTADO', font=ms(800, 36), fill=(178, 84, 60, 235), anchor='mm')
                st = st.rotate(8, expand=True, resample=Image.BICUBIC)
                l.alpha_composite(st, (int(x + CW / 2 - st.width / 2), int(Y + 255 - st.height / 2)))
            carimbos.append((layer(car), (x + CW / 2, Y + 255)))

    sub = layer(lambda d, l: d.text((W / 2, 1150), 'Só restam 2 horários!', font=pf(700, True, 70), fill=MARROM, anchor='mm'))
    cta = layer(lambda d, l: (d.text((W / 2, 1300), 'Bora já chamar no WhatsApp', font=ms(600, 40), fill=SUAVE, anchor='mm'),
                              d.text((W / 2, 1360), 'pra não ficar sem horário', font=ms(600, 40), fill=SUAVE, anchor='mm')))

    def fr(t):
        im = base.copy(); p = ease(t / 0.5); put(im, T, p, dy=-20 * (1 - p))
        for k, c in enumerate(cards):
            p = ease((t - 0.7 - k * 0.18) / 0.4); put(im, c, p, dy=40 * (1 - p))
        for c, ctr in carimbos:
            u = (t - 1.7) / 0.18
            if u > 0:
                sc = 1.6 - 0.65 * min(u, 1) if u < 1 else 0.95 + 0.05 * min((u - 1) * 0.18 / 0.08, 1)
                put(im, c, min(1, u * 1.5), sc=sc, center=ctr)
        # leve "pulsar" nos horários livres
        p = ease((t - 2.4) / 0.4); put(im, sub, p, sc=0.85 + 0.15 * p, center=(W / 2, 1150))
        p = ease((t - 3.1) / 0.4); put(im, cta, p, dy=25 * (1 - p))
        return im
    encode('story_natal_horarios', fr, 7 * FPS, sfx=[('whoosh', 0.2), ('pop', 0.7), ('pop', 1.06), ('impacto', 1.7), ('ding', 2.4)])


def esp_(t): return ' '.join(t)

story()
im = None
