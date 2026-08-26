<div align="center">

# 📊 Portfolio Optimization & CAPM Analysis

**Markowitz Mean-Variance Optimization · Capital Market Line · CAPM · Security Market Line**

*A quantitative finance project implementing portfolio optimization and asset-pricing models from scratch, applied to real BSE and NSE equity data (2021–2025).*

</div>

---

## 👤 Author

**Siba Sankar Mallick**
B.Tech, Mathematics & Computing — Indian Institute of Technology Guwahati

---

## 📌 Overview

This project implements a **portfolio optimization and asset-pricing framework** in Python, built around Modern Portfolio Theory and CAPM.

The analysis runs in two stages:

1. **Three-Asset Markowitz Model** — a closed-form problem used to build and validate the optimization engine: efficient frontier, minimum-variance portfolios, tangency portfolio, Capital Market Line, risk-free/risky combinations, feasible region, and pairwise minimum-variance curves.
2. **Real-Market Application** — the same engine applied to five years of daily equity data across BSE and NSE, computing efficient frontiers, market portfolios, CAPM betas, and Security Market Lines for 40 stocks.

---

## 🚀 Highlights

- Built a reusable, n-asset portfolio optimization engine using constrained **SLSQP** optimization
- Computed efficient frontiers under both short-sale-allowed and long-only constraints
- Solved for global minimum-variance and maximum-Sharpe (tangency) portfolios
- Constructed Capital Market Lines across multiple portfolio universes
- Estimated stock betas independently via **covariance** and **OLS regression**, cross-validated against each other
- Built the Security Market Line and classified 40 stocks as outperforming/underperforming CAPM
- Collected and processed real daily price data for BSE and NSE constituents via `yfinance`

---

## 🧮 Mathematical Framework

| Quantity | Formula |
|---|---|
| Portfolio Return | $\mu_p = w^T\mu$ |
| Portfolio Risk | $\sigma_p = \sqrt{w^TCw}$ |
| Efficient Frontier | $\min_w w^TCw$ s.t. $w^T\mathbf{1}=1,\ w^T\mu=\mu_p$ |
| Long-only Constraint | $w_i \geq 0$ |
| Tangency Portfolio | $\arg\max_w \dfrac{\mu_p-r_f}{\sigma_p}$ |
| Capital Market Line | $\mu = r_f + \dfrac{\mu_M-r_f}{\sigma_M}\sigma$ |
| Beta | $\beta_i = \dfrac{\text{Cov}(R_i,R_M)}{\text{Var}(R_M)}$ |
| CAPM / SML | $E[R_i] = r_f + \beta_i\,(E[R_M]-r_f)$ |

The minimum-variance frontier weights also satisfy the closed-form two-fund separation relation:

$$w(\mu_p) = g + h\,\mu_p$$

where $g,h$ are derived from $C^{-1}$, $\mu$, and $\mathbf{1}$ — implemented directly in code rather than solved numerically.

---

## 💾 Data

**Source:** Yahoo Finance, collected via `yfinance`
**Period:** January 1, 2021 – December 30, 2025

<table>
<tr>
<td width="33%">

**BSE — Index (10)**

ALKEM.BO
AUROPHARMA.BO
BAJFINANCE.BO
FEDERALBNK.BO
GODREJCP.BO
HAVELLS.BO
HDFCBANK.BO
HINDUNILVR.BO
ICICIBANK.BO
INFY.BO


</td>
<td width="33%">

**BSE — Non-Index (10)**

JUBLFOOD.BO
LT.BO
LUPIN.BO
MARUTI.BO
MPHASIS.BO
NAUKRI.BO
RELIANCE.BO
SBIN.BO
SRF.BO
TCS.BO


</td>
<td width="33%">

**Benchmarks**

^BSESN (Sensex)
^NSEI (Nifty 50)

NSE uses the corresponding `.NS` listings of the same 20 stocks.

</td>
</tr>
</table>

**Return construction:**

$$R_t = \frac{P_t - P_{t-1}}{P_{t-1}}, \qquad \mu_{\text{annual}} = 252\,\bar{R}_{\text{daily}}, \qquad C_{\text{annual}} = 252\,C_{\text{daily}}$$

---

## ⚙️ Implementation

Built around a **generic n-asset portfolio engine**, reused for both the three-asset model and the real-market analysis:

port_return() portfolio expected return
port_risk() portfolio standard deviation
min_risk_for_target_return() minimum-variance weights for a target return
global_min_variance_portfolio() GMV portfolio
tangency_portfolio() max-Sharpe / market portfolio
efficient_frontier() full frontier (returns, risks, weights)
beta_covariance_method() beta via Cov/Var
beta_regression_method() beta via OLS slope
capm_analysis() end-to-end CAPM + SML pipeline per exchange


Optimization is performed with `scipy.optimize.minimize` (SLSQP), supporting both short-sale-allowed and long-only (bounded) variants through the same function signatures.

---

## 📁 Repository Structure

Portfolio-Optimization-CAPM/
├── portfolio_analysis.py
├── bsedata1.csv
├── nsedata1.csv
├── report.tex
├── Portfolio_Optimization_CAPM_Report.pdf
├── part1_frontier_cml.png
├── part1_constrained_frontier.png
├── part1_weights.png
├── part2_BSE_Sensex_In-Index_Stocks.png
├── part2_BSE_Sensex_Non-Index_Stocks.png
├── part2_BSE_Sensex_SML.png
├── part2_NSE_Nifty_50_In-Index_Stocks.png
├── part2_NSE_Nifty_50_Non-Index_Stocks.png
├── part2_NSE_Nifty_50_SML.png
└── README.md


---

## ▶️ Running the Project

```bash
git clone <your-repository-url>
cd Portfolio-Optimization-CAPM
pip install numpy pandas matplotlib scipy
python portfolio_analysis.py
```

The script runs the full three-asset analysis followed by the BSE and NSE CAPM pipelines, printing results to console and saving all plots as PNGs.

**To compile the report:**

```bash
pdflatex report.tex
pdflatex report.tex
```
*(run twice so references resolve correctly)*

---

## 📈 Analysis Workflow

Market Price Data
│
▼
Daily Returns
│
▼
Annualized Returns & Covariance Matrix
│
▼
Portfolio Optimization ──▶ Efficient Frontier ──▶ Min-Variance / Tangency Portfolio
│
▼
Capital Market Line
│
▼
CAPM Analysis
┌────────┴────────┐
▼ ▼
Beta Estimation SML
└────────┬────────┘
▼
Actual vs. CAPM-Expected Return


---

## 📌 Key Results

- Beta estimates from the covariance formula and OLS regression are numerically consistent across all 40 stocks
- The tangency portfolio achieves the maximum Sharpe ratio among feasible portfolios under each constraint set
- Several securities generated returns above their CAPM-implied values on the SML; others underperformed relative to their systematic risk
- BSE and NSE results are broadly consistent for corresponding companies, reflecting shared underlying economic exposure

> Stock-level conclusions are sample-period observations only, not investment recommendations.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| NumPy | Numerical computation |
| Pandas | Data processing |
| SciPy | Constrained optimization (SLSQP) |
| Matplotlib | Visualization |
| yfinance | Market data collection |
| LaTeX | Technical report |

---

## 🔑 Takeaway

> **Market Data → Return & Covariance Estimation → Portfolio Optimization → Efficient Frontier → Tangency Portfolio → CML → Beta Estimation → CAPM → SML**

An end-to-end pipeline connecting portfolio construction, numerical optimization, and empirical asset pricing on real Indian equity market data.

---

<div align="center">

**Siba Sankar Mallick**
B.Tech, Mathematics & Computing — Indian Institute of Technology Guwahati

</div>