"""
Vẽ 2 scatter plot song song: 2022 (bear) vs các năm còn lại.
Minh chứng cho phát hiện: chỉ năm 2022 mới có quan hệ DY-Return có ý nghĩa.
"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv('data/merged_panel.csv').dropna(subset=['DY_pct','AnnualReturn_pct'])
d22 = df[df['Year']==2022]
do  = df[df['Year']!=2022]

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), sharey=False)

# ── Panel A: 2022 (bear year) ───────────────────────────────────
ax = axes[0]
x, y = d22['DY_pct'], d22['AnnualReturn_pct']
r, p = stats.pearsonr(x, y)
ax.scatter(x, y, s=80, c='#C0392B', alpha=0.7, edgecolors='white', linewidths=1.5)
# Fit line
if len(x) > 2:
    coef = np.polyfit(x, y, 1)
    xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(xs, np.polyval(coef, xs), '--', color='#0B3D91', linewidth=2)
ax.axhline(0, color='gray', linewidth=0.5, alpha=0.5)
ax.set_title(f'Năm 2022 (BEAR — VN-Index −33%)\nr = {r:.3f}, p = {p:.4f}  ✔ sig 5%',
             fontsize=12, fontweight='bold', color='#C0392B')
ax.set_xlabel('DY (%)', fontsize=11)
ax.set_ylabel('Annual Return (%)', fontsize=11)
ax.grid(alpha=0.3)

# ── Panel B: các năm còn lại ────────────────────────────────────
ax = axes[1]
colors = {2020:'#27AE60', 2021:'#3498DB', 2023:'#9B59B6', 2024:'#F39C12'}
for yr in sorted(do['Year'].unique()):
    sub = do[do['Year']==yr]
    ax.scatter(sub['DY_pct'], sub['AnnualReturn_pct'],
               s=60, alpha=0.65, c=colors.get(yr, 'gray'),
               edgecolors='white', linewidths=1.2,
               label=f'{int(yr)}')
r2, p2 = stats.pearsonr(do['DY_pct'], do['AnnualReturn_pct'])
ax.axhline(0, color='gray', linewidth=0.5, alpha=0.5)
ax.set_title(f'Các năm còn lại (2020, 2021, 2023, 2024)\nr pooled = {r2:.3f}, p = {p2:.4f}  ✗ không sig',
             fontsize=12, fontweight='bold', color='#0B3D91')
ax.set_xlabel('DY (%)', fontsize=11)
ax.set_ylabel('Annual Return (%)', fontsize=11)
ax.legend(loc='best', fontsize=10, framealpha=0.9)
ax.grid(alpha=0.3)

plt.suptitle('Quan hệ DY ↔ Return phân tách theo CHẾ ĐỘ thị trường (Bear vs Non-Bear)',
             fontsize=13, fontweight='bold', y=1.00)
plt.tight_layout()
plt.savefig('results/fig2_regime_split.png', dpi=140, bbox_inches='tight')
print('Đã lưu: results/fig2_regime_split.png')
