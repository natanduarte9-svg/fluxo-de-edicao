"""Miniaturas no estilo das de "No deserto" (cursiva branca + palavra grande amarela com contorno + selo LOUVOR vermelho).
Uso: python miniaturas.py <pasta>   (lê capa.png 16:9 e imagem.png 9:16; grava thumb/miniatura-longo.jpg e thumb/miniatura-short.jpg)"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
P = sys.argv[1]; F = "/home/user/fluxo-de-edicao/ferramentas/fontes"; F2 = "/home/user/clipe-deserto/fontes"
AM, ESC, VERM = (255, 205, 30), (20, 10, 5), (214, 34, 34)
def fonte(n, s): return ImageFont.truetype(n, s)
def sombra(base, desenho, r):
    m = Image.new("L", base.size, 0); desenho(ImageDraw.Draw(m), True)
    base.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: v * 0.75))
def bloco(img, cx, y0, esc, alinhar="c"):
    W, H = img.size
    fc, ff, fp = fonte(f"{F2}/KaushanScript-Regular.ttf", int(110 * esc)), fonte(f"{F2}/MontserratBlack.ttf", int(250 * esc)), fonte(f"{F2}/MontserratBlack.ttf", int(54 * esc))
    d = ImageDraw.Draw(img)
    l1, l2, sel = "O quarto", "HOMEM", "LOUVOR"
    w1, w2 = d.textlength(l1, font=fc), d.textlength(l2, font=ff)
    x = lambda w: cx - w / 2 if alinhar == "c" else cx
    y1, y2 = y0, y0 + int(120 * esc)
    ws = d.textlength(sel, font=fp); ph, pw = int(80 * esc), ws + int(60 * esc); y3 = y2 + int(255 * esc)
    def tudo(dr, so_mascara=False):
        c = 255 if so_mascara else None
        dr.text((x(w1), y1), l1, font=fc, fill=c or (255, 255, 255), stroke_width=int(6 * esc), stroke_fill=c or ESC)
        dr.text((x(w2), y2), l2, font=ff, fill=c or AM, stroke_width=int(12 * esc), stroke_fill=c or ESC)
        dr.rounded_rectangle([x(pw), y3, x(pw) + pw, y3 + ph], radius=int(16 * esc), fill=c or VERM, outline=c or (255, 255, 255), width=int(4 * esc))
        dr.text((x(pw) + pw / 2, y3 + ph / 2), sel, font=fp, fill=c or (255, 255, 255), anchor="mm")
    sombra(img, tudo, int(22 * esc)); tudo(ImageDraw.Draw(img))
    return img
def escurecer(img, caixa, forca):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rectangle(caixa, fill=int(255 * forca))
    m = m.filter(ImageFilter.GaussianBlur(min(img.size) // 8))
    img.paste(Image.new("RGB", img.size, (0, 0, 0)), (0, 0), m); return img
# longo 1280x720: texto embaixo à esquerda, sobre as pedras e o primeiro homem
L = Image.open(f"{P}/capa.png").convert("RGB").resize((1280, 720), Image.LANCZOS)
L = ImageEnhance.Contrast(L).enhance(1.08)
L = escurecer(L, (0, 330, 640, 720), 0.55)
bloco(L, 40, 340, 0.62, "e").save(f"{P}/thumb/miniatura-longo.jpg", quality=93)
# Short 1080x1920: texto embaixo, centralizado (como a do deserto)
S = Image.open(f"{P}/imagem.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
S = ImageEnhance.Contrast(S).enhance(1.08)
S = escurecer(S, (0, 1300, 1080, 1920), 0.55)
bloco(S, 540, 1250, 1.0).save(f"{P}/thumb/miniatura-short.jpg", quality=93)
print("ok")
