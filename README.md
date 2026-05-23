# Mối liên hệ giữa Tỷ suất Cổ tức và Lợi suất Đầu tư Cổ phiếu tại Việt Nam

**Môn:** Tài chính hành vi | **Nhóm 2** | Chương trình Thạc sĩ Công nghệ Tài chính — UEB/VNU  
**Thành viên:** Bùi Thị Mỹ Duyên · Bùi Tuấn Dũng · Nguyễn Thị Trang My  
**GVHD:** TS. Vũ Thị Loan

---

## Minh chứng trực quan

### Scatter plot: DY vs Return (n=35, CAGR 5 năm)
![Scatter DY vs Return](results/fig1_scatter.png)

### Phân tích regime: 2022 (bear) vs các năm còn lại
![Regime Split](results/fig2_regime_split.png)

> **Phát hiện:** Trong năm 2022 (VN-Index −33%), tương quan DY ↔ Return tăng vọt từ ~0 lên **r = 0,39 (p = 0,02)** — ủng hộ giả thuyết **flight-to-quality**: khi sợ hãi, nhà đầu tư ưu tiên cổ phiếu trả cổ tức cao như "vùng trú ẩn".

### PRISMA 2020 — Quy trình tổng quan tài liệu
![PRISMA Flow](results/prisma_flow.png)

---

## Kết quả chạy model

| Chỉ số | Giá trị |
|--------|---------|
| Mẫu | 35 cổ phiếu HOSE/HNX, 2020–2024 |
| Tương quan Pearson r (DY vs CAGR) | **0,22** (p = 0,21) — không có ý nghĩa thống kê |
| Chênh lệch High DY − Low DY | **+2,59 điểm %** (Welch p ≈ 0,70) |
| β(DY) — OLS cross-section | −2,12 (p = 0,41) — không sig |
| β(DY) — Panel FEM (n=172) | **−0,14 (p = 0,946)** — không sig |
| R²-within (Panel FEM) | 0,207 |

**Kết luận:** DY không có tác động biên độc lập lên Return sau khi kiểm soát SIZE và ROE. Tương quan r ≈ 0,22 phản ánh *confounding* bởi small-cap premium và quality premium — nhất quán với lý giải hành vi CMAL (Catering–Mental Accounting–Limits to Arbitrage).

### Output đầy đủ từ `regression_results.txt`

```
=================================================================
  A. HỒI QUY CROSS-SECTION (n=35, Return = CAGR 5 năm)
=================================================================

  Model 1 — Đơn biến (baseline)  (n=35)
  R² = 0.0475   Adj-R² = 0.0186   F-stat = 2.03  (p=0.1637)
  Biến               Coef    Std Err       t        p   Sig
  -----------------------------------------------------------------
  const            8.1844     4.4124   1.855   0.0636   *
  DY               1.6577     1.1639   1.424   0.1543

  Model 3 — Đa biến (DY + SIZE + ROE + LEV)  (n=35)
  R² = 0.3940   Adj-R² = 0.3132   F-stat = 2.10  (p=0.1057)
  Biến               Coef    Std Err       t        p   Sig
  -----------------------------------------------------------------
  const          217.9166    85.4328   2.551   0.0107   **
  DY              -2.1175     2.5702  -0.824   0.4100
  SIZE            -7.3382     2.9344  -2.501   0.0124   **
  ROE              1.6446     0.8318   1.977   0.0480   **
  LEV              3.7893     5.6354   0.672   0.5013

=================================================================
  B. HỒI QUY PANEL — FIXED EFFECTS (n=172)
=================================================================

  Panel FEM (entity+time FE, clustered SE)
  R²-within = 0.2073
  Biến               Coef    Std Err       t        p   Sig
  -----------------------------------------------------------------
  DY_pct          -0.1387     2.0430  -0.068   0.9460
  SIZE            38.8188    11.5038   3.374   0.0010   ***
  BM              18.5244    21.4007   0.866   0.3883
  ROE              0.9436     0.3790   2.490   0.0141   **
  LEV              2.8336     1.0542   2.688   0.0081   ***

  Ghi chú: *** p<0.01  ** p<0.05  * p<0.10  (robust SE)
```

> File gốc đầy đủ: [`results/regression_results.txt`](results/regression_results.txt)

### Mô hình mở rộng #1 — Lagged DY (DY năm trước → Return năm sau)

Phát hiện **NGƯỢC CHIỀU H1**: DY cao năm trước đi kèm Return *thấp* hơn năm sau.

| Mô hình | β(DY_{t-1}) | p | Sig |
|---------|-------------|---|-----|
| Pooled OLS (n=140, HC3) | **−3,73** | **0,011** | ** |
| **Panel FEM entity+time FE** (n=140) | **−4,33** | **<0,0001** | *** |

**Hai giải thích hành vi:**
- **Dividend trap** — DY cao thường là hệ quả giá đã giảm (P↓ → DY↑); cổ phiếu *đang mất giá* tiếp tục mất giá năm sau
- **Lintner sticky dividends** — DN không cắt cổ tức kể cả khi fundamental xấu đi, nên DY cao là *dấu hiệu trễ của vấn đề*

→ Cảnh báo nhà đầu tư: niềm tin "mua DY cao cho lợi suất tốt năm sau" là một *dividend bias bị thực tế bác bỏ*.

> File đầy đủ: [`results/robustness_extra.txt`](results/robustness_extra.txt)

### Mô hình mở rộng #2 — Interaction DY × Bear (2022)

Kiểm định giả thuyết **flight-to-quality**: trong năm bear, DY có sig hơn không?

| Năm | Pearson r(DY, Return) | p | Sig |
|-----|----------------------|---|-----|
| 2020 | −0,02 | 0,89 | — |
| 2021 | +0,08 | 0,65 | — |
| **2022 (bear)** | **+0,38** | **0,026** | **** |
| 2023 | −0,03 | 0,85 | — |
| 2024 | +0,21 | 0,23 | — |

Pooled OLS với interaction (n=172):

| Biến | β | p | Sig |
|------|---|---|-----|
| DY | −1,01 | 0,60 | — |
| Bear (=1 nếu 2022) | −65,43 | <0,001 | *** |
| **DY × Bear** | +0,30 | 0,88 | — |
| SIZE | −6,24 | 0,035 | ** |
| ROE | +1,51 | 0,002 | *** |

**Diễn giải:** Pearson r 2022 sig (+0,38**) ủng hộ flight-to-quality. Nhưng interaction term không sig vì SIZE đã hấp thụ hiệu ứng — nhà đầu tư năm 2022 chạy về CẢ cổ phiếu lớn LẪN cổ tức cao, hai yếu tố này tương quan với nhau.

> File đầy đủ: [`results/interaction_results.txt`](results/interaction_results.txt)

---

## Cấu trúc repo

```
repo/
├── README.md               ← file này
├── code/
│   ├── fetch_vnstock_real.py     ← Bước 1: lấy DY, AnnualReturn từ vnstock (VCI)
│   ├── fetch_and_regress.py      ← Bước 2-3: lấy SIZE/BM/ROE/LEV, merge, chạy OLS + Panel FEM
│   └── make_fig1.py              ← Vẽ scatter plot DY vs Return (fig1_scatter.png)
├── data/
│   ├── vnstock_panel.csv              ← Panel gốc: DY_pct, AnnualReturn_pct (35 cổ phiếu × 5 năm)
│   ├── fundamentals_panel.csv         ← SIZE, BM, ROE, LEV từ ratio_summary (quarter=5)
│   ├── merged_panel.csv               ← Merge vnstock_panel + fundamentals (175 dòng)
│   ├── crosssection.csv               ← Trung bình 5 năm + CAGR (35 dòng, dùng cho OLS)
│   ├── RawData_DY_Return_2020_2024_VNSTOCK.xlsx  ← Bảng dữ liệu gốc (Excel)
│   └── vnstock_panel_DY_compare.csv   ← Đối chiếu DY ratio_summary vs DY tự tính
├── results/
│   ├── regression_results.txt    ← Output đầy đủ OLS + Panel FEM (text)
│   ├── fig1_scatter.png          ← Scatter plot DY vs CAGR (n=35)
│   └── prisma_flow.png           ← PRISMA 2020 flow diagram tổng quan NC
└── docs/
    ├── LuanVan_TCHV_Nhom2.md     ← Luận văn đầy đủ (Markdown)
    ├── LuanVan_TCHV_Nhom2.docx   ← Luận văn đầy đủ (Word)
    └── MoTa_RawData_VNSTOCK.docx ← Mô tả chi tiết nguồn và phương pháp tính số liệu
```

---

## Cách tái lập kết quả

```bash
# Cài đặt thư viện
pip install vnstock pandas numpy statsmodels linearmodels openpyxl

# Bước 1 — Lấy DY và lợi suất hàng năm
python code/fetch_vnstock_real.py
# → tạo: data/vnstock_panel.csv

# Bước 2&3 — Lấy biến kiểm soát + chạy hồi quy
python code/fetch_and_regress.py
# → tạo: data/fundamentals_panel.csv, data/merged_panel.csv,
#         data/crosssection.csv, results/regression_results.txt

# Vẽ đồ thị
python code/make_fig1.py
# → tạo: results/fig1_scatter.png
```

> **Lưu ý nguồn dữ liệu:** Tất cả dữ liệu lấy từ `vnstock` (nguồn VCI) — giá đóng cửa đã điều chỉnh, DY lấy từ `ratio_summary(quarter=5)` (DY danh nghĩa do nhà cung cấp tính, không tự chia cổ tức/giá điều chỉnh).

---

## Mô hình hồi quy

**OLS Cross-section** (n=35, trung bình 5 năm, robust SE HC3):

```
Return_CAGR = α + β₁·DY + β₂·SIZE + β₃·ROE + β₄·LEV + ε
```

| Biến | β | p | Sig |
|------|---|---|-----|
| DY | −2,12 | 0,41 | — |
| SIZE | −7,34 | 0,012 | ** |
| ROE | +1,64 | 0,048 | ** |
| R² = 0,394 | | | |

**Panel Fixed Effects** (n=172, entity+time FE, clustered SE by firm):

| Biến | β | p | Sig |
|------|---|---|-----|
| DY | −0,14 | 0,946 | — |
| SIZE | +38,82 | 0,001 | *** |
| ROE | +0,94 | 0,014 | ** |
| LEV | +2,83 | 0,008 | *** |
| R²-within = 0,207 | | | |

Xem kết quả đầy đủ: [`results/regression_results.txt`](results/regression_results.txt)

---

## Đo lường biến

| Biến | Công thức | Nguồn |
|------|-----------|-------|
| DY | Dividend Yield (% năm) | `ratio_summary` quarter=5, cột `dividend_yield` |
| Return | CAGR 5 năm = [(1+R₁)×...×(1+R₅)]^(1/5) − 1 | Giá điều chỉnh cuối năm, vnstock VCI |
| SIZE | ln(vốn hóa thị trường, tỷ đồng) | `ratio_summary` cột `market_cap` |
| BM | 1 / P/B | `ratio_summary` cột `pb` |
| ROE | ROE × 100 (%) | `ratio_summary` cột `roe` |
| LEV | Debt-to-Equity | `ratio_summary` cột `debt_to_equity` |

---

*Nguồn dữ liệu: vnstock 4.0.2 / VCI — 35 cổ phiếu HOSE/HNX — giai đoạn 2020–2024*
