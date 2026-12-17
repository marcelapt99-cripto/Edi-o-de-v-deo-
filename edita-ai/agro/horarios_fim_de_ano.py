"""Artes de horário de fim de ano - Agropecuária Dois Irmãos.
Gera 4 PNGs (Natal/Ano Novo x feed 1080x1350 / story 1080x1920) via HTML + Playwright.
Uso: python3 horarios_fim_de_ano.py
"""
import math
import random
from pathlib import Path

import json
import subprocess

AQUI = Path(__file__).resolve().parent
OUT = AQUI / 'artes'
OUT.mkdir(exist_ok=True)
FONT = (AQUI / 'fonts' / 'Montserrat-var.woff2').as_uri()

VERDE = '#8CC152'      # verde da marca
VERDE_ESC = '#2E6B26'  # fundo
VERDE_ESC2 = '#1C4A18'
NAVY = '#1E2A78'
VERMELHO = '#D32F2F'
DOURADO = '#F2C14E'

ZAP_SVG = ('<svg viewBox="0 0 32 32" width="{s}" height="{s}"><circle cx="16" cy="16" r="16" fill="#25D366"/>'
           '<path fill="#fff" d="M16 6.5a9.4 9.4 0 0 0-8.1 14.2L6.6 25.5l4.9-1.3A9.4 9.4 0 1 0 16 6.5zm0 17.2a7.8 7.8 0 0 1-4-1.1l-.3-.2-2.9.8.8-2.8-.2-.3a7.8 7.8 0 1 1 6.6 3.6zm4.3-5.8c-.2-.1-1.4-.7-1.6-.8s-.4-.1-.5.1-.6.8-.7.9-.3.2-.5.1a6.4 6.4 0 0 1-3.2-2.8c-.2-.4.2-.4.7-1.3a.4.4 0 0 0 0-.4l-.7-1.7c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 4.9 4.9 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>')


def flocos(w, h, n, seed, cor='#ffffff', estrela=False):
    """Flocos de neve (Natal) ou brilhos (Ano Novo) espalhados."""
    r = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h)
        s = r.uniform(14, 40)
        op = r.uniform(0.18, 0.5)
        if estrela:
            p = f'M0,-{s} L{s*.22},-{s*.22} L{s},0 L{s*.22},{s*.22} L0,{s} L-{s*.22},{s*.22} L-{s},0 L-{s*.22},-{s*.22} Z'
            out.append(f'<path d="{p}" transform="translate({x:.0f},{y:.0f})" fill="{cor}" opacity="{op:.2f}"/>')
        else:
            g = []
            for k in range(6):
                a = k * 60
                g.append(f'<line x1="0" y1="0" x2="0" y2="-{s:.0f}" transform="rotate({a})"/>'
                         f'<line x1="0" y1="-{s*.55:.0f}" x2="{s*.25:.0f}" y2="-{s*.8:.0f}" transform="rotate({a})"/>'
                         f'<line x1="0" y1="-{s*.55:.0f}" x2="-{s*.25:.0f}" y2="-{s*.8:.0f}" transform="rotate({a})"/>')
            out.append(f'<g transform="translate({x:.0f},{y:.0f})" stroke="{cor}" stroke-width="{max(2, s/9):.1f}" '
                       f'stroke-linecap="round" opacity="{op:.2f}">{"".join(g)}</g>')
    return f'<svg class="bg" width="{w}" height="{h}">{"".join(out)}</svg>'


def guirlanda(w):
    """Guirlanda com bolas de Natal penduradas no topo."""
    cores = [VERMELHO, DOURADO, VERDE, '#ffffff', VERMELHO, DOURADO, VERDE, VERMELHO, DOURADO]
    pts = []
    for i in range(0, w + 1, 20):
        pts.append(f'{i},{40 + 26 * math.sin(i / w * math.pi * 4):.1f}')
    linha = f'<polyline points="{" ".join(pts)}" fill="none" stroke="#0F3010" stroke-width="22" stroke-linecap="round"/>' \
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#3E8A34" stroke-width="10" stroke-dasharray="6 10" stroke-linecap="round"/>'
    bolas = []
    n = len(cores)
    for k, c in enumerate(cores):
        if k == n // 2:  # deixa o centro livre para o Papai Noel
            continue
        x = (k + 0.5) * w / n
        y0 = 40 + 26 * math.sin(x / w * math.pi * 4)
        fio = 40 + (k % 3) * 34
        y = y0 + fio
        bolas.append(f'<line x1="{x:.0f}" y1="{y0:.0f}" x2="{x:.0f}" y2="{y-26:.0f}" stroke="{DOURADO}" stroke-width="3"/>'
                     f'<rect x="{x-9:.0f}" y="{y-34:.0f}" width="18" height="12" rx="3" fill="{DOURADO}"/>'
                     f'<circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="{c}"/>'
                     f'<circle cx="{x-9:.0f}" cy="{y-9:.0f}" r="7" fill="#fff" opacity=".55"/>')
    return f'<svg class="guir" width="{w}" height="230">{linha}{"".join(bolas)}</svg>'


def fogos(w, h, seed, n=6):
    """Fogos de artifício dourados e verdes (Ano Novo)."""
    r = random.Random(seed)
    out = []
    cores = [DOURADO, VERDE, '#ffffff', DOURADO, '#FFE08A', VERDE]
    for k in range(n):
        cx = r.choice([r.uniform(90, w * .3), r.uniform(w * .7, w - 90)]) if k < n - 1 else r.uniform(w * .35, w * .65)
        cy = r.uniform(70, min(h * .3, 330))
        R = r.uniform(70, 140)
        c = cores[k % len(cores)]
        raios = []
        m = 16
        for j in range(m):
            a = j / m * 2 * math.pi
            x1, y1 = cx + math.cos(a) * R * .25, cy + math.sin(a) * R * .25
            x2, y2 = cx + math.cos(a) * R, cy + math.sin(a) * R
            raios.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>'
                         f'<circle cx="{x2 + math.cos(a)*14:.0f}" cy="{y2 + math.sin(a)*14:.0f}" r="4" fill="{c}" stroke="none"/>')
        out.append(f'<g stroke="{c}" stroke-width="5" stroke-linecap="round" opacity=".9">{"".join(raios)}</g>')
    return f'<svg class="bg" width="{w}" height="{h}">{"".join(out)}</svg>'


def html(tema, fmt):
    W, H = (1080, 1350) if fmt == 'feed' else (1080, 1920)
    story = fmt == 'story'
    if tema == 'natal':
        titulo, faixa_cor, faixa_txt = 'Horário de', VERMELHO, 'Natal'
        linhas = [('QUI', '24/12', 'Aberto até as <b>13h</b>', 'aberto'),
                  ('SEX a DOM', '25 a 27/12', '<b>Fechado</b>', 'fechado'),
                  ('SEG', '28/12', 'Horário <b>normal</b>', 'normal')]
        deco = flocos(W, H, 38 if story else 30, 7) + guirlanda(W)
        emoji_top = '🎅'
        cantos = ('🎄', '🎁')
        cta = 'Garanta a ração do seu pet<br>antes do feriado! 🐶🐱'
        voto = 'Feliz Natal! ♥️'
        moldura = VERDE
    else:
        titulo, faixa_cor, faixa_txt = 'Horário de', DOURADO, 'Ano Novo'
        linhas = [('QUI', '31/12', 'Aberto até as <b>13h</b>', 'aberto'),
                  ('SEX a DOM', '01 a 03/01', '<b>Fechado</b>', 'fechado'),
                  ('SEG', '04/01', 'Horário <b>normal</b>', 'normal')]
        deco = flocos(W, H, 34 if story else 26, 11, DOURADO, estrela=True) + fogos(W, H, 3)
        emoji_top = '🥂'
        cantos = ('🎆', '✨')
        cta = 'Não deixe faltar ração<br>na virada! 🐶🐱'
        voto = 'Feliz 2027! ♥️'
        moldura = DOURADO

    rows = ''.join(
        f'<div class="row {cls}"><div class="dia"><span class="dw">{dw}</span><span class="dn">{dn}</span></div>'
        f'<div class="txt">{txt}</div></div>' for dw, dn, txt, cls in linhas)

    pad_top = 215 if story else 150
    faixa_txt_cor = '#fff' if tema == 'natal' else '#3A2A00'

    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: M; src: url("{FONT}") format("woff2"); font-weight: 100 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:{W}px; height:{H}px; overflow:hidden; font-family:M, 'Noto Color Emoji', sans-serif; }}
.cv {{ position:relative; width:{W}px; height:{H}px;
  background: radial-gradient(ellipse at 50% 35%, #3B8A31 0%, {VERDE_ESC} 45%, {VERDE_ESC2} 100%); }}
.bg, .guir {{ position:absolute; left:0; top:0; }}
.wrap {{ position:absolute; inset:0; display:flex; flex-direction:column; align-items:center; padding-top:{pad_top}px; padding-bottom:{240 if story else 0}px; }}
.emo {{ font-family:'Noto Color Emoji'; font-size:{150 if story else 112}px; line-height:1; filter: drop-shadow(0 8px 10px rgba(0,0,0,.35)); }}
.t1 {{ color:#fff; font-weight:800; font-size:{66 if story else 52}px; margin-top:{14 if story else 6}px; letter-spacing:.5px;
  text-shadow:0 4px 10px rgba(0,0,0,.3); }}
.faixa {{ position:relative; margin-top:10px; background:{faixa_cor}; color:{faixa_txt_cor}; font-weight:900;
  font-size:{124 if story else 96}px; line-height:1; padding:{14 if story else 10}px 70px {22 if story else 16}px; border-radius:18px;
  box-shadow:0 10px 24px rgba(0,0,0,.35); transform:rotate(-2deg); }}
.faixa:before, .faixa:after {{ content:''; position:absolute; top:22%; width:46px; height:70%; background:{faixa_cor};
  filter:brightness(.75); z-index:-1; }}
.faixa:before {{ left:-30px; clip-path:polygon(0 0,100% 0,100% 100%,0 100%,35% 50%); }}
.faixa:after {{ right:-30px; clip-path:polygon(0 0,100% 0,65% 50%,100% 100%,0 100%); }}
.card {{ position:relative; margin-top:{60 if story else 50}px; width:{900 if story else 880}px; background:#fff; border-radius:34px;
  border:9px solid {moldura}; padding:{22 if story else 14}px 34px; box-shadow:0 18px 40px rgba(0,0,0,.35); }}
.canto {{ position:absolute; font-family:'Noto Color Emoji'; font-size:{96 if story else 80}px; line-height:1; }}
.c1 {{ left:-38px; top:-52px; transform:rotate(-12deg); }}
.c2 {{ right:-34px; bottom:-44px; transform:rotate(10deg); }}
.row {{ display:flex; align-items:center; gap:30px; padding:{24 if story else 16}px 0; }}
.row + .row {{ border-top:3px dashed #D9E8C8; }}
.dia {{ flex:0 0 {270 if story else 260}px; height:{120 if story else 100}px; border-radius:22px; background:{VERDE}; color:#fff;
  display:flex; flex-direction:column; align-items:center; justify-content:center; }}
.fechado .dia {{ background:{VERMELHO}; }}
.dw {{ font-weight:700; font-size:{28 if story else 26}px; letter-spacing:2px; opacity:.95; }}
.dn {{ font-weight:900; font-size:{48 if story else 44}px; line-height:1.05; }}
.txt {{ font-weight:600; font-size:{48 if story else 44}px; color:{NAVY}; line-height:1.15; }}
.txt b {{ font-weight:900; color:#2E7D1E; }}
.fechado .txt b {{ color:{VERMELHO}; }}
.cta {{ margin-top:{56 if story else 44}px; color:#fff; font-weight:800; font-size:{48 if story else 38}px; text-align:center;
  line-height:1.25; text-shadow:0 3px 8px rgba(0,0,0,.35); }}
.voto {{ margin-top:{18 if story else 8}px; color:{DOURADO}; font-weight:800; font-size:{46 if story else 34}px; font-style:italic; }}
.rod {{ {'margin-top:auto;' if story else 'position:absolute; left:0; right:0; bottom:0;'} display:flex; justify-content:center; }}
.pill {{ background:#fff; border-radius:{60 if story else 0}px; {'' if story else 'width:100%;'} padding:{22 if story else 22}px 44px;
  display:flex; align-items:center; justify-content:center; gap:36px; box-shadow:0 -6px 20px rgba(0,0,0,.2); }}
.marca {{ line-height:1; text-align:left; }}
.marca .a {{ color:{NAVY}; font-weight:800; font-size:30px; }}
.marca .d {{ color:{VERDE}; font-weight:900; font-size:40px; }}
.sep {{ width:3px; height:64px; background:#D9E8C8; }}
.contato {{ display:flex; flex-direction:column; gap:6px; color:{NAVY}; font-weight:800; font-size:31px; }}
.contato div {{ display:flex; align-items:center; gap:10px; }}
.contato .ig {{ color:#2E7D1E; font-weight:700; font-size:28px; }}
</style></head><body><div class="cv">{deco}
<div class="wrap">
  <div class="emo">{emoji_top}</div>
  <div class="t1">{titulo}</div>
  <div class="faixa">{faixa_txt}</div>
  <div class="card"><span class="canto c1">{cantos[0]}</span>{rows}<span class="canto c2">{cantos[1]}</span></div>
  <div class="cta">{cta}</div>
  <div class="voto">{voto}</div>
<div class="rod"><div class="pill">
  <div class="marca"><div class="a">Agropecuária</div><div class="d">Dois Irmãos</div></div>
  <div class="sep"></div>
  <div class="contato"><div>{ZAP_SVG.format(s=36)} (16) 99791-2608</div><div class="ig">@agrodoisirmaos</div></div>
</div></div>
</div></div></body></html>'''


if __name__ == '__main__':
    # Gera os HTMLs e usa o Playwright do Node (render.js) para tirar os PNGs.
    jobs = []
    for tema in ('natal', 'ano'):
        for fmt in ('feed', 'story'):
            W, H = (1080, 1350) if fmt == 'feed' else (1080, 1920)
            nome = f'{"natal" if tema == "natal" else "ano_novo"}_{fmt}'
            h = OUT / f'{nome}.html'
            h.write_text(html(tema, fmt), encoding='utf-8')
            jobs.append({'html': str(h), 'png': str(OUT / f'{nome}.png'), 'w': W, 'h': H})
    subprocess.run(['node', str(AQUI / 'render.js'), json.dumps(jobs)], check=True)
    for j in jobs:
        Path(j['html']).unlink()
