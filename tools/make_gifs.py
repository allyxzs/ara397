#!/usr/bin/env python3
"""Gera assets/demo.gif e assets/print.png (820x460) da demo real.

Estilo: chapa radiográfica em negatoscópio — filme preto chapado,
ossos em branco (coluna e costelas), rótulo da chapa. Sem
gradientes, sem vidro, sem brilho.
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
LARG, ALT = 820, 460
FUNDO = (43, 43, 43)
FILME = (10, 10, 10)
OSSO = (245, 245, 245)
OSSO2 = (201, 201, 201)
CINZA = (189, 189, 189)
MOLDURA = (217, 217, 217)


def fonte(tamanho, negrito=False):
    nomes = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
        if negrito else
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for nome in nomes:
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default()


def ossos(d):
    # coluna e costelas, branco chapado, no canto direito da chapa
    d.rectangle([718, 86, 732, 330], fill=OSSO)
    for i, (y, cor) in enumerate([(116, OSSO), (156, OSSO),
                                  (196, OSSO2), (236, OSSO2),
                                  (276, CINZA)]):
        larg = 74 - i * 8
        d.arc([718 - larg, y - 26, 718 + 14, y + 62], 90, 205,
              fill=cor, width=9)
        d.arc([732 - 14, y - 26, 732 + larg, y + 62], -25, 90,
              fill=cor, width=9)


def quadro(linhas, destaque=None):
    img = Image.new("RGB", (LARG, ALT), FUNDO)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, LARG - 15, ALT - 15], fill=FILME,
                outline=MOLDURA, width=5)
    d.rectangle([36, 32, 232, 60], fill=MOLDURA)
    d.text((134, 46), "CHAPA 397", font=fonte(15, True), fill=FILME,
           anchor="mm")
    d.text((252, 46), "NEGATOSCÓPIO · GEOMETRIA INTEGRAL",
           font=fonte(14), fill=CINZA, anchor="lm")
    ossos(d)
    y = 84
    for i, linha in enumerate(linhas):
        cor = OSSO if i == destaque else (CINZA if linha.startswith(" ")
                                          else OSSO)
        f = fonte(13, negrito=linha.startswith("CHAPA"))
        d.text((40, y), linha[:78], font=f, fill=cor)
        y += 23
        if y > ALT - 52:
            break
    d.text((40, ALT - 38), "ARA 397 · Ver por dentro, reta a reta",
           font=fonte(14), fill=CINZA, anchor="lm")
    return img


def main():
    demo = subprocess.run([str(RAIZ / "bin" / "ara397"), "demo"],
                          capture_output=True, text=True, check=True).stdout
    linhas = [l for l in demo.splitlines() if l.strip()]
    quadro(linhas[:14]).save(RAIZ / "assets" / "print.png")
    paginas = [linhas[i:i + 13] for i in range(0, len(linhas), 13)]
    quadros = []
    for pagina in paginas:
        for corte in range(2, len(pagina) + 1, 2):
            quadros.append(quadro(pagina[:corte], destaque=corte - 1))
        quadros.append(quadro(pagina))
    duracao = max(300, 15000 // len(quadros))
    quadros[0].save(RAIZ / "assets" / "demo.gif", save_all=True,
                    append_images=quadros[1:], duration=duracao, loop=0)
    print(f"{len(quadros)} quadros, {duracao} ms cada, "
          f"total {len(quadros) * duracao / 1000:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
