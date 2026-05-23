"""
Verify Codex findings:
1. Lagged DY model: DY_{t-1} → Return_t
2. Correlation matrix + VIF cho ROE-LEV (Codex báo r=-0.92)
3. Winsorization robustness
"""
import warnings; warnings.filterwarnings('ignore')
import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import variance_inflation_factor
from linearmodels.panel import PanelOLS

df = pd.read_csv('data/merged_panel.csv')

# ────────────────────────────────────────────────────────────────
# 1. CORRELATION MATRIX + VIF
# ────────────────────────────────────────────────────────────────
print('='*70)
print('1. CORRELATION MATRIX (panel pooled, n=172)')
print('='*70)
cols = ['DY_pct','SIZE','BM','ROE','LEV']
panel = df[cols].dropna()
corr = panel.corr().round(3)
print(corr.to_string())

print('\n' + '='*70)
print('   CORRELATION MATRIX (cross-section avg, n=35)')
print('='*70)
cross = df.groupby('Ticker')[cols].mean().dropna()
print(cross.corr().round(3).to_string())

print('\n' + '='*70)
print('   VIF — Panel pooled')
print('='*70)
X = sm.add_constant(panel)
for i, c in enumerate(X.columns):
    if c == 'const': continue
    vif = variance_inflation_factor(X.values, i)
    print(f'  {c:<10}  VIF = {vif:6.3f}')

print('\n   VIF — Cross-section avg')
X2 = sm.add_constant(cross)
for i, c in enumerate(X2.columns):
    if c == 'const': continue
    vif = variance_inflation_factor(X2.values, i)
    print(f'  {c:<10}  VIF = {vif:6.3f}')

# ────────────────────────────────────────────────────────────────
# 2. LAGGED DY MODEL
# ────────────────────────────────────────────────────────────────
print('\n' + '='*70)
print('2. LAGGED DY MODEL: DY_{t-1} → Return_t')
print('='*70)

df_sorted = df.sort_values(['Ticker','Year']).reset_index(drop=True)
df_sorted['DY_lag']   = df_sorted.groupby('Ticker')['DY_pct'].shift(1)
df_sorted['SIZE_lag'] = df_sorted.groupby('Ticker')['SIZE'].shift(1)
df_sorted['ROE_lag']  = df_sorted.groupby('Ticker')['ROE'].shift(1)
df_sorted['LEV_lag']  = df_sorted.groupby('Ticker')['LEV'].shift(1)

pdata = df_sorted[['Ticker','Year','AnnualReturn_pct','DY_lag','SIZE_lag','ROE_lag','LEV_lag']].dropna()
print(f'   n = {len(pdata)} (137 = 35 firms × 4 lag years − HVN missing)')

# 2a. Panel FEM
pdata_pe = pdata.set_index(['Ticker','Year'])
Y = pdata_pe['AnnualReturn_pct']
X = sm.add_constant(pdata_pe[['DY_lag','SIZE_lag','ROE_lag','LEV_lag']].astype(float))
mod = PanelOLS(Y, X, entity_effects=True, time_effects=True)
res = mod.fit(cov_type='clustered', cluster_entity=True)
print('\n   Panel FEM (entity + time FE, clustered SE):')
print(f'   R²-within = {res.rsquared_within:.4f}')
print(f'   {"Biến":<12} {"β":>10} {"SE":>10} {"t":>8} {"p":>8}  Sig')
print('   ' + '-'*55)
for nm in ['DY_lag','SIZE_lag','ROE_lag','LEV_lag']:
    if nm not in res.params.index: continue
    c, se = res.params[nm], res.std_errors[nm]
    t, p  = res.tstats[nm], res.pvalues[nm]
    sig = '***' if p<.01 else '**' if p<.05 else '*' if p<.10 else ''
    print(f'   {nm:<12} {c:>10.4f} {se:>10.4f} {t:>8.3f} {p:>8.4f}  {sig}')

# 2b. Pooled OLS
print('\n   Pooled OLS (HC3 robust SE):')
X_pool = sm.add_constant(pdata[['DY_lag','SIZE_lag','ROE_lag','LEV_lag']].astype(float))
res_p = sm.OLS(pdata['AnnualReturn_pct'].values, X_pool).fit(cov_type='HC3')
print(f'   R² = {res_p.rsquared:.4f}')
for nm in ['DY_lag','SIZE_lag','ROE_lag','LEV_lag']:
    if nm not in res_p.params.index: continue
    c, se = res_p.params[nm], res_p.bse[nm]
    t, p  = res_p.tvalues[nm], res_p.pvalues[nm]
    sig = '***' if p<.01 else '**' if p<.05 else '*' if p<.10 else ''
    print(f'   {nm:<12} {c:>10.4f} {se:>10.4f} {t:>8.3f} {p:>8.4f}  {sig}')

# ────────────────────────────────────────────────────────────────
# 3. WINSORIZED MODEL (5/95)
# ────────────────────────────────────────────────────────────────
print('\n' + '='*70)
print('3. WINSORIZED 5/95 — Panel FEM với DY, SIZE, ROE, LEV')
print('='*70)
from scipy.stats import mstats

panel_w = df[['Ticker','Year','AnnualReturn_pct','DY_pct','SIZE','ROE','LEV']].dropna().copy()
for col in ['AnnualReturn_pct','DY_pct','SIZE','ROE','LEV']:
    panel_w[col] = mstats.winsorize(panel_w[col], limits=[0.05, 0.05])

pw = panel_w.set_index(['Ticker','Year'])
Yw = pw['AnnualReturn_pct']
Xw = sm.add_constant(pw[['DY_pct','SIZE','ROE','LEV']].astype(float))
modw = PanelOLS(Yw, Xw, entity_effects=True, time_effects=True)
resw = modw.fit(cov_type='clustered', cluster_entity=True)
print(f'   n = {len(pw)}   R²-within = {resw.rsquared_within:.4f}')
for nm in ['DY_pct','SIZE','ROE','LEV']:
    if nm not in resw.params.index: continue
    c, se = resw.params[nm], resw.std_errors[nm]
    t, p  = resw.tstats[nm], resw.pvalues[nm]
    sig = '***' if p<.01 else '**' if p<.05 else '*' if p<.10 else ''
    print(f'   {nm:<10} {c:>10.4f} {se:>10.4f} {t:>8.3f} {p:>8.4f}  {sig}')

print('\nDONE.')
