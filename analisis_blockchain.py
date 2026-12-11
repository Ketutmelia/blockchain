"""
Analisis Ekosistem, Adopsi Nasional, dan Keamanan Siber Blockchain
Skrip Pengolahan Data & Visualisasi — Pengantar Teknologi Informasi
"""

import matplotlib.pyplot as plt
import numpy as np


def buat_grafik_pasar_blockchain():
    years = ["2025\n(Aktual)", "2026\n(Proyeksi)", "2034\n(Proyeksi)"]
    values = [31.18, 47.96, 577.36]
    colors = ["#80CBC4", "#26A69A", "#00695C"]

    fig, ax = plt.subplots(figsize=(6.8, 4.0), dpi=200)
    bars = ax.bar(years, values, color=colors, width=0.45)
    ax.set_ylim(0, 660)
    ax.set_ylabel("Nilai Pasar (USD Miliar)", fontweight="bold")
    ax.set_title("Pertumbuhan Pasar Teknologi Blockchain Global (2025–2034)", fontweight="bold")
    ax.grid(axis="y", linestyle="--", alpha=0.5)

    for bar, val in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 14, f"${val:.2f}B", ha="center", fontweight="bold")

    plt.tight_layout()
    plt.savefig("chart_blockchain_market.png", dpi=200)
    plt.close()


def buat_grafik_keamanan_blockchain():
    kategori = [
        "Eksploitasi Kode\n(TRM Labs 2025)",
        "Serangan Infrastruktur\n(TRM Labs 2025)",
        "Logika Protokol DeFi\n(Immunefi 2025)",
        "Di Luar Cakupan Audit\n(H1 2026)",
    ]
    persen = [12.1, 76.0, 89.0, 94.4]
    colors = ["#B2DFDB", "#4DB6AC", "#00897B", "#004D40"]

    y_pos = np.arange(len(kategori))
    fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
    bars = ax.barh(y_pos, persen, color=colors, height=0.52)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(kategori, fontweight="bold")
    ax.set_xlim(0, 108)
    ax.set_xlabel("Persentase Nilai Kerugian (%)", fontweight="bold")
    ax.set_title("Profil Penyebab Kerugian Keamanan Siber Blockchain", fontweight="bold")
    ax.grid(axis="x", linestyle="--", alpha=0.5)

    for bar, val in zip(bars, persen):
        ax.text(val + 1.5, bar.get_y() + bar.get_height() / 2, f"{val:.1f}%", va="center", fontweight="bold")

    plt.tight_layout()
    plt.savefig("chart_blockchain_security.png", dpi=200)
    plt.close()


if __name__ == "__main__":
    buat_grafik_pasar_blockchain()
    buat_grafik_keamanan_blockchain()
    print("Visualisasi Blockchain berhasil dibuat.")