"""Padrão de edição de pele - @materencelash.

Medido nos 5 pares antes/depois de referência (padrao_fotos/):
  pele editada fica mais pêssego/quente e com brilho constante:
  L* ~65, a* ~+11, b* ~+19.5 (CIELAB, média da pele).

Regras (pedido dela, 2026-12-14):
  - cílios, sobrancelhas, olhos e cabelo: NÃO MEXER (pixels originais).
  - pele: cor padronizada, uniforme, sem manchas/espinhas, "boa iluminação",
    mantendo a textura natural (poros) pra não ficar plastificada.

Uso: python3 padrao_pele.py entrada.jpg [saida.jpg] [--mascara]
"""
import sys
import cv2
import numpy as np

ALVO_L, ALVO_A, ALVO_B = 65.0, 10.0, 20.0


def mascara_pele(img, esc):
    """Pele suave (0..1) - sem buracos, bordas esfumadas, sem lábios."""
    ycc = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb).astype(np.float32)
    y, cr, cb = cv2.split(ycc)
    semente = (cr > 135) & (cr < 175) & (cb > 85) & (cb < 125) & (y > 80)
    mcr, mcb = np.median(cr[semente]), np.median(cb[semente])
    d2 = ((cr - mcr) / 9) ** 2 + ((cb - mcb) / 9) ** 2
    prob = np.exp(-d2 / 2) * np.clip((y - 50) / 40, 0, 1)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    a = lab[..., 1] - 128
    prob *= np.clip(1 - (a - np.median(a[semente]) - 9) / 6, 0, 1)   # lábios fora
    prob = cv2.GaussianBlur(prob, (0, 0), 6 * esc)
    m = (prob > 0.3).astype(np.uint8)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(41 * esc) | 1,) * 2)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, k)
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, 8)
    if n > 1:
        grande = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
        keep = st[:, cv2.CC_STAT_AREA] > 0.05 * st[grande, cv2.CC_STAT_AREA]
        keep[0] = False
        m = keep[lb].astype(np.uint8)
    # tapa buracos internos (brilho forte da pele, pintinhas)
    inv = (1 - m).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(inv, 4)
    h, w = m.shape
    for j in range(1, n):
        x, y0, ww, hh, a = st[j]
        borda = x == 0 or y0 == 0 or x + ww >= w or y0 + hh >= h
        if not borda and a < 0.02 * h * w:
            m[lb == j] = 1
    return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 8 * esc), semente


def mascara_protegida(img, esc, med_pele):
    """Fios (cílios/sobrancelha), olhos, cabelo: escuro ou fio fino escuro. 0..1 suave,
    =1 exato em cima dos fios (pixels originais)."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    escuro = g < med_pele * 0.6
    r = max(5, int(15 * esc)) | 1
    bh = cv2.morphologyEx(g, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r)))
    fio = (bh > 25) & (g < med_pele * 0.8)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    branco_olho = (hsv[..., 1] < 45) & (g > med_pele * 1.05)   # esclera/brilho do olho
    def limpa(p, minarea):
        n, lb, st, _ = cv2.connectedComponentsWithStats(p.astype(np.uint8), 8)
        keep = st[:, cv2.CC_STAT_AREA] >= minarea
        keep[0] = False
        return keep[lb].astype(np.uint8)

    el = lambda d: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(d * esc) | 1,) * 2)
    # fios: cílios e sobrancelhas (região inteira, fechada)
    fios = cv2.morphologyEx(limpa(fio, int(30 * esc * esc)), cv2.MORPH_CLOSE, el(21))
    perto_fio = cv2.dilate(fios, el(35)) > 0
    # exato = fios + íris/escuros colados nos fios + esclera -> pixel original, nada muda
    exato = fios | (escuro & perto_fio) | (branco_olho & perto_fio)
    exato = limpa(exato, int(60 * esc * esc))
    exato = cv2.dilate(exato, el(5))
    # sem retoque de pele (mas recebe a cor do preset): tudo escuro (cabelo, dobras)
    sem_ret = limpa(escuro | fio, int(60 * esc * esc)) | exato
    sem_ret = cv2.dilate(sem_ret, el(7)).astype(np.float32)
    sem_ret = np.maximum(sem_ret, cv2.GaussianBlur(sem_ret, (0, 0), 3 * esc))
    ex_suave = cv2.GaussianBlur(cv2.dilate(exato, el(5)).astype(np.float32), (0, 0), 1.5 * esc)
    return np.clip(sem_ret, 0, 1), np.maximum(exato.astype(np.float32), ex_suave)


def manchas(img, pele, exato, esc):
    """Espinhas, pontinhos vermelhos e manchinhas escuras pequenas (máscara 0/1)."""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    k = int(21 * esc) | 1
    L, A = lab[..., 0].astype(np.int16), lab[..., 1].astype(np.int16)
    Lm = cv2.medianBlur(lab[..., 0], k).astype(np.int16)
    Am = cv2.medianBlur(lab[..., 1], k).astype(np.int16)
    # só vermelhidão/espinha; pintas (escuras) e sardas ficam - são da pessoa
    m = ((A - Am) > 5) & ((Lm - L) < 12) & (pele > 0.6)
    m &= cv2.dilate(exato, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(25 * esc) | 1,) * 2)) == 0
    n, lb, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = (st[:, cv2.CC_STAT_AREA] <= int(500 * esc * esc)) & (st[:, cv2.CC_STAT_AREA] >= 3)
    keep[0] = False
    m = keep[lb].astype(np.uint8)
    return cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(5 * esc) | 1,) * 2))


def gf(guia, src, r, eps):
    return cv2.ximgproc.guidedFilter(guia, src, int(r), eps)


def mascara_rosto(exato_bin, h, w):
    """Área do rosto a partir dos olhos/sobrancelhas: retoque só aqui
    (tatuagens, pintas do corpo, colo e braços ficam como estão)."""
    n, lb, st, cen = cv2.connectedComponentsWithStats(exato_bin, 8)
    if n < 3:
        return np.ones((h, w), np.float32)
    ordem = 1 + np.argsort(st[1:, cv2.CC_STAT_AREA])[::-1]
    c1, c2 = cen[ordem[0]], cen[ordem[1]]
    d = np.hypot(*(c1 - c2))
    if d < 0.08 * max(h, w):          # um olho só (close): sem limite
        return np.ones((h, w), np.float32)
    c = (c1 + c2) / 2
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot(xx - c[0], yy - c[1]) / (1.35 * d)
    return np.clip((1.15 - r) / 0.3, 0, 1).astype(np.float32)


def editar(img, forca=1.0, lado_min=1920):
    # resolução de saída: pelo menos 1920 no lado maior (Stories/Reels), Lanczos
    h, w = img.shape[:2]
    if max(h, w) < lado_min:
        f = lado_min / max(h, w)
        img = cv2.resize(img, (round(w * f), round(h * f)), interpolation=cv2.INTER_LANCZOS4)
        h, w = img.shape[:2]
    esc = max(h, w) / 1600.0
    pele, semente = mascara_pele(img, esc)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, exato = mascara_protegida(img, esc, np.median(g[semente]))
    exato_bin = (exato > 0.5).astype(np.uint8)

    # 1) espinhas/pontinhos -> preenchidos com a pele do redor
    sp = manchas(img, pele, exato_bin, esc)
    limpo = cv2.inpaint(img, sp, max(3, int(5 * esc)), cv2.INPAINT_TELEA)

    # 2) pele: tom uniforme (manchado/vermelhidão some) + poros MAIS nítidos
    lab = cv2.cvtColor(limpo, cv2.COLOR_BGR2LAB).astype(np.float32)
    L = lab[..., 0]
    base = gf(L, L, 22 * esc, 7.0 ** 2)               # forma do rosto/luz, bordas fortes mantidas
    det = L - base
    Ld = cv2.GaussianBlur(L, (0, 0), 0.6 * esc)        # tira ruído/JPEG antes de realçar
    fino = Ld - cv2.GaussianBlur(L, (0, 0), 1.6 * esc)  # poros, textura
    meio = det - fino                                   # manchado, irregularidade
    # realça poros (detalhe escuro) sem criar pontinhos brilhantes
    fino = np.clip(fino, -8, 8)
    fino = np.where(fino < 0, fino * 1.6, fino * 0.9)
    Lp = base + meio * 0.25 + fino
    Ap = gf(L, lab[..., 1], 18 * esc, 6.0 ** 2)
    Bp = gf(L, lab[..., 2], 18 * esc, 6.0 ** 2)
    peso = pele * (1 - exato) * forca * mascara_rosto(exato_bin, h, w)
    lab[..., 0] = L * (1 - peso) + Lp * peso
    lab[..., 1] = lab[..., 1] * (1 - peso * 0.8) + Ap * peso * 0.8
    lab[..., 2] = lab[..., 2] * (1 - peso * 0.8) + Bp * peso * 0.8

    # 3) preset (medido nas referências): luz e cor da pele no alvo, imagem toda
    L, A, B = lab[..., 0] * 100 / 255, lab[..., 1] - 128, lab[..., 2] - 128
    sel = (pele > 0.7) & (exato < 0.1)
    mL, mA, mB = np.median(L[sel]), np.median(A[sel]), np.median(B[sel])
    claro = np.clip((L - 22) / 25, 0, 1)            # pretos (fios) ficam neutros
    L = L + float(np.clip(ALVO_L - mL, -10, 10)) * claro * forca
    pele_larga = cv2.GaussianBlur(pele, (0, 0), 20 * esc)
    L = L + np.clip((ALVO_L - L) / 25, 0, 1) * claro * pele_larga * 4 * forca   # luz boa
    L = L + (L - ALVO_L) * 0.10 * claro * forca     # contraste
    A = A + float(np.clip(ALVO_A - mA, -6, 9)) * claro * forca
    B = B + float(np.clip(ALVO_B - mB, -6, 7)) * claro * forca
    out = np.dstack([np.clip(L * 255 / 100, 0, 255), np.clip(A + 128, 0, 255), np.clip(B + 128, 0, 255)])
    out = cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)

    # 4) cílios e sobrancelhas: pixel original + só um pouquinho de nitidez
    #    (máscara de nitidez fina: mesmo formato, mesma quantidade de fios)
    orig = img.astype(np.float32)
    nitido = orig + (orig - cv2.GaussianBlur(orig, (0, 0), 1.0 * esc)) * 0.45
    Lorig = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) * 100 / 255
    fio_px = np.clip((mL * 0.75 - Lorig) / 10, 0, 1) * exato
    out = nitido * fio_px[..., None] + out * (1 - fio_px[..., None])
    return np.clip(out + 0.5, 0, 255).astype(np.uint8), pele, fio_px, peso


def blur_mascarado(ch, m, s):
    num = cv2.GaussianBlur(ch * m, (0, 0), s)
    den = cv2.GaussianBlur(m, (0, 0), s)
    return np.where(den > 1e-3, num / np.maximum(den, 1e-3), ch)


if __name__ == "__main__":
    ent = sys.argv[1]
    sai = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else ent.rsplit(".", 1)[0] + "_editada.jpg"
    img = cv2.imread(ent)
    out, pele, prot, suave = editar(img)
    if out.shape[:2] != img.shape[:2]:
        img = cv2.resize(img, out.shape[1::-1], interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(sai, out, [cv2.IMWRITE_JPEG_QUALITY, 97])
    if "--mascara" in sys.argv:
        vis = img.copy()
        vis = vis * (1 - prot[..., None] * 0.6) + np.array([255, 80, 0]) * prot[..., None] * 0.6
        vis = (vis * (1 - suave[..., None] * 0.5) + np.array([0, 200, 0]) * suave[..., None] * 0.5).astype(np.uint8)
        cv2.imwrite(sai.rsplit(".", 1)[0] + "_mascara.jpg", vis)
    print(sai)
