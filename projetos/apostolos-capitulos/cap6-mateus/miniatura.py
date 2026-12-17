"""Miniaturas do Cap. 5 (Bartolomeu) — base: ilustração 7 (Bartolomeu levado pelos soldados, o irmão do rei na sacada), ampliada 4x por IA.
Miniaturas no padrão do Cap. 1 (Tiago): longo 1920x1080 e Short 1080x1920, no padrão do canal
(cursiva branca + palavra grande amarela com contorno + selo vermelho). Fundo: ilustração de Tiago diante de Herodes."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
F2 = "/home/user/clipe-deserto/fontes"; OUT = "/home/user/fluxo-de-edicao/entregas/apostolos"
AM, ESC, VERM = (255, 205, 30), (20, 10, 5), (214, 34, 34)
def f(n, s): return ImageFont.truetype(f"{F2}/{n}", s)
def escurecer(img, caixa, forca):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rectangle(caixa, fill=int(255 * forca))
    m = m.filter(ImageFilter.GaussianBlur(min(img.size) // 7)); img.paste((0, 0, 0), (0, 0), m); return img
def bloco(img, cx, y0, esc, maxw=10000):
    d = ImageDraw.Draw(img)
    l1, l2, sel = "Como terminou a vida de", "BARTOLOMEU?", "OS 12 APÓSTOLOS · CAP. 5"
    t2 = 260
    while ImageDraw.Draw(img).textlength(l2, font=f("MontserratBlack.ttf", int(t2 * esc))) > maxw: t2 -= 4
    fc, ff, fp = f("KaushanScript-Regular.ttf", int(100 * esc)), f("MontserratBlack.ttf", int(t2 * esc)), f("MontserratBlack.ttf", int(52 * esc))
    w1, w2, ws = d.textlength(l1, font=fc), d.textlength(l2, font=ff), d.textlength(sel, font=fp)
    y2 = y0 + int(115 * esc); y3 = y2 + int((t2 + 15) * esc); ph, pw = int(82 * esc), ws + int(64 * esc)
    def tudo(dr, m=False):
        c = 255 if m else None
        dr.text((cx - w1 / 2, y0), l1, font=fc, fill=c or (255, 255, 255), stroke_width=int(6 * esc), stroke_fill=c or ESC)
        dr.text((cx - w2 / 2, y2), l2, font=ff, fill=c or AM, stroke_width=int(13 * esc), stroke_fill=c or ESC)
        dr.rounded_rectangle([cx - pw / 2, y3, cx + pw / 2, y3 + ph], radius=int(16 * esc), fill=c or VERM, outline=c or (255, 255, 255), width=int(4 * esc))
        dr.text((cx, y3 + ph / 2), sel, font=fp, fill=c or (255, 255, 255), anchor="mm")
    m = Image.new("L", img.size, 0); tudo(ImageDraw.Draw(m), True)
    img.paste((0, 0, 0), (0, 0), m.filter(ImageFilter.GaussianBlur(int(22 * esc))).point(lambda v: v * 0.75))
    tudo(ImageDraw.Draw(img)); return img
import os
base = Image.open("/home/user/apostolos5/img5/7_x4.png").convert("RGB")
base = ImageEnhance.Contrast(base).enhance(1.12); base = ImageEnhance.Color(base).enhance(1.1)
BW, BH = base.size
# longo: imagem inteira; texto no alto à esquerda, sobre o céu vermelho
L = base.resize((1920, 1080), Image.LANCZOS); L = escurecer(L, (0, 0, 1150, 520), 0.8)
bloco(L, 590, 50, 0.80, maxw=1040).save(f"{OUT}/miniatura LONGO - Apóstolos cap5 Bartolomeu.jpg", quality=92)
# Short: recorte vertical em Bartolomeu e os soldados; texto em cima, no céu
cw = int(BH * 9 / 16); x0 = int(BW * 0.38 - cw / 2)
S = base.crop((x0, 0, x0 + cw, BH)).resize((1080, 1920), Image.LANCZOS); S = escurecer(S, (0, 0, 1080, 760), 0.75)
bloco(S, 540, 150, 0.66, maxw=1000).save(f"{OUT}/miniatura SHORT - Apóstolos cap5 Bartolomeu.jpg", quality=92)
print("ok")
