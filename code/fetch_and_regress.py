"""
Bước 1: Pull SIZE, BM, ROE, LEV từ ratio_summary (quarter=5) cho 35 mã.
Bước 2: Merge với vnstock_panel.csv (DY, Annual Return).
Bước 3: Chạy OLS cross-section (n=35) và Panel FEM (n=175).
Xuất: fundamentals_panel.csv, regression_results.txt
"""
import warnings, os, time, sys
warnings.filterwarnings('ignore')
os.environ.setdefault('VNSTOCK_QUIET', '1')

import pandas as pd
import numpy as np
from vnstock import Vnstock

# ─── Danh sách 35 mã ───────────────────────────────────────────────────────
STOCKS = [
    ("HPG","HOSE","Thép"),("FPT","HOSE","Công nghệ"),("MWG","HOSE","Bán lẻ"),
    ("VNM","HOSE","Hàng tiêu dùng"),("MSN","HOSE","Hàng tiêu dùng"),
    ("VIC","HOSE","Tập đoàn đa ngành"),("GAS","HOSE","Năng lượng"),
    ("PLX","HOSE","Năng lượng"),("PNJ","HOSE","Bán lẻ"),
    ("REE","HOSE","Tiện ích"),("GMD","HOSE","Cảng biển"),
    ("DGC","HOSE","Hóa chất"),("DCM","HOSE","Phân bón"),
    ("DPM","HOSE","Phân bón"),("SAB","HOSE","Đồ uống"),
    ("BMP","HOSE","Nhựa"),("KDH","HOSE","Bất động sản"),
    ("NKG","HOSE","Thép"),("HSG","HOSE","Thép"),("POW","HOSE","Điện"),
    ("VCS","HNX","VLXD - Đá thạch anh"),("PVS","HNX","Dầu khí"),
    ("BVH","HOSE","Bảo hiểm"),("VJC","HOSE","Hàng không"),
    ("DXG","HOSE","Bất động sản"),("HVN","HOSE","Hàng không"),
    ("NVL","HOSE","Bất động sản"),("PVD","HOSE","Dầu khí"),
    ("VSC","HOSE","Cảng biển - Container"),("CSM","HOSE","Cao su - Săm lốp"),
    ("VCG","HOSE","Xây dựng"),("BCC","HNX","VLXD - Xi măng"),
    ("HT1","HOSE","VLXD - Xi măng"),("NT2","HOSE","Điện"),
    ("DRC","HOSE","Cao su - Săm lốp"),
]
assert len(STOCKS) == 35
YEARS = [2020, 2021, 2022, 2023, 2024]

FUND_PATH = "fundamentals_panel.csv"

# ─── Bước 1: Fetch fundamentals ──────────────────────────────────────────────
def fetch_fundamentals_all():
    if os.path.exists(FUND_PATH):
        done_df = pd.read_csv(FUND_PATH)
        done = set(done_df['Ticker'])
        rows = done_df.to_dict('records')
        print(f"Resume: đã có {len(done)} mã.")
    else:
        done, rows = set(), []

    todo = [(t, s, n) for t, s, n in STOCKS if t not in done]
    if not todo:
        print("Đã có đủ fundamentals, skip fetch.")
        return pd.DataFrame(rows)

    for i, (ticker, san, nganh) in enumerate(todo, 1):
        print(f"[{i}/{len(todo)}] {ticker} ...", end=' ', flush=True)
        try:
            st = Vnstock().stock(symbol=ticker, source='VCI')
            rs = st.company.ratio_summary()
            rs['year'] = rs['year'].astype(str)
            for y in YEARS:
                sub = rs[(rs['year'] == str(y)) & (rs['quarter'] == 5)]
                if len(sub) > 0:
                    r = sub.iloc[0]
                    mc   = float(r['market_cap'])    if pd.notna(r['market_cap']) and r['market_cap'] > 0 else np.nan
                    pb   = float(r['pb'])            if pd.notna(r['pb']) and float(r['pb']) > 0 else np.nan
                    roe  = float(r['roe'])           if pd.notna(r['roe']) else np.nan
                    lev  = float(r['debt_to_equity'])if pd.notna(r['debt_to_equity']) else np.nan
                else:
                    mc = pb = roe = lev = np.nan
                rows.append({
                    'Ticker': ticker, 'San': san, 'Nganh': nganh, 'Year': y,
                    'MarketCap': mc,
                    'SIZE': np.log(mc) if pd.notna(mc) else np.nan,
                    'PB':   pb,
                    'BM':   1/pb if pd.notna(pb) else np.nan,
                    'ROE':  roe * 100 if pd.notna(roe) else np.nan,   # → %
                    'LEV':  lev,
                })
            pd.DataFrame(rows).to_csv(FUND_PATH, index=False)
            print("OK")
        except Exception as e:
            print(f"ERROR: {e}")
        time.sleep(2.5)

    return pd.DataFrame(rows)


# ─── Bước 2: Merge và tính CAGR ─────────────────────────────────────────────
def build_merged():
    fund = pd.read_csv(FUND_PATH)
    panel = pd.read_csv("vnstock_panel.csv")
    merged = panel.merge(
        fund[['Ticker','Year','SIZE','BM','ROE','LEV','MarketCap','PB']],
        on=['Ticker','Year'], how='left'
    )
    merged.to_csv("merged_panel.csv", index=False)
    print(f"merged_panel.csv: {merged.shape}")

    # Cross-section: trung bình 5 năm + CAGR
    cross = (merged.groupby('Ticker')
             .agg(
                 San=('San','first'), Nganh=('Nganh','first'),
                 DY=('DY_pct','mean'),
                 SIZE=('SIZE','mean'),
                 BM=('BM','mean'),
                 ROE=('ROE','mean'),
                 LEV=('LEV','mean'),
             ).reset_index())

    # CAGR từ annual return
    def cagr(rows):
        rets = rows.dropna()
        if len(rets) == 0: return np.nan
        prod = np.prod(1 + rets/100)
        return (prod ** (1/len(rets)) - 1) * 100

    cagr_ser = merged.groupby('Ticker')['AnnualReturn_pct'].apply(cagr).rename('Return_CAGR')
    cross = cross.merge(cagr_ser, on='Ticker')
    cross.to_csv("crosssection.csv", index=False)
    print(f"crosssection.csv: {cross.shape}, valid rows: {cross.dropna().shape[0]}")
    return merged, cross


# ─── Bước 3: Regression ──────────────────────────────────────────────────────
def run_regressions(merged, cross):
    import statsmodels.api as sm
    from scipy import stats
    lines = []

    def sep(title=""):
        lines.append("\n" + "="*65)
        if title: lines.append(f"  {title}")
        lines.append("="*65)

    def ols_report(df, y_col, x_cols, label):
        d = df[[y_col] + x_cols].dropna()
        n = len(d)
        if n < len(x_cols) + 5:
            lines.append(f"  [SKIP] {label}: chỉ có {n} quan sát đủ dữ liệu.")
            return None
        Y = d[y_col].values
        X = sm.add_constant(d[x_cols].values)
        res = sm.OLS(Y, X).fit(cov_type='HC3')   # robust SE
        lines.append(f"\n  {label}  (n={n})")
        lines.append(f"  R² = {res.rsquared:.4f}   Adj-R² = {res.rsquared_adj:.4f}   F-stat = {res.fvalue:.2f}  (p={res.f_pvalue:.4f})")
        lines.append(f"  {'Biến':<18} {'Coef':>10} {'Std Err':>10} {'t':>8} {'p':>8} {'Sig'}")
        lines.append(f"  {'-'*65}")
        names = ['const'] + x_cols
        for nm, coef, se, tv, pv in zip(names, res.params, res.bse, res.tvalues, res.pvalues):
            sig = '***' if pv<.01 else '**' if pv<.05 else '*' if pv<.10 else ''
            lines.append(f"  {nm:<18} {coef:>10.4f} {se:>10.4f} {tv:>8.3f} {pv:>8.4f} {sig}")
        return res

    # ── A. CROSS-SECTION (n=35, baseline CAGR) ──────────────────────────────
    sep("A. HỒI QUY CROSS-SECTION (n=35, Return = CAGR 5 năm)")
    ols_report(cross, 'Return_CAGR', ['DY'], "Model 1 — Đơn biến (baseline)")
    ols_report(cross, 'Return_CAGR', ['DY','SIZE','BM','ROE','LEV'], "Model 2 — Đa biến (DY + SIZE + BM + ROE + LEV)")
    ols_report(cross, 'Return_CAGR', ['DY','SIZE','ROE','LEV'],      "Model 3 — Đa biến bỏ BM (nếu thiếu data)")

    # ── B. PANEL FEM (n=175, year fixed effects) ─────────────────────────────
    sep("B. HỒI QUY PANEL — FIXED EFFECTS (n≈175)")
    try:
        from linearmodels.panel import PanelOLS
        pdata = merged[['Ticker','Year','AnnualReturn_pct','DY_pct','SIZE','BM','ROE','LEV']].dropna()
        pdata = pdata.set_index(['Ticker','Year'])
        Y2 = pdata['AnnualReturn_pct']
        X2 = sm.add_constant(pdata[['DY_pct','SIZE','BM','ROE','LEV']])
        mod = PanelOLS(Y2, X2, entity_effects=True, time_effects=True)
        res2 = mod.fit(cov_type='clustered', cluster_entity=True)
        lines.append(f"\n  Panel FEM (entity+time FE, clustered SE)  n={len(pdata)}")
        lines.append(f"  R²-within = {res2.rsquared_within:.4f}")
        lines.append(f"  {'Biến':<18} {'Coef':>10} {'Std Err':>10} {'t':>8} {'p':>8} {'Sig'}")
        lines.append(f"  {'-'*65}")
        for nm, coef, se, tv, pv in zip(
            res2.params.index, res2.params, res2.std_errors, res2.tstats, res2.pvalues
        ):
            sig = '***' if pv<.01 else '**' if pv<.05 else '*' if pv<.10 else ''
            lines.append(f"  {nm:<18} {coef:>10.4f} {se:>10.4f} {tv:>8.3f} {pv:>8.4f} {sig}")
    except ImportError:
        lines.append("\n  [INFO] linearmodels không có — dùng statsmodels FE với dummy Ticker.")
        pdata = merged[['Ticker','Year','AnnualReturn_pct','DY_pct','SIZE','BM','ROE','LEV']].dropna()
        n_p = len(pdata)
        dummies = pd.get_dummies(pdata['Ticker'], drop_first=True)
        Xp = sm.add_constant(pd.concat([pdata[['DY_pct','SIZE','BM','ROE','LEV']], dummies], axis=1).astype(float))
        res_p = sm.OLS(pdata['AnnualReturn_pct'], Xp).fit(cov_type='HC3')
        coef_main = ['const','DY_pct','SIZE','BM','ROE','LEV']
        lines.append(f"\n  Panel FEM via OLS+dummies  (n={n_p})")
        lines.append(f"  R² = {res_p.rsquared:.4f}   Adj-R² = {res_p.rsquared_adj:.4f}")
        lines.append(f"  {'Biến':<18} {'Coef':>10} {'Std Err':>10} {'t':>8} {'p':>8} {'Sig'}")
        lines.append(f"  {'-'*65}")
        for nm in coef_main:
            if nm not in res_p.params.index: continue
            coef = res_p.params[nm]; se = res_p.bse[nm]
            tv = res_p.tvalues[nm]; pv = res_p.pvalues[nm]
            sig = '***' if pv<.01 else '**' if pv<.05 else '*' if pv<.10 else ''
            lines.append(f"  {nm:<18} {coef:>10.4f} {se:>10.4f} {tv:>8.3f} {pv:>8.4f} {sig}")

    sep()
    lines.append("  Ghi chú: *** p<0.01  ** p<0.05  * p<0.10  (robust SE)")
    txt = "\n".join(lines)
    print(txt)
    with open("regression_results.txt", "w", encoding="utf-8") as f:
        f.write(txt)
    print("\nĐã lưu: regression_results.txt")


# ─── MAIN ────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("=== BƯỚC 1: FETCH FUNDAMENTALS ===")
    fetch_fundamentals_all()
    print("\n=== BƯỚC 2: MERGE DATA ===")
    merged, cross = build_merged()
    print("\n=== BƯỚC 3: REGRESSION ===")
    run_regressions(merged, cross)
