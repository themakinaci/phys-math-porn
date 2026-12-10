"""Johnson teoremi: ayni yaricapli uc cember tek bir noktadan geciyorsa,
ikiser ikiser kesistikleri diger uc noktadan gecen cember de ayni yaricaptadir.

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

R = 1.0
ANGLES_DEG = (100, 205, 310)  # merkezlerin H etrafindaki acilari, simetrik degil


def centers(angles_deg):
    a = np.radians(angles_deg)
    return R * np.column_stack([np.cos(a), np.sin(a)])


def circumcircle(p1, p2, p3):
    """Uc noktadan gecen cemberin merkezi ve yaricapi."""
    ax, ay = p1
    bx, by = p2
    cx, cy = p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay)
          + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx)
          + (cx**2 + cy**2) * (bx - ax)) / d
    c = np.array([ux, uy])
    return c, np.linalg.norm(c - p1)


def solve(angles_deg):
    O = centers(angles_deg)
    A, B, C = O[0] + O[1], O[1] + O[2], O[2] + O[0]
    S, R4 = circumcircle(A, B, C)
    return O, np.array([A, B, C]), S, R4


def draw_left(ax, O, P, S, R4, lim, show_value=False):
    ax.clear()
    ax.set_facecolor("none")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    t = np.linspace(0, 2 * np.pi, 400)
    for k, o in enumerate(O, 1):
        ax.plot(o[0] + R * np.cos(t), o[1] + R * np.sin(t), color=st.MUTED, lw=1.4)
        ax.plot(*o, "o", color=st.MUTED, ms=4)
        ax.annotate(f"$O_{k}$", o, xytext=(6, -14), textcoords="offset points",
                    color=st.MUTED, fontsize=st.pt(20))
    ax.plot(S[0] + R4 * np.cos(t), S[1] + R4 * np.sin(t), color=st.INK, lw=2.2)
    ax.plot(*S, "o", color=st.INK, ms=4)
    ax.annotate("$S$", S, xytext=(6, -14), textcoords="offset points",
                color=st.INK, fontsize=st.pt(20))
    ax.plot(0, 0, "o", color=st.INK, ms=7)
    ax.annotate("$H$", (0, 0), xytext=(8, 6), textcoords="offset points",
                color=st.INK, fontsize=st.pt(24))
    for name, p in zip("ABC", P):
        ax.plot(*p, "o", color=st.INK, ms=7)
        ax.annotate(f"${name}$", p, xytext=(8, 6), textcoords="offset points",
                    color=st.INK, fontsize=st.pt(24))
    # sabit ve kare gorunum: tum cemberleri kapsayan pencere
    ax.set_aspect("equal")
    (x0, x1), (y0, y1) = lim
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    if show_value:
        ax.text(0.5, 0.0, f"R = {R:.4f}      R4 = {R4:.4f}", transform=ax.transAxes,
                color=st.INK, fontsize=st.pt(st.SIZE_BODY + 2), ha="center",
                va="bottom")


def window(configs, pad=0.12):
    """Tum karelerdeki cemberleri kapsayan, ortalanmis kare pencere."""
    pts = []
    for O, P, S, R4 in configs:
        pts += [O + R, O - R, [S + R4], [S - R4], P]
    pts = np.vstack(pts)
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    c, half = (lo + hi) / 2, (hi - lo).max() / 2 + pad
    return (c[0] - half, c[0] + half), (c[1] - half, c[1] + half)


def right_column(fig):
    col = st.Column(fig)
    col.title("Johnson teoremi",
              "Aynı yarıçaplı üç çember tek noktadan geçiyorsa")
    col.step(1, "Kurulum",
             ["Ortak nokta H başlangıç noktası olsun.",
              "Her merkez H'ye R uzaklıktadır."],
             [r"$|O_1| = |O_2| = |O_3| = R$"])
    col.step(2, "İkili kesişimler",
             ["H, O$_i$, X, O$_j$ kenarları R olan bir eşkenar dörtgen,",
              "bu yüzden diğer kesişim noktası X = O$_i$ + O$_j$."],
             [r"$A = O_1 + O_2, \quad B = O_2 + O_3, \quad C = O_3 + O_1$"])
    col.step(3, "Nokta yansıması",
             ["S = O$_1$ + O$_2$ + O$_3$ alınırsa her nokta S'den bir",
              "merkez çıkarılarak elde edilir."],
             [r"$A = S - O_3, \quad B = S - O_1, \quad C = S - O_2$"])
    col.step(4, "Sonuç",
             ["ABC üçgeni, O$_1$O$_2$O$_3$ üçgeninin S/2'ye göre yansımasıdır.",
              "Çevrel çemberi S merkezli ve R yarıçaplıdır."],
             [r"$|A - S| = |B - S| = |C - S| = R$"])
    return col


def main():
    O, P, S, R4 = solve(ANGLES_DEG)
    print(f"R      = {R}")
    print(f"R4     = {R4:.15f}")
    print(f"fark   = {abs(R4 - R):.2e}")
    print(f"S      = {S},  O1+O2+O3 = {O.sum(axis=0)}")

    fig = st.canvas()
    ax = st.panel(fig)
    draw_left(ax, O, P, S, R4, window([(O, P, S, R4)]))
    col = right_column(fig)
    col.y += 16
    col.note(f"Sayısal kontrol: R = {R:g},  R4 = {R4:.12f}")
    st.save_png(fig, OUT / "johnson-theorem.png")

    if "--no-gif" in sys.argv:
        return
    # Ucuncu merkez dondukce R4 degismez
    frames = 120
    sweep = ANGLES_DEG[2] + 45 * np.sin(np.linspace(0, 2 * np.pi, frames, endpoint=False))
    configs = [solve((ANGLES_DEG[0], ANGLES_DEG[1], a)) for a in sweep]
    lim = window(configs, pad=0.3)

    def update(i):
        draw_left(ax, *configs[i], lim, show_value=True)

    st.save_gif(fig, update, frames, OUT / "johnson-theorem.gif", fps=24)


if __name__ == "__main__":
    main()
