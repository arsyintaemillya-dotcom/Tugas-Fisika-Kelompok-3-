"""
Simulasi Gerak Melingkar Beraturan (GMB)
Tugas Fisika Dasar I - TI-B

Cara pakai:
    python gerak_melingkar.py                 -> program menanyakan angka input
    python gerak_melingkar.py --r 2 --m 0.5 --f 0.5
    python gerak_melingkar.py --simpan        -> simpan animasi jadi GIF (tanpa jendela)

Input  : jari-jari (r), massa (m), frekuensi (f)
Output : periode, kecepatan sudut, kecepatan linear, percepatan sentripetal,
         gaya sentripetal + animasi simulasi beserta grafik posisinya.
"""

import argparse
import math
import sys

import matplotlib

if "--simpan" in sys.argv:
    matplotlib.use("Agg")  # tanpa jendela, langsung simpan file

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.collections import LineCollection
from matplotlib.patches import Arc, Circle


# ----------------------------------------------------------------------
# 1. PERHITUNGAN FISIKA
# ----------------------------------------------------------------------
def hitung(r, m, f):
    """Hitung semua besaran GMB dari r (m), m (kg), f (Hz)."""
    T = 1 / f                       # periode (s)
    omega = 2 * math.pi * f         # kecepatan sudut (rad/s)
    v = omega * r                   # kecepatan linear (m/s)
    a_s = omega ** 2 * r            # percepatan sentripetal (m/s^2)
    F_s = m * a_s                   # gaya sentripetal (N)
    keliling = 2 * math.pi * r      # jarak tempuh 1 putaran (m)
    return {
        "r": r, "m": m, "f": f, "T": T, "omega": omega,
        "v": v, "a_s": a_s, "F_s": F_s, "keliling": keliling,
        "rpm": f * 60,
    }


def cetak_hasil(h):
    print("\n" + "=" * 52)
    print("        HASIL PERHITUNGAN GERAK MELINGKAR")
    print("=" * 52)
    print(f" Jari-jari (r)              : {h['r']:.2f} m")
    print(f" Massa (m)                  : {h['m']:.2f} kg")
    print(f" Frekuensi (f)              : {h['f']:.2f} Hz  ({h['rpm']:.1f} rpm)")
    print("-" * 52)
    print(f" Periode (T = 1/f)          : {h['T']:.3f} s")
    print(f" Kecepatan sudut (w = 2.pi.f): {h['omega']:.3f} rad/s")
    print(f" Kecepatan linear (v = w.r) : {h['v']:.3f} m/s")
    print(f" Percepatan sentripetal     : {h['a_s']:.3f} m/s^2   (a = w^2.r)")
    print(f" Gaya sentripetal (F = m.a) : {h['F_s']:.3f} N")
    print(f" Keliling lintasan (2.pi.r) : {h['keliling']:.3f} m")
    print("=" * 52 + "\n")


# ----------------------------------------------------------------------
# 2. INPUT
# ----------------------------------------------------------------------
def minta_angka(teks, default, minimal=1e-6):
    while True:
        s = input(f"{teks} [default {default}]: ").strip()
        if s == "":
            return default
        try:
            x = float(s.replace(",", "."))
            if x < minimal:
                print("  Nilai harus lebih besar dari 0, coba lagi.")
                continue
            return x
        except ValueError:
            print("  Masukkan angka yang valid ya.")


def ambil_input():
    p = argparse.ArgumentParser(description="Simulasi Gerak Melingkar Beraturan")
    p.add_argument("--r", type=float, help="jari-jari (m)")
    p.add_argument("--m", type=float, help="massa benda (kg)")
    p.add_argument("--f", type=float, help="frekuensi (Hz)")
    p.add_argument("--simpan", action="store_true", help="simpan animasi ke GIF")
    a = p.parse_args()

    print("\n=== SIMULASI GERAK MELINGKAR BERATURAN ===")
    r = a.r if a.r else minta_angka("Jari-jari lintasan r (meter)", 2.0)
    m = a.m if a.m else minta_angka("Massa benda m (kg)", 0.5)
    f = a.f if a.f else minta_angka("Frekuensi f (putaran per detik / Hz)", 0.5)
    return r, m, f, a.simpan


# ----------------------------------------------------------------------
# 3. SIMULASI / ANIMASI
# ----------------------------------------------------------------------
BG = "#0b1020"
PANEL = "#141b34"
CYAN = "#4cc9f0"
PINK = "#f72585"
GREEN = "#80ed99"
YELLOW = "#ffd166"
WHITE = "#e8ecf8"


def simulasi(h, simpan=False):
    r, omega, T = h["r"], h["omega"], h["T"]
    n_putaran = 2
    durasi = n_putaran * T
    fps = 30
    n_frame = max(2, int(durasi * fps))
    t_arr = np.linspace(0, durasi, n_frame)

    plt.style.use("dark_background")
    fig = plt.figure(figsize=(14, 8), facecolor=BG)
    try:
        fig.canvas.manager.set_window_title("Simulasi Gerak Melingkar")
    except Exception:
        pass
    fig.suptitle("SIMULASI GERAK MELINGKAR BERATURAN", color=WHITE,
                 fontsize=18, fontweight="bold", y=0.97)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.5, 1], height_ratios=[1, 1.1],
                          left=0.04, right=0.98, top=0.91, bottom=0.07,
                          wspace=0.12, hspace=0.32)

    # --- Panel utama: lintasan (lingkaran besar, selalu di tengah) ---
    ax = fig.add_subplot(gs[:, 0], facecolor=PANEL)
    lim = r * 1.45
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("x (m)", color=WHITE)
    ax.set_ylabel("y (m)", color=WHITE)
    ax.grid(alpha=0.12)

    # hiasan: cincin, garis sudut tiap 30 derajat, label derajat
    for k in (0.33, 0.66):
        ax.add_patch(Circle((0, 0), r * k, fill=False, ec=WHITE, lw=0.6, alpha=0.12))
    for d in range(0, 360, 30):
        rad = math.radians(d)
        ax.plot([0, r * math.cos(rad)], [0, r * math.sin(rad)],
                color=WHITE, lw=0.6, alpha=0.10)
        ax.text(r * 1.14 * math.cos(rad), r * 1.14 * math.sin(rad), f"{d}°",
                color=WHITE, alpha=0.55, fontsize=8, ha="center", va="center")
    ax.add_patch(Circle((0, 0), r, fill=False, ec=CYAN, lw=1.8, ls="--", alpha=0.55))
    ax.plot(0, 0, "o", color=YELLOW, ms=9, zorder=6)

    trail = LineCollection([], linewidths=5, zorder=3, capstyle="round")
    ax.add_collection(trail)
    jari, = ax.plot([], [], color=WHITE, lw=1.2, alpha=0.5, zorder=2)
    glow, = ax.plot([], [], "o", color=PINK, ms=48, alpha=0.18, zorder=4)
    bola, = ax.plot([], [], "o", color=PINK, ms=26, mec="white", mew=1.8, zorder=5)
    busur = Arc((0, 0), r * 0.5, r * 0.5, theta1=0, theta2=0, color=YELLOW, lw=2.2)
    ax.add_patch(busur)
    teks_sudut = ax.text(0, 0, "", color=YELLOW, fontsize=11, fontweight="bold",
                         ha="center", va="center")

    # bayangan proyeksi bola ke sumbu x dan y
    lx, = ax.plot([], [], "--", color=CYAN, lw=0.9, alpha=0.4)
    ly, = ax.plot([], [], "--", color=YELLOW, lw=0.9, alpha=0.4)
    px, = ax.plot([], [], "o", color=CYAN, ms=9, zorder=6)
    py, = ax.plot([], [], "o", color=YELLOW, ms=9, zorder=6)

    skala = r * 0.5  # panjang panah (tampilan saja)
    panah_v = ax.annotate("", xy=(0, 0), xytext=(0, 0), zorder=7,
                          arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=3,
                                          mutation_scale=22))
    panah_a = ax.annotate("", xy=(0, 0), xytext=(0, 0), zorder=7,
                          arrowprops=dict(arrowstyle="-|>", color=PINK, lw=3,
                                          mutation_scale=22))
    teks_v = ax.text(0, 0, "v", color=GREEN, fontsize=15, fontweight="bold",
                     ha="center", va="center", zorder=8)
    teks_a = ax.text(0, 0, "F$_s$", color="#ff6fae", fontsize=14, fontweight="bold",
                     ha="center", va="center", zorder=8)
    ax.plot([], [], color=GREEN, lw=3, label="kecepatan linear (v): menyinggung lintasan")
    ax.plot([], [], color=PINK, lw=3, label="gaya / percepatan sentripetal: menuju pusat")
    ax.legend(loc="upper center", fontsize=9, facecolor=BG, edgecolor="none",
              bbox_to_anchor=(0.5, 1.0), ncol=1)

    # --- Grafik x(t) dan y(t) ---
    ax2 = fig.add_subplot(gs[0, 1], facecolor=PANEL)
    ax2.plot(t_arr, r * np.cos(omega * t_arr), color=CYAN, lw=1, alpha=0.3)
    ax2.plot(t_arr, r * np.sin(omega * t_arr), color=YELLOW, lw=1, alpha=0.3)
    gx, = ax2.plot([], [], color=CYAN, lw=2.2, label="x = r cos(wt)")
    gy, = ax2.plot([], [], color=YELLOW, lw=2.2, label="y = r sin(wt)")
    tx, = ax2.plot([], [], "o", color=CYAN)
    ty, = ax2.plot([], [], "o", color=YELLOW)
    ax2.set_xlim(0, durasi)
    ax2.set_ylim(-r * 1.25, r * 1.25)
    ax2.set_title("Proyeksi gerak = getaran harmonik", color=WHITE, fontsize=11)
    ax2.set_xlabel("t (s)", color=WHITE)
    ax2.set_ylabel("posisi (m)", color=WHITE)
    ax2.legend(fontsize=8, facecolor=BG, edgecolor="none", loc="upper right", ncol=2)
    ax2.grid(alpha=0.15)

    # --- Panel data live ---
    ax3 = fig.add_subplot(gs[1, 1], facecolor=PANEL)
    ax3.set_xticks([])
    ax3.set_yticks([])
    for sp in ax3.spines.values():
        sp.set_visible(False)
    ax3.set_title("Data real-time", color=WHITE, fontsize=11)
    ringkas = (
        f"INPUT\n r = {h['r']:.2f} m\n m = {h['m']:.2f} kg\n f = {h['f']:.2f} Hz\n\n"
        f"HASIL\n T   = {h['T']:.3f} s\n w   = {h['omega']:.3f} rad/s\n"
        f" v   = {h['v']:.3f} m/s\n a_s = {h['a_s']:.3f} m/s^2\n"
        f" F_s = {h['F_s']:.3f} N"
    )
    ax3.text(0.04, 0.95, ringkas, va="top", ha="left", color=WHITE,
             fontsize=10.5, family="monospace", transform=ax3.transAxes,
             linespacing=1.25)
    info = ax3.text(0.52, 0.95, "", va="top", ha="left", color=YELLOW,
                    fontsize=10.5, family="monospace", transform=ax3.transAxes,
                    linespacing=1.25)

    ekor = max(2, int(T * fps * 0.6))  # panjang ekor = 0,6 putaran

    def update(i):
        t = t_arr[i]
        th = omega * t
        c, s = math.cos(th), math.sin(th)
        x, y = r * c, r * s

        jari.set_data([0, x], [0, y])
        bola.set_data([x], [y])
        glow.set_data([x], [y])

        # ekor memudar
        mulai = max(0, i - ekor)
        ts = omega * t_arr[mulai:i + 1]
        if len(ts) >= 2:
            pts = np.column_stack([r * np.cos(ts), r * np.sin(ts)])
            segs = np.stack([pts[:-1], pts[1:]], axis=1)
            al = np.linspace(0.0, 0.9, len(segs))
            trail.set_segments(segs)
            trail.set_color([(0.30, 0.79, 0.94, a) for a in al])
        else:
            trail.set_segments([])

        # proyeksi ke sumbu
        b = lim * 0.97
        lx.set_data([x, x], [y, -b])
        ly.set_data([x, -b], [y, y])
        px.set_data([x], [-b])
        py.set_data([-b], [y])

        # vektor kecepatan (tangensial) & gaya sentripetal (menuju pusat)
        vx, vy = -s, c
        panah_v.xy = (x + vx * skala, y + vy * skala)
        panah_v.set_position((x, y))
        panah_a.xy = (x - c * skala, y - s * skala)
        panah_a.set_position((x, y))
        teks_v.set_position((x + vx * skala * 1.25, y + vy * skala * 1.25))
        teks_a.set_position((x - c * skala * 0.6 + s * 0.22 * r,
                             y - s * skala * 0.6 - c * 0.22 * r))

        # busur sudut
        sudut = math.degrees(th) % 360
        busur.theta2 = sudut
        busur.set_visible(sudut > 1)
        mid = math.radians(sudut / 2)
        teks_sudut.set_position((0.36 * r * math.cos(mid), 0.36 * r * math.sin(mid)))
        teks_sudut.set_text(f"{sudut:.0f}°")

        # grafik
        gx.set_data(t_arr[:i + 1], r * np.cos(omega * t_arr[:i + 1]))
        gy.set_data(t_arr[:i + 1], r * np.sin(omega * t_arr[:i + 1]))
        tx.set_data([t], [x])
        ty.set_data([t], [y])

        info.set_text(
            f"WAKTU\n t = {t:5.2f} s\n\nPOSISI\n x = {x:6.2f} m\n y = {y:6.2f} m\n\n"
            f"SUDUT\n {sudut:5.1f} derajat\n\nPUTARAN\n {th / (2 * math.pi):4.2f} kali"
        )
        return (jari, trail, glow, bola, gx, gy, tx, ty, info)

    anim = FuncAnimation(fig, update, frames=n_frame, interval=1000 / fps,
                         blit=False, repeat=True)

    if simpan:
        nama = "simulasi_gerak_melingkar.gif"
        print(f"Menyimpan animasi ke {nama} ...")
        anim.save(nama, writer=PillowWriter(fps=fps), dpi=70)
        print("Selesai!")
    else:
        plt.show()
    return anim


# ----------------------------------------------------------------------
if __name__ == "__main__":
    r, m, f, simpan = ambil_input()
    hasil = hitung(r, m, f)
    cetak_hasil(hasil)
    simulasi(hasil, simpan)
