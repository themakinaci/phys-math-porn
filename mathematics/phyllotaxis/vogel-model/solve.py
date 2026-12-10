"""Vogel modeli (1979): aycicegi tohumlarinin altin aciyla dizilisi.

Calistirma:  python solve.py          (PNG + GIF)
             python solve.py --no-gif (yalnizca PNG)
"""

import sys
from pathlib import Path

import numpy as np

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "common").is_dir())
sys.path.insert(0, str(ROOT))
from common import style as st  # noqa: E402

OUT = Path(__file__).resolve().parent / "output"

N = 1200
C = 1.0
PHI = (1 + np.sqrt(5)) / 2
GOLDEN = 2 * np.pi * (2 - PHI)          # radyan, = pi (3 - sqrt 5)


def seeds(alpha=GOLDEN, n=N, c=C):
    k = np.arange(1, n + 1)
    theta = k * alpha
    r = c * np.sqrt(k)
    return np.column_stack([r * np.cos(theta), r * np.sin(theta)]), r


def setup_left(ax):
    ax.set_aspect("equal")
    lim = C * np.sqrt(N) * 1.04
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    return ax.scatter([], [], c=st.INK, linewidths=0)


def sizes(r):
    return 4 + 14 * r / r.max()


def right_column(fig):
    col = st.Column(fig)
    col.title("Vogel modeli", "Ayçiçeği tohumlarının dizilişi")
    col.step(1, "Altın açı",
             ["Tam turun altın oranla bölünmesinden kalan açı."],
             [r"$\varphi = (1+\sqrt{5})\,/\,2, \quad "
              r"\alpha = 360^\circ\,(2-\varphi) \approx 137.508^\circ$"])
    col.step(2, "Açı ve yarıçap",
             ["Her tohum bir öncekinden α kadar döner. Her tohum",
              "aynı alanı kaplasın diye alan n ile, yarıçap √n ile büyür."],
             [r"$\theta_n = n\,\alpha, \quad r_n = c\sqrt{n}$"])
    col.step(3, "Konum",
             [],
             [r"$x_n = r_n \cos\theta_n, \quad y_n = r_n \sin\theta_n$"])
    col.step(4, "Neden bu açı",
             ["α/360° rasyonel olsaydı tohumlar düz kollara dizilir,",
              "arada boşluk kalırdı. φ, kesirlerle en zor yaklaşılan",
              "irrasyonel sayıdır; tohumlar diski boşluksuz doldurur.",
              "Görünen sarmal sayıları ardışık Fibonacci sayılarıdır."])
    return col


def main():
    pts, r = seeds()
    print(f"altin aci: {np.degrees(GOLDEN):.6f} derece")
    print(f"tohum sayisi: {N}, en dis yaricap: {r.max():.3f}")

    fig = st.canvas()
    ax = st.panel(fig)
    sc = setup_left(ax)
    sc.set_offsets(pts)
    sc.set_sizes(sizes(r))
    col = right_column(fig)
    col.y += 16
    col.note(f"{N} tohum, c = {C:g}")
    st.save_png(fig, OUT / "vogel-model.png")

    if "--no-gif" in sys.argv:
        return
    # Aci 137.0 dereceden altin aciya yaklasir, sonra sabit kalir
    move, hold = 70, 20
    t = np.linspace(0, 1, move)
    ease = 1 - (1 - t) ** 3
    a0 = np.radians(136.0)
    alphas = np.concatenate([a0 + (GOLDEN - a0) * ease, np.full(hold, GOLDEN)])
    x0, _, x1, y1 = st.LEFT
    label = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")

    def update(i):
        p, _ = seeds(alphas[i])
        sc.set_offsets(p)
        label.set_text(f"α = {np.degrees(alphas[i]):.3f}°")

    st.save_gif(fig, update, len(alphas), OUT / "vogel-model.gif", fps=20, dpi=80)


if __name__ == "__main__":
    main()
