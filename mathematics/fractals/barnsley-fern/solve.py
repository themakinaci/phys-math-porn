"""Barnsley egreltiotu: dort afin donusumden olusan bir yinelemeli fonksiyon
sistemi (IFS) ve kaos oyunu.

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

N = 200_000
SEED = 2026

#            a      b      c      d     e     f      p
MAPS = np.array([
    [0.00,  0.00,  0.00, 0.16, 0.0, 0.00, 0.01],   # sap
    [0.85,  0.04, -0.04, 0.85, 0.0, 1.60, 0.85],   # bir sonraki, kucuk yaprak
    [0.20, -0.26,  0.23, 0.22, 0.0, 1.60, 0.07],   # sol ilk yaprakcik
    [-0.15, 0.28,  0.26, 0.24, 0.0, 0.44, 0.07],   # sag ilk yaprakcik
])


def chaos_game(n=N, seed=SEED):
    rng = np.random.default_rng(seed)
    k = rng.choice(len(MAPS), size=n, p=MAPS[:, 6])
    pts = np.empty((n, 2))
    x = y = 0.0
    for i in range(n):
        a, b, c, d, e, f, _ = MAPS[k[i]]
        x, y = a * x + b * y + e, c * x + d * y + f
        pts[i] = x, y
    return pts, k


def setup_left(ax, pts):
    ax.set_aspect("equal")
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    c, half = (lo + hi) / 2, (hi - lo).max() / 2 * 1.04
    ax.set_xlim(c[0] - half, c[0] + half)
    ax.set_ylim(c[1] - half, c[1] + half)
    return ax.scatter([], [], s=0.15, c=st.INK, marker=".", linewidths=0)


def fmt(v):
    return "0" if v == 0 else f"{v:.2f}".replace("-", "−")


def right_column(fig):
    col = st.Column(fig)
    col.title("Barnsley eğreltiotu", "Dört afin dönüşüm ve rastgele seçim")
    col.step(1, "Afin dönüşüm",
             ["Her dönüşüm noktayı döndürür, ölçekler ve kaydırır."],
             [r"$x' = a\,x + b\,y + e$",
              r"$y' = c\,x + d\,y + f$"])
    col.step(2, "Katsayılar", [])
    xs = [col.x0 + 30 + 62 * j for j in range(8)]
    col.y += st.SIZE_SMALL + 14
    for j, h in enumerate(["", "a", "b", "c", "d", "e", "f", "p"]):
        st.text(fig, xs[j] + 50, col.y, f"${h}$" if h else "", st.SIZE_BODY,
                st.MUTED, ha="right")
    for i, row in enumerate(MAPS, 1):
        col.y += st.SIZE_BODY + 10
        st.text(fig, xs[0] + 50, col.y, f"$f_{i}$", st.SIZE_BODY, st.MUTED, ha="right")
        for j, v in enumerate(row, 1):
            st.text(fig, xs[j] + 50, col.y, fmt(v), st.SIZE_BODY, ha="right")
    col.step(3, "Kaos oyunu",
             ["Her adımda bir dönüşüm p olasılığıyla seçilir",
              "ve bir önceki noktaya uygulanır."])
    col.step(4, "Sonuç",
             ["Noktalar, dört dönüşümün birlikte değiştirmediği",
              "kümeye (çekiciye) yerleşir: eğreltiotunun kendisi."],
             [r"$F = f_1(F) \cup f_2(F) \cup f_3(F) \cup f_4(F)$"])
    return col


def main():
    pts, k = chaos_game()
    counts = np.bincount(k, minlength=4)
    print(f"nokta sayisi: {N}, tohum: {SEED}")
    print("donusum basina secim:", dict(zip(["f1", "f2", "f3", "f4"], counts.tolist())))
    print(f"x araligi: {pts[:, 0].min():.3f} .. {pts[:, 0].max():.3f}")
    print(f"y araligi: {pts[:, 1].min():.3f} .. {pts[:, 1].max():.3f}")

    fig = st.canvas()
    ax = st.panel(fig)
    sc = setup_left(ax, pts)
    sc.set_offsets(pts)
    col = right_column(fig)
    col.y += 16
    col.note(f"{N:,} nokta".replace(",", "\u2009") + f", sabit tohum {SEED}")
    st.save_png(fig, OUT / "barnsley-fern.png")

    if "--no-gif" in sys.argv:
        return
    frames = 90
    sizes = np.unique(np.geomspace(50, N, frames).astype(int))
    x0, _, x1, y1 = st.LEFT
    label = st.text(fig, (x0 + x1) / 2, y1 + 45, "", st.SIZE_BODY + 2, ha="center")
    sc.set_sizes([0.6])

    def update(i):
        n = sizes[i]
        sc.set_offsets(pts[:n])
        sc.set_sizes([max(0.15, 4.0 / np.sqrt(n / 50))])
        label.set_text(f"n = {n:,}".replace(",", "\u2009"))

    st.save_gif(fig, update, len(sizes), OUT / "barnsley-fern.gif", fps=20)


if __name__ == "__main__":
    main()
