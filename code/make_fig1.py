# -*- coding: utf-8 -*-
"""Tạo Hình 1: đồ thị phân tán DY–Return (CAGR) từ dữ liệu vnstock thật."""
import pandas as pd, numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

s = pd.read_csv("../vnstock_summary.csv")
s["CAGR"] = ((1 + s["Total_Return_pct"] / 100) ** (1 / 5) - 1) * 100
x = s["DY_avg_pct"].values
y = s["CAGR"].values

# hồi quy tuyến tính
b, a = np.polyfit(x, y, 1)            # y = b*x + a
r = np.corrcoef(x, y)[0, 1]
xs = np.linspace(x.min(), x.max(), 100)

plt.rcParams["font.family"] = "Times New Roman"
fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=200)
ax.scatter(x, y, s=42, color="#1f4e79", edgecolor="white", linewidth=0.6, zorder=3)
ax.plot(xs, b * xs + a, color="#c00000", linewidth=1.8,
        label=f"Hồi quy: y = {b:.2f}x + {a:.2f}  (r = {r:.2f}; R² = {r**2:.3f})")

# nhãn các outlier tiêu biểu
for tk in ["DGC", "FPT", "DPM", "BMP", "VIC", "NVL", "VNM", "SAB"]:
    row = s[s.Ticker == tk]
    if len(row):
        ax.annotate(tk, (float(row.DY_avg_pct.iloc[0]), float(row.CAGR.iloc[0])),
                    textcoords="offset points", xytext=(5, 4),
                    fontsize=9, color="#404040")

ax.axhline(0, color="#999999", linewidth=0.7, linestyle="--")
ax.set_xlabel("Tỷ suất cổ tức bình quân DY (%)", fontsize=11)
ax.set_ylabel("Lợi suất kép bình quân năm — CAGR (%)", fontsize=11)
ax.set_title("Hình 1. Phân tán Tỷ suất cổ tức – Lợi suất 35 cổ phiếu HOSE/HNX, 2020–2024",
             fontsize=11, fontweight="bold")
ax.legend(fontsize=9, loc="upper left", frameon=False)
ax.grid(True, color="#e6e6e6", linewidth=0.6)
ax.set_axisbelow(True)
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig("fig1_scatter.png", bbox_inches="tight")
print("saved fig1_scatter.png  | n=%d r=%.4f slope=%.4f" % (len(x), r, b))
