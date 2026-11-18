#!/usr/bin/env python3
"""Genera las figuras PNG de la presentación (SVG propio → rsvg-convert).

Datos: curva 1 de la hoja «1. LIN, CURV DE CAL Y SENSI» (filas 41–50) del
archivo FO-AM-132-02 del APOA-370 1FXNS3SH, copiados aquí para que el script
no dependa de leer el .xlsx.
"""

from __future__ import annotations

import math
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent / "figuras"

# Pares (salida calibrador, respuesta analizador) por nivel: columnas D/E … L/M.
NIVELES = {
    0: ([0] * 10, [-0.5, 1, 1.1, 1.07, 1.03, -0.5, 1.01, 1.1, 1.08, 1.03]),
    100: ([101.35, 100.98, 101.13, 101.69, 101.54, 101.2, 100.98, 101.1, 101.8, 101.8],
          [100.1, 100.3, 100.51, 102.42, 100, 100.35, 100.52, 102.43, 104, 102.32]),
    200: ([201.9, 201.4, 201.45, 201.72, 201.6, 201.43, 201.69, 201.36, 201.71, 201.43],
          [202.1, 202.01, 202.05, 202, 201.97, 202, 202.01, 202.06, 202, 202.34]),
    300: ([301.1, 301.5, 302.75, 303.15, 303.78, 301.69, 302.51, 303.3, 301.97, 303.45],
          [302.49, 302.2, 302.69, 302.87, 302.24, 302.4, 302.25, 302.29, 302.86, 302.25]),
    400: ([401.49, 401.36, 401.53, 401.65, 400.56, 402.47, 401.16, 401.36, 402.98, 401.5],
          [400.81, 400.9, 400.07, 400.1, 400.19, 400.79, 400.8, 400.7, 400.15, 400.1]),
}

# Paleta de referencia (superficie clara): serie 1 azul, serie 2 naranja.
SURF, INK, INK2, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#e4e3df"
S1, S2 = "#2a78d6", "#eb6834"
W, H = 1200, 640
L, R, T, B = 110, 40, 40, 90
FONT = "Liberation Sans, Arial, sans-serif"


def ajuste():
    X = [x for xs, _ in NIVELES.values() for x in xs]
    Y = [y for _, ys in NIVELES.values() for y in ys]
    n = len(X)
    xm, ym = sum(X) / n, sum(Y) / n
    sxx = sum((x - xm) ** 2 for x in X)
    b = sum((x - xm) * (y - ym) for x, y in zip(X, Y)) / sxx
    a = ym - b * xm
    s = math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(X, Y)) / (n - 2))
    return X, Y, n, xm, sxx, a, b, s


class Lienzo:
    def __init__(self, xr, yr):
        self.xr, self.yr = xr, yr
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" font-family="{FONT}">',
            f'<rect width="{W}" height="{H}" fill="{SURF}"/>',
        ]

    def px(self, x):
        return L + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (W - L - R)

    def py(self, y):
        return H - B - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (H - T - B)

    def add(self, s):
        self.parts.append(s)

    def ejes(self, xticks, yticks, xlabel, ylabel, yfmt="{:g}"):
        for v in yticks:
            y = self.py(v)
            self.add(f'<line x1="{L}" x2="{W - R}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
            self.add(f'<text x="{L - 12}" y="{y + 7:.1f}" font-size="22" fill="{INK2}" text-anchor="end">{yfmt.format(v)}</text>')
        for v in xticks:
            x = self.px(v)
            self.add(f'<text x="{x:.1f}" y="{H - B + 34}" font-size="22" fill="{INK2}" text-anchor="middle">{v:g}</text>')
        self.add(f'<text x="{(L + W - R) / 2}" y="{H - 18}" font-size="24" fill="{INK}" text-anchor="middle">{xlabel}</text>')
        self.add(f'<text transform="translate(30 {(T + H - B) / 2}) rotate(-90)" font-size="24" fill="{INK}" text-anchor="middle">{ylabel}</text>')

    def guardar(self, nombre):
        self.add("</svg>")
        svg = OUT / f"{nombre}.svg"
        svg.write_text("\n".join(self.parts), encoding="utf-8")
        subprocess.run(["rsvg-convert", "-z", "1.5", "-o", str(OUT / f"{nombre}.png"), str(svg)], check=True)
        svg.unlink()


def fig_residuos(X, Y, a, b):
    c = Lienzo((-15, 420), (-2.0, 3.0))
    c.ejes([0, 100, 200, 300, 400], [-2, -1, 0, 1, 2, 3],
           "Salida del calibrador X (ppb)", "Residuo (ppb)")
    y0 = c.py(0)
    c.add(f'<line x1="{L}" x2="{W - R}" y1="{y0:.1f}" y2="{y0:.1f}" stroke="{INK2}" stroke-width="2"/>')
    c.add(f'<text x="{c.px(150):.1f}" y="{y0 - 10:.1f}" font-size="20" fill="{INK2}" text-anchor="middle">la recta (residuo = 0)</text>')
    for x, y in zip(X, Y):
        c.add(f'<circle cx="{c.px(x):.1f}" cy="{c.py(y - a - b * x):.1f}" r="7" fill="{S1}" fill-opacity="0.75" stroke="{SURF}" stroke-width="2"/>')
    for nivel, (xs, ys) in NIVELES.items():
        xb, yb = sum(xs) / len(xs), sum(ys) / len(ys)
        rc = yb - (a + b * xb)
        cx, cy = c.px(xb), c.py(rc)
        c.add(f'<rect x="{cx - 9:.1f}" y="{cy - 9:.1f}" width="18" height="18" transform="rotate(45 {cx:.1f} {cy:.1f})" fill="{S2}" stroke="{SURF}" stroke-width="2"/>')
        if nivel == 100:
            c.add(f'<text x="{cx + 22:.1f}" y="{cy + 34:.1f}" font-size="22" fill="{INK}">r_max: −0.43 ppb = −0.42 %</text>')
    # Leyenda (dos series).
    lx, ly = L + 20, T + 18
    c.add(f'<circle cx="{lx}" cy="{ly}" r="7" fill="{S1}"/>')
    c.add(f'<text x="{lx + 16}" y="{ly + 7}" font-size="22" fill="{INK}">cada medición (eᵢ) → Método 1 usa su dispersión, s</text>')
    c.add(f'<rect x="{lx - 9}" y="{ly + 30}" width="18" height="18" transform="rotate(45 {lx} {ly + 39})" fill="{S2}"/>')
    c.add(f'<text x="{lx + 16}" y="{ly + 46}" font-size="22" fill="{INK}">media de cada nivel (r_c) → Método 2 usa la peor</text>')
    c.guardar("residuos")


def fig_embudo(n, xm, sxx, s):
    u1, u2 = s / math.sqrt(n), s / math.sqrt(sxx)
    uc = lambda t: math.sqrt(u1 ** 2 + (t - xm) ** 2 * u2 ** 2)
    c = Lienzo((0, 420), (0, 0.30))
    c.ejes([0, 100, 200, 300, 400], [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30],
           "Concentración t (ppb)", "u_c[b(t)] (ppb)", "{:.2f}")
    pts = " ".join(f"{c.px(t):.1f},{c.py(uc(t)):.1f}" for t in range(0, 421, 5))
    c.add(f'<polyline points="{pts}" fill="none" stroke="{S1}" stroke-width="3" stroke-linejoin="round"/>')
    for t, txt, dx, dy, anchor in ((xm, f"mínimo en X̄ = {xm:.0f} ppb: {uc(xm):.3f}", 0, 36, "middle"),
                                   (120, f"t = 120 ppb: {uc(120):.3f}", -14, 34, "end")):
        x, y = c.px(t), c.py(uc(t))
        c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{S1}" stroke="{SURF}" stroke-width="2"/>')
        c.add(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-size="22" fill="{INK}" text-anchor="{anchor}">{txt}</text>')
    c.guardar("embudo")


def fig_certificado():
    U = lambda x: 1.3e-8 * x ** 3 - 5.8e-6 * x ** 2 + 5e-3 * x + 0.62
    c = Lienzo((0, 520), (0, 3.5))
    c.ejes([0, 100, 200, 300, 400, 500], [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5],
           "Concentración generada x (ppb)", "U_exp del certificado (ppb)", "{:.1f}")
    pts = " ".join(f"{c.px(x):.1f},{c.py(U(x)):.1f}" for x in range(0, 501, 5))
    c.add(f'<polyline points="{pts}" fill="none" stroke="{S1}" stroke-width="3" stroke-linejoin="round"/>')
    for x0, txt, dx in ((80, "80 ppb (punto que usa la hoja): 0.99", 0), (120, "120 ppb: 1.16 → u(X) = 0.58", 0), (400, "400 ppb: 2.52", 0)):
        x, y = c.px(x0), c.py(U(x0))
        c.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{S1}" stroke="{SURF}" stroke-width="2"/>')
    c.add(f'<text x="{c.px(80) - 10:.1f}" y="{c.py(U(80)) + 40:.1f}" font-size="22" fill="{INK}">80 ppb (punto que usa la hoja): 0.99</text>')
    c.add(f'<text x="{c.px(120) + 14:.1f}" y="{c.py(U(120)) - 16:.1f}" font-size="22" fill="{INK}">120 ppb: 1.16 → u(X) = 0.58</text>')
    c.add(f'<text x="{c.px(400) - 14:.1f}" y="{c.py(U(400)) - 16:.1f}" font-size="22" fill="{INK}" text-anchor="end">400 ppb: 2.52</text>')
    c.guardar("certificado")


def main():
    OUT.mkdir(exist_ok=True)
    X, Y, n, xm, sxx, a, b, s = ajuste()
    fig_residuos(X, Y, a, b)
    fig_embudo(n, xm, sxx, s)
    fig_certificado()
    print(f"Figuras: {OUT}")


if __name__ == "__main__":
    main()
