"""
Mở rộng mô hình hồi quy: thêm interaction DY × Bear (2022).

Kiểm định giả thuyết hành vi:
   H: Trong năm bear (2022), nhà đầu tư "chạy về cổ tức" (flight-to-quality)
      → DY effect tích cực và mạnh hơn so với năm bình thường.

Mô hình:
   Return_it = β₀ + β₁·DY + β₂·Bear + β₃·(DY × Bear) + γ·controls + ε

   β₁         = độ dốc DY trong năm bình thường
   β₁ + β₃    = độ dốc DY trong năm 2022
   β₃         = chênh lệch — KEY parameter, nếu sig dương → ủng hộ flight-to-quality

Output: results/interaction_results.txt
"""
import warnings
warnings.filterwarnings('ignore')
import pandas as pd
import numpy as np
import statsmodels.api as sm
from linearmodels.panel import PanelOLS

# ── Load data ───────────────────────────────────────────────────
df = pd.read_csv('data/merged_panel.csv')
df['Bear']      = (df['Year'] == 2022).astype(int)
df['DY_x_Bear'] = df['DY_pct'] * df['Bear']

cols = ['Ticker','Year','AnnualReturn_pct','DY_pct','Bear','DY_x_Bear',
        'SIZE','BM','ROE','LEV']
pdata = df[cols].dropna()

lines = []
def w(s=''): lines.append(s)
def sep(t=''):
    w('\n' + '='*70)
    if t: w(f'  {t}')
    w('='*70)

def report_ols(res, title, vars_show):
    w(f'\n  {title}')
    w(f'  n = {int(res.nobs)}   R² = {res.rsquared:.4f}   Adj-R² = {res.rsquared_adj:.4f}')
    w(f'  {"Biến":<14} {"β":>10} {"Std Err":>10} {"t":>8} {"p":>8}  Sig')
    w(f'  {"-"*60}')
    for nm in vars_show:
        if nm not in res.params.index: continue
        c, se = res.params[nm], res.bse[nm]
        t, p  = res.tvalues[nm], res.pvalues[nm]
        sig = '***' if p<.01 else '**' if p<.05 else '*' if p<.10 else ''
        w(f'  {nm:<14} {c:>10.4f} {se:>10.4f} {t:>8.3f} {p:>8.4f}  {sig}')

def report_panel(res, title, vars_show):
    w(f'\n  {title}')
    w(f'  n = {int(res.nobs)}   R²-within = {res.rsquared_within:.4f}')
    w(f'  {"Biến":<14} {"β":>10} {"Std Err":>10} {"t":>8} {"p":>8}  Sig')
    w(f'  {"-"*60}')
    for nm in vars_show:
        if nm not in res.params.index: continue
        c  = res.params[nm];  se = res.std_errors[nm]
        t  = res.tstats[nm];  p  = res.pvalues[nm]
        sig = '***' if p<.01 else '**' if p<.05 else '*' if p<.10 else ''
        w(f'  {nm:<14} {c:>10.4f} {se:>10.4f} {t:>8.3f} {p:>8.4f}  {sig}')

# ════════════════════════════════════════════════════════════════
# MÔ HÌNH 1 — POOLED OLS với interaction
# ════════════════════════════════════════════════════════════════
sep('MÔ HÌNH 1 — Pooled OLS với DY × Bear (robust HC3 SE)')

Y = pdata['AnnualReturn_pct'].values
X = sm.add_constant(pdata[['DY_pct','Bear','DY_x_Bear','SIZE','ROE','LEV']].astype(float))
res1 = sm.OLS(Y, X).fit(cov_type='HC3')
report_ols(res1, 'Pooled OLS — Return ~ DY + Bear + DY×Bear + SIZE + ROE + LEV',
           ['const','DY_pct','Bear','DY_x_Bear','SIZE','ROE','LEV'])

# Tính độ dốc trong từng regime
b_dy   = res1.params['DY_pct']
b_int  = res1.params['DY_x_Bear']
slope_normal = b_dy
slope_bear   = b_dy + b_int
w('')
w(f'  → Độ dốc DY trong NĂM BÌNH THƯỜNG (Bear=0): {slope_normal:+.3f}')
w(f'  → Độ dốc DY trong NĂM 2022 (Bear=1):       {slope_bear:+.3f}')
w(f'  → Chênh lệch (β₃):                          {b_int:+.3f}  (p = {res1.pvalues["DY_x_Bear"]:.4f})')

# ════════════════════════════════════════════════════════════════
# MÔ HÌNH 2 — PANEL FEM (entity FE) với interaction
# ════════════════════════════════════════════════════════════════
sep('MÔ HÌNH 2 — Panel FEM (entity FE, clustered SE) với DY × Bear')

pdata_pe = pdata.set_index(['Ticker','Year'])
Y_pe = pdata_pe['AnnualReturn_pct']
X_pe = sm.add_constant(pdata_pe[['DY_pct','Bear','DY_x_Bear','SIZE','ROE','LEV']].astype(float))
mod2 = PanelOLS(Y_pe, X_pe, entity_effects=True)
res2 = mod2.fit(cov_type='clustered', cluster_entity=True)
report_panel(res2,
    'Panel FEM (entity FE only — Bear thay vai trò time FE)',
    ['DY_pct','Bear','DY_x_Bear','SIZE','ROE','LEV'])

b_dy2  = res2.params['DY_pct']
b_int2 = res2.params['DY_x_Bear']
w('')
w(f'  → Độ dốc DY trong NĂM BÌNH THƯỜNG: {b_dy2:+.3f}')
w(f'  → Độ dốc DY trong NĂM 2022:        {b_dy2 + b_int2:+.3f}')
w(f'  → Chênh lệch (β₃):                  {b_int2:+.3f}  (p = {res2.pvalues["DY_x_Bear"]:.4f})')

# ════════════════════════════════════════════════════════════════
# MÔ HÌNH 3 — SUBSAMPLE: 2022 vs các năm còn lại
# ════════════════════════════════════════════════════════════════
sep('MÔ HÌNH 3 — SUBSAMPLE ANALYSIS')

d22 = pdata[pdata['Year']==2022].copy()
do  = pdata[pdata['Year']!=2022].copy()

# 3a — Chỉ 2022 (n=35)
Y22 = d22['AnnualReturn_pct'].values
X22 = sm.add_constant(d22[['DY_pct','SIZE','ROE','LEV']].astype(float))
res3a = sm.OLS(Y22, X22).fit(cov_type='HC3')
report_ols(res3a, '3a — Subsample CHỈ năm 2022 (bear)', ['const','DY_pct','SIZE','ROE','LEV'])

# 3b — Các năm khác (n=140)
Yo = do['AnnualReturn_pct'].values
Xo = sm.add_constant(do[['DY_pct','SIZE','ROE','LEV']].astype(float))
res3b = sm.OLS(Yo, Xo).fit(cov_type='HC3')
report_ols(res3b, '3b — Subsample các năm CÒN LẠI (2020,2021,2023,2024)',
           ['const','DY_pct','SIZE','ROE','LEV'])

# Correlation đơn giản theo năm
sep('Phụ lục — Pearson r(DY, Return) theo từng năm')
w(f'  {"Năm":<6} {"r":>8} {"p":>8} {"n":>6}')
w(f'  {"-"*36}')
from scipy import stats
for yr in sorted(pdata['Year'].unique()):
    sub = pdata[pdata['Year']==yr]
    r, p = stats.pearsonr(sub['DY_pct'], sub['AnnualReturn_pct'])
    sig = '***' if p<.01 else '**' if p<.05 else '*' if p<.10 else ''
    w(f'  {yr:<6} {r:>8.4f} {p:>8.4f} {len(sub):>6}  {sig}')

# ════════════════════════════════════════════════════════════════
# KẾT LUẬN
# ════════════════════════════════════════════════════════════════
sep('TỔNG KẾT')
w('')
w(f'  Pooled OLS:  β₃(DY×Bear) = {b_int:+.3f},  p = {res1.pvalues["DY_x_Bear"]:.4f}')
w(f'  Panel FEM:   β₃(DY×Bear) = {b_int2:+.3f},  p = {res2.pvalues["DY_x_Bear"]:.4f}')
w('')
w('  Ghi chú: *** p<0.01  ** p<0.05  * p<0.10')

# Save
out = '\n'.join(lines)
print(out)
with open('results/interaction_results.txt', 'w', encoding='utf-8') as f:
    f.write(out)
print('\nĐã lưu: results/interaction_results.txt')
