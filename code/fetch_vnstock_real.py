"""
Pull data THẬT từ vnstock cho 35 cổ phiếu HOSE/HNX phi tài chính.
- DY (annual) lấy từ ratio_summary (quarter=5 là annual TTM).
- Total Return tính từ giá đóng cửa đã điều chỉnh (đầu 2020 → cuối 2024).
- Xuất ra CSV để bước tiếp theo build Excel.
"""
import sys, warnings, time, os
warnings.filterwarnings('ignore')
os.environ.setdefault('VNSTOCK_QUIET', '1')

import pandas as pd
import numpy as np
from vnstock import Vnstock

STOCKS = [
    # 35 mã ĐÚNG theo scatter plot của nhóm
    ("HPG","HOSE","Thép"),
    ("FPT","HOSE","Công nghệ"),
    ("MWG","HOSE","Bán lẻ"),
    ("VNM","HOSE","Hàng tiêu dùng"),
    ("MSN","HOSE","Hàng tiêu dùng"),
    ("VIC","HOSE","Tập đoàn đa ngành"),
    ("GAS","HOSE","Năng lượng"),
    ("PLX","HOSE","Năng lượng"),
    ("PNJ","HOSE","Bán lẻ"),
    ("REE","HOSE","Tiện ích"),
    ("GMD","HOSE","Cảng biển"),
    ("DGC","HOSE","Hóa chất"),
    ("DCM","HOSE","Phân bón"),
    ("DPM","HOSE","Phân bón"),
    ("SAB","HOSE","Đồ uống"),
    ("BMP","HOSE","Nhựa"),
    ("KDH","HOSE","Bất động sản"),
    ("NKG","HOSE","Thép"),
    ("HSG","HOSE","Thép"),
    ("POW","HOSE","Điện"),
    ("VCS","HNX","VLXD - Đá thạch anh"),
    ("PVS","HNX","Dầu khí"),
    ("BVH","HOSE","Bảo hiểm"),
    ("VJC","HOSE","Hàng không"),
    ("DXG","HOSE","Bất động sản"),
    ("HVN","HOSE","Hàng không"),
    ("NVL","HOSE","Bất động sản"),
    ("PVD","HOSE","Dầu khí"),
    ("VSC","HOSE","Cảng biển - Container"),
    ("CSM","HOSE","Cao su - Săm lốp"),
    ("VCG","HOSE","Xây dựng"),
    ("BCC","HNX","VLXD - Xi măng"),
    ("HT1","HOSE","VLXD - Xi măng"),
    ("NT2","HOSE","Điện"),
    ("DRC","HOSE","Cao su - Săm lốp"),
]
assert len(STOCKS) == 35

def fetch_one(ticker: str, retries=2) -> dict | None:
    for attempt in range(retries + 1):
        try:
            st = Vnstock().stock(symbol=ticker, source='VCI')

            # 1) Annual DY (quarter=5)
            rs = st.company.ratio_summary()
            rs_year = rs[rs['quarter'] == 5][['year','dividend_yield']].copy()
            rs_year['dividend_yield'] = rs_year['dividend_yield'].astype(float) * 100  # → %
            dy_by_year = {int(r.year): float(r.dividend_yield)
                          for r in rs_year.itertuples() if 2020 <= int(r.year) <= 2024}

            # 2) Annual return từ giá đóng cửa (đã điều chỉnh chia tách)
            px = st.quote.history(start='2019-12-01', end='2025-01-15', interval='1D')
            px['time'] = pd.to_datetime(px['time'])
            px = px.sort_values('time').reset_index(drop=True)

            def last_close_before(date_str):
                tgt = pd.Timestamp(date_str)
                sub = px[px['time'] <= tgt]
                return float(sub['close'].iloc[-1]) if len(sub) else np.nan

            anchors = {
                2019: last_close_before('2019-12-31'),
                2020: last_close_before('2020-12-31'),
                2021: last_close_before('2021-12-31'),
                2022: last_close_before('2022-12-31'),
                2023: last_close_before('2023-12-31'),
                2024: last_close_before('2024-12-31'),
            }
            annual_ret = {}
            for y in (2020, 2021, 2022, 2023, 2024):
                if pd.notna(anchors[y]) and pd.notna(anchors[y-1]) and anchors[y-1] > 0:
                    annual_ret[y] = (anchors[y] / anchors[y-1] - 1) * 100
            if pd.notna(anchors[2019]) and pd.notna(anchors[2024]) and anchors[2019] > 0:
                total_ret = (anchors[2024] / anchors[2019] - 1) * 100
            else:
                total_ret = np.nan

            return {
                'ticker': ticker,
                'dy_by_year': dy_by_year,
                'annual_ret': annual_ret,
                'total_return_pct': total_ret,
                'dy_avg_pct': np.mean(list(dy_by_year.values())) if dy_by_year else np.nan,
            }
        except Exception as e:
            msg = str(e)
            if 'Rate limit' in msg or 'rate limit' in msg.lower() or '429' in msg:
                if attempt < retries:
                    print(f"  [rate-limit] chờ 62s rồi thử lại {ticker}...")
                    time.sleep(62)
                    continue
            print(f"  ERROR {ticker}: {e}")
            return None
    return None

def main():
    sum_path, pan_path = 'vnstock_summary.csv', 'vnstock_panel.csv'
    if os.path.exists(sum_path):
        prev_sum = pd.read_csv(sum_path)
        prev_pan = pd.read_csv(pan_path)
        done = set(prev_sum['Ticker'])
        summary_rows = prev_sum.to_dict('records')
        panel_rows   = prev_pan.to_dict('records')
        print(f"Resume: đã có {len(done)} mã trong CSV.")
    else:
        done, summary_rows, panel_rows = set(), [], []

    for i, (ticker, san, nganh) in enumerate(STOCKS, 1):
        if ticker in done:
            continue
        print(f"[{i:2d}/35] {ticker} ({san}) ...", end=' ', flush=True)
        out = fetch_one(ticker)
        if not out:
            print('FAIL'); time.sleep(3); continue
        summary_rows.append({
            'Ticker': ticker, 'San': san, 'Nganh': nganh,
            'DY_avg_pct': round(out['dy_avg_pct'], 2) if pd.notna(out['dy_avg_pct']) else None,
            'Total_Return_pct': round(out['total_return_pct'], 2) if pd.notna(out['total_return_pct']) else None,
            'N_years_DY': len(out['dy_by_year']),
        })
        for y in (2020, 2021, 2022, 2023, 2024):
            panel_rows.append({
                'Ticker': ticker, 'San': san, 'Nganh': nganh, 'Year': y,
                'DY_pct': round(out['dy_by_year'].get(y), 2)
                          if y in out['dy_by_year'] else None,
                'AnnualReturn_pct': round(out['annual_ret'].get(y), 2)
                                    if y in out['annual_ret'] else None,
            })
        # Save tăng dần sau mỗi mã để có thể resume
        pd.DataFrame(summary_rows).to_csv(sum_path, index=False)
        pd.DataFrame(panel_rows).to_csv(pan_path, index=False)
        print(f"DY_avg={out['dy_avg_pct']:.2f}% TotRet={out['total_return_pct']:.2f}%")
        # 60 req/phút × 2 req/mã → cần ≥2.2s giữa mỗi mã
        time.sleep(2.3)

    summary_df = pd.DataFrame(summary_rows)
    panel_df   = pd.DataFrame(panel_rows)
    print('\n=== TỔNG KẾT ===')
    print(summary_df.to_string())
    # Pearson
    valid = summary_df.dropna(subset=['DY_avg_pct','Total_Return_pct'])
    r = valid['DY_avg_pct'].corr(valid['Total_Return_pct'])
    print(f"\nn = {len(valid)}; Pearson r = {r:.4f}")

if __name__ == '__main__':
    main()
