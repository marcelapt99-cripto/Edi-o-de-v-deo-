"""Pele da versão do ChatGPT + cílios/sobrancelhas/olhos REAIS da foto original.
Uso: python3 combinar_pele_chatgpt.py original.jpg editada_chatgpt.png saida.jpg"""
import sys, cv2, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import padrao_pele as P

def combinar(orig_path, ref_path, out_path, debug=None, contraste_fios=0.12, tirar_azulado=True):
    d = cv2.imread(ref_path)                      # pele (ChatGPT)
    a = cv2.imread(orig_path)
    a = cv2.resize(a, d.shape[1::-1], interpolation=cv2.INTER_LANCZOS4)   # mesma resolução da ref
    h, w = a.shape[:2]; esc = max(h, w) / 1600
    ga, gd = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (a, d)]
    # 1) alinhamento global ref -> original
    s = cv2.SIFT_create(8000)
    ka, da = s.detectAndCompute(ga, None); kd, dd = s.detectAndCompute(gd, None)
    m = cv2.BFMatcher().knnMatch(dd, da, k=2)
    good = [x for x, y in m if x.distance < 0.75 * y.distance]
    pd = np.float32([kd[g.queryIdx].pt for g in good]); pa = np.float32([ka[g.trainIdx].pt for g in good])
    H, _ = cv2.findHomography(pd, pa, cv2.RANSAC, 4.0)
    dw = cv2.warpPerspective(d, H, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    valido = cv2.warpPerspective(np.ones(d.shape[:2], np.uint8), H, (w, h), flags=cv2.INTER_NEAREST)
    # 2) ajuste fino local (fluxo suave: a pele acompanha o rosto real, sem rasgar)
    gdw = cv2.cvtColor(dw, cv2.COLOR_BGR2GRAY)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    fl = dis.calc(ga, gdw, None)
    fl = cv2.GaussianBlur(fl, (0, 0), 12 * esc)
    # fora do rosto (cabelo/fundo) não deforma: evita ondulação
    pele0, _ = P.mascara_pele(a, esc)
    lim = cv2.GaussianBlur(cv2.dilate((pele0 > 0.3).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(61 * esc) | 1,) * 2)).astype(np.float32), (0, 0), 20 * esc)
    fl = fl * lim[..., None]
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    pele_ref = cv2.remap(dw, gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    valido = cv2.remap(valido, gx + fl[..., 0], gy + fl[..., 1], cv2.INTER_NEAREST, borderValue=0)
    valido = cv2.erode(valido, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9 * esc) | 1,) * 2))
    valido_s = cv2.GaussianBlur(valido.astype(np.float32), (0, 0), 6 * esc) * valido

    # 3) região dos fios (cílios, sobrancelhas, olhos) da foto ORIGINAL
    pele, semente = P.mascara_pele(a, esc)
    _, exato = P.mascara_protegida(a, esc, np.median(ga[semente]))
    ex = (exato > 0.5).astype(np.uint8)
    el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(r * esc) | 1,) * 2)
    # fios desenhados pelo ChatGPT também entram na zona (pra serem trocados pelos reais)
    pr, sr = P.mascara_pele(pele_ref, esc)
    _, ex_r = P.mascara_protegida(pele_ref, esc, np.median(cv2.cvtColor(pele_ref, cv2.COLOR_BGR2GRAY)[sr]))
    ex_r = ((ex_r > 0.5) & (valido > 0)).astype(np.uint8)
    perto = cv2.dilate(ex, el(80)) > 0                 # só perto dos olhos/sobrancelhas reais
    zona = cv2.dilate(ex | (ex_r & perto), el(30))                  # cobre também os fios "a mais" que o ChatGPT desenhou
    zona_s = cv2.GaussianBlur(zona.astype(np.float32), (0, 0), 6 * esc)
    zona_s = np.maximum(zona_s, ex.astype(np.float32))

    # 4) dentro da zona: original, com a COR/LUZ da pele da ref (detalhe do original mantido)
    o = a.astype(np.float32); r = pele_ref.astype(np.float32)
    Lo = cv2.cvtColor(a, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
    claro = np.clip((Lo - np.median(Lo[semente]) * 0.7) / 25, 0, 1)      # só a pele entre os fios
    Lr = cv2.cvtColor(pele_ref, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
    claro_r = Lr > np.median(Lr[semente]) * 0.8
    peso_pele = cv2.erode(((claro > 0.5) & claro_r & (valido > 0)).astype(np.uint8), el(3)).astype(np.float32)
    def bm(x, s):
        num = cv2.GaussianBlur(x * peso_pele[..., None], (0, 0), s); den = cv2.GaussianBlur(peso_pele, (0, 0), s)[..., None]
        return num / np.maximum(den, 1e-3)
    sg = 10 * esc
    corr = bm(r, sg) - bm(o, sg)                    # diferença de cor/luz da pele, suave
    # cor/luz da pele da ref aplicada por GANHO (multiplica): pele das pálpebras/olheira
    # chega no tom da ref, fios escuros quase não mudam
    ganho = (bm(r, sg) + 4) / (bm(o, sg) + 4)
    ganho = np.clip(ganho, 0.6, 1.8)
    o_corr = o * (1 + (ganho - 1) * claro[..., None])   # ganho só na pele: fio não clareia/acinzenta
    # fios: nitidez leve (aprovada), mesmo formato
    nit = o + (o - cv2.GaussianBlur(o, (0, 0), 1.0 * esc)) * 0.45
    if contraste_fios:
        # contraste dos fios: escurece o fio em relação à pele ao redor (mesmo formato)
        viz = cv2.GaussianBlur(o_corr, (0, 0), 6 * esc)
        nit = viz + (nit - viz) * (1 + contraste_fios)
    if tirar_azulado:
        # tira o tom azulado da luz: fio fica preto/neutro, mesma luminosidade e formato
        labn = cv2.cvtColor(np.clip(nit, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
        labn[..., 1] = 128 + (labn[..., 1] - 128) * 0.15
        labn[..., 2] = 128 + (labn[..., 2] - 128) * 0.15 + 1.5   # levíssimo quente, preto natural
        nit = cv2.cvtColor(np.clip(labn, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
    fio_px = np.clip((np.median(Lo[semente]) * 0.75 - Lo) / 25, 0, 1) * ex
    dentro = o_corr * (1 - fio_px[..., None]) + nit * fio_px[..., None]
    out = r * (1 - zona_s[..., None]) + dentro * zona_s[..., None]
    if tirar_azulado:
        # fios acinzentados/azulados -> preto natural levemente quente
        # (só pixels escuros e sem cor perto dos olhos; íris colorida e pele não entram)
        labo = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32)
        Lq, aq, bq = labo[..., 0] * 100 / 255, labo[..., 1] - 128, labo[..., 2] - 128
        med = np.median(Lo[semente]) * 100 / 255
        escuro = np.clip((med * 0.7 - Lq) / 12, 0, 1)
        sem_cor = np.clip((12 - np.hypot(aq, bq)) / 6, 0, 1)
        wq = escuro * sem_cor * zona_s
        labo[..., 1] = 128 + aq * (1 - wq) + 1.5 * wq
        labo[..., 2] = 128 + bq * (1 - wq) + 4.0 * wq
        labo[..., 0] = labo[..., 0] * (1 - 0.2 * wq)           # cinza da luz -> preto
        out = cv2.cvtColor(np.clip(labo, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
    sel = (peso_pele > 0) & (pele > 0.5)
    glob = (r[sel] - o[sel]).mean(0) if sel.any() else 0
    out = out * valido_s[..., None] + (o + glob * claro[..., None]) * (1 - valido_s[..., None])
    out = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    cv2.imwrite(out_path, out, [cv2.IMWRITE_JPEG_QUALITY, 97])
    if debug:
        cv2.imwrite(debug, np.hstack([a, pele_ref, out]))
    return out

if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('original'); ap.add_argument('chatgpt'); ap.add_argument('saida')
    ap.add_argument('--contraste-fios', type=float, default=0.12, help='aprovado: 0.12 (um pouquinho)')
    ap.add_argument('--manter-azulado', action='store_true')
    ar = ap.parse_args()
    combinar(ar.original, ar.chatgpt, ar.saida, contraste_fios=ar.contraste_fios, tirar_azulado=not ar.manter_azulado)
