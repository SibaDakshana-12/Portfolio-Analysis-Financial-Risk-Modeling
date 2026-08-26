# 📊 Portfolio Optimization & CAPM Analysis

<p align="center">
  <strong>Markowitz Mean-Variance Optimization · Capital Market Line · CAPM · Security Market Line</strong>
</p>

<p align="center">
  A quantitative finance project implementing portfolio optimization and asset-pricing models from scratch,
  with applications to real BSE and NSE equity data from 2021–2025.
</p>

---

## 👤 Author

**Siba Sankar Mallick**  
B.Tech — Mathematics & Computing  
Indian Institute of Technology Guwahati

---

## 📌 Overview

This project develops a reusable **portfolio optimization and asset-pricing engine** based on Modern Portfolio Theory and CAPM.

The analysis is performed in two stages.

### 1. Three-Asset Markowitz Model

A closed-form three-asset problem is used to develop and validate the portfolio optimization framework.

The analysis includes:

- Markowitz efficient frontier
- Minimum-variance portfolios
- Short-sale and long-only constraints
- Fixed-risk and fixed-return portfolio queries
- Global minimum-variance portfolio
- Tangency / market portfolio
- Capital Market Line
- Risk-free + risky portfolio combinations
- Feasible-region analysis
- Pairwise two-asset minimum-variance curves
- Portfolio-weight relationships along the minimum-variance curve

### 2. Real-Market Application

The same framework is applied to **five years of daily market data (2021–2025)** for BSE and NSE securities.

For each exchange, the dataset contains:

- 10 index constituents
- 10 non-index stocks
- The corresponding market index

The real-data analysis includes:

- Efficient frontier
- Long-only portfolio optimization
- Market / tangency portfolio
- Capital Market Line
- CAPM beta estimation
- Beta cross-validation
- Security Market Line
- CAPM expected vs. actual returns
- Stock-level performance classification

---

## 🚀 Highlights

- Built a reusable **n-asset portfolio optimization engine**
- Computed efficient frontiers using constrained **SLSQP optimization**
- Supported both **short-sale-allowed** and **long-only** portfolios
- Computed global minimum-variance and tangency portfolios
- Constructed Capital Market Lines
- Estimated beta using both **Covariance/Variance** and **OLS Regression**
- Cross-validated beta estimates using two independent methods
- Constructed Security Market Lines for BSE and NSE securities
- Compared actual stock returns with CAPM-implied returns
- Classified stocks as above or below the theoretical SML
- Processed real daily BSE and NSE market data

---

## 🧮 Mathematical Framework

| Quantity | Formula |
|---|---|
| Portfolio Return | $\mu_p = w^T\mu$ |
| Portfolio Variance | $\sigma_p^2 = w^TCw$ |
| Portfolio Risk | $\sigma_p = \sqrt{w^TCw}$ |
| Efficient Frontier | $\min_w w^TCw$ subject to $w^T\mathbf{1}=1,\;w^T\mu=\mu_p$ |
| Long-only Constraint | $w_i \geq 0$ |
| Market Portfolio | $\displaystyle \arg\max_w \frac{\mu_p-r_f}{\sigma_p}$ |
| Capital Market Line | $\displaystyle \mu=r_f+\frac{\mu_M-r_f}{\sigma_M}\sigma$ |
| Beta | $\beta_i=\frac{\mathrm{Cov}(r_i,r_M)}{\mathrm{Var}(r_M)}$ |
| CAPM / SML | $\displaystyle \mu_i=r_f+\beta_i(\mu_M-r_f)$ |

---

## 📈 Markowitz Portfolio Optimization

For a portfolio with weights

$$
w=(w_1,w_2,\ldots,w_n)^T
$$

the expected portfolio return is

$$
\mu_p=w^T\mu
$$

and portfolio variance is

$$
\sigma_p^2=w^TCw.
$$

The efficient frontier is obtained by minimizing portfolio risk for a sequence of target returns:

$$
\min_w w^TCw
$$

subject to

$$
\sum_i w_i=1
$$

and

$$
w^T\mu=\mu_p.
$$

For long-only portfolios:

$$
w_i\geq0.
$$

The optimization is implemented using **SciPy's SLSQP constrained optimizer**.

---

## 🎯 Market Portfolio & Capital Market Line

Given a risk-free rate $r_f$, the tangency portfolio maximizes the Sharpe ratio:

$$
\mathrm{Sharpe\ Ratio}
=
\frac{\mu_p-r_f}{\sigma_p}
$$

The resulting portfolio is treated as the **market / tangency portfolio** for the analysis.

The Capital Market Line is:

$$
\mu_p
=
r_f+
\frac{\mu_M-r_f}{\sigma_M}\sigma_p
$$

The project computes and visualizes the CML together with the efficient frontier.

---

## 🎯 Market Portfolio & Capital Market Line

Given a risk-free rate r<sub>f</sub>, the tangency portfolio maximizes the Sharpe ratio:

**Sharpe Ratio = (&mu;<sub>p</sub> &minus; r<sub>f</sub>) / &sigma;<sub>p</sub>**

The resulting portfolio is treated as the **market / tangency portfolio** for the analysis.

The Capital Market Line is:

**&mu;<sub>p</sub> = r<sub>f</sub> + [(&mu;<sub>M</sub> &minus; r<sub>f</sub>) / &sigma;<sub>M</sub>] &sigma;<sub>p</sub>**

The project computes and visualizes the CML together with the efficient frontier.
---

## 📊 CAPM & Security Market Line

For each stock, systematic risk is measured using beta:

$$
\beta_i = \frac{\mathrm{Cov}(r_i,r_M)}{\mathrm{Var}(r_M)}
$$

Beta is independently estimated using two methods:

1. **Covariance / variance method**
2. **OLS regression**

The CAPM-implied expected return is:

$$
E[R_i] = r_f + \beta_i\left(E[R_M]-r_f\right)
$$

This produces the Security Market Line:

$$
E[R_i] = r_f + \beta_i\left(E[R_M]-r_f\right)
$$

Actual stock returns are plotted against their betas to identify securities that lie above or below the theoretical SML.

### CAPM Interpretation

| Position | Interpretation |
|---|---|
| **Above SML** | Actual return is higher than the CAPM-implied return for the observed systematic risk |
| **Below SML** | Actual return is lower than the CAPM-implied return for the observed systematic risk |

---

## 💾 Data

### Source

Daily market data obtained from **Yahoo Finance using `yfinance`**.

### Period

**January 1, 2021 – December 30, 2025**

### BSE Dataset

| Category | Securities |
|---|---|
| **Index Constituents** | ALKEM, AUROPHARMA, BAJFINANCE, FEDERALBNK, GODREJCP, HAVELLS, HDFCBANK, HINDUNILVR, ICICIBANK, INFY |
| **Non-Index Stocks** | JUBLFOOD, LT, LUPIN, MARUTI, MPHASIS, NAUKRI, RELIANCE, SBIN, SRF, TCS |
| **Market Benchmark** | `^BSESN` — Sensex |

### NSE Dataset

The NSE dataset uses the corresponding `.NS` listings of the same 20 stocks.

**Market benchmark:** `^NSEI` — Nifty 50

### Return Construction

Daily returns are calculated from the price series as:

$$
R_t=\frac{P_t-P_{t-1}}{P_{t-1}}
$$

Annualized expected returns are estimated as:

$$
\mu_{\mathrm{annual}} = 252\bar{R}_{\mathrm{daily}}
$$

The annualized covariance matrix is calculated as:

$$
C_{\mathrm{annual}} = 252C_{\mathrm{daily}}
$$

---

## ⚙️ Implementation

The project is organized around a generic **n-asset portfolio engine**, allowing the same optimization functions to work with different asset universes.

### Portfolio Functions

| Function | Purpose |
|---|---|
| `port_return()` | Portfolio expected return |
| `port_risk()` | Portfolio standard deviation |
| `min_risk_for_target_return()` | Minimum-risk portfolio for a target return |
| `global_min_variance_portfolio()` | Global minimum-variance portfolio |
| `tangency_portfolio()` | Maximum-Sharpe / tangency portfolio |
| `efficient_frontier()` | Efficient frontier generation |

### CAPM Functions

| Function | Purpose |
|---|---|
| `beta_covariance_method()` | Beta using covariance / variance |
| `beta_regression_method()` | Beta using OLS regression |
| `capm_analysis()` | End-to-end CAPM and SML analysis |

Optimization is performed using:

```python
scipy.optimize.minimize
```

with the **SLSQP** method.

The same framework supports:

- Short-sale-allowed portfolios
- Long-only portfolios

---

## 🔄 Analysis Workflow

```text
                    ┌──────────────────────┐
                    │    Market Price Data │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Daily Returns     │
                    └──────────┬───────────┘
                               │
                               ▼
              ┌─────────────────────────────────┐
              │ Annualized Returns & Covariance │
              └────────────────┬────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Portfolio Optimization│
                    └──────────┬───────────┘
                               │
              ┌────────────────┴────────────────┐
              ▼                                 ▼
   ┌─────────────────────┐          ┌─────────────────────┐
   │  Efficient Frontier │          │ Tangency / Market   │
   │  & Minimum Variance │          │ Portfolio           │
   └──────────┬──────────┘          └──────────┬──────────┘
              │                                │
              └────────────────┬───────────────┘
                               ▼
                    ┌──────────────────────┐
                    │ Capital Market Line  │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    CAPM Analysis     │
                    └──────────┬───────────┘
                               │
                 ┌─────────────┴─────────────┐
                 ▼                           ▼
        ┌─────────────────┐         ┌─────────────────┐
        │ Beta Estimation │         │ Security Market │
        │ Cov/Var + OLS   │         │ Line (SML)      │
        └────────┬────────┘         └────────┬────────┘
                 │                           │
                 └─────────────┬─────────────┘
                               ▼
                  ┌──────────────────────────┐
                  │ Actual vs CAPM-Expected  │
                  │ Returns                  │
                  └──────────────────────────┘
```

---

## 📊 Analysis Components

### Three-Asset Portfolio Analysis

The three-asset analysis generates:

- Efficient frontier
- Global minimum-variance portfolio
- Tangency / market portfolio
- Capital Market Line
- Long-only feasible region
- Pairwise minimum-variance curves
- Portfolio weights along the minimum-variance curve

### BSE Analysis

The BSE analysis includes:

- Sensex market data
- Index-stock portfolio
- Non-index-stock portfolio
- Efficient frontiers
- Tangency portfolios
- Capital Market Lines
- Stock betas
- Security Market Line
- CAPM return comparison

### NSE Analysis

The NSE analysis applies the same framework using:

- Nifty 50 market data
- Index-stock portfolio
- Non-index-stock portfolio
- Efficient frontiers
- Tangency portfolios
- Capital Market Lines
- Stock betas
- Security Market Line
- CAPM return comparison

---

## 🖼️ Visualizations

### Three-Asset Portfolio Analysis

<table>
<tr>
<td align="center">
<strong>Efficient Frontier & CML</strong><br><br>
<img src="part1_frontier_cml.png" width="420">
</td>
<td align="center">
<strong>Long-Only Feasible Region</strong><br><br>
<img src="part1_constrained_frontier.png" width="420">
</td>
</tr>
<tr>
<td align="center" colspan="2">
<strong>Portfolio Weights</strong><br><br>
<img src="part1_weights.png" width="650">
</td>
</tr>
</table>

---

### BSE Analysis

<table>
<tr>
<td align="center">
<strong>Index Stocks</strong><br><br>
<img src="part2_BSE_Sensex_In-Index_Stocks.png" width="420">
</td>
<td align="center">
<strong>Non-Index Stocks</strong><br><br>
<img src="part2_BSE_Sensex_Non-Index_Stocks.png" width="420">
</td>
</tr>
<tr>
<td align="center" colspan="2">
<strong>Security Market Line</strong><br><br>
<img src="part2_BSE_Sensex_SML.png" width="650">
</td>
</tr>
</table>

---

### NSE Analysis

<table>
<tr>
<td align="center">
<strong>Index Stocks</strong><br><br>
<img src="part2_NSE_Nifty_50_In-Index_Stocks.png" width="420">
</td>
<td align="center">
<strong>Non-Index Stocks</strong><br><br>
<img src="part2_NSE_Nifty_50_Non-Index_Stocks.png" width="420">
</td>
</tr>
<tr>
<td align="center" colspan="2">
<strong>Security Market Line</strong><br><br>
<img src="part2_NSE_Nifty_50_SML.png" width="650">
</td>
</tr>
</table>

---

## 📁 Repository Structure

All project files are stored directly in the repository root.

```text
Portfolio-Optimization-CAPM/
│
├── portfolio_analysis.py
│
├── bsedata1.csv
├── nsedata1.csv
│
├── report.tex
├── Portfolio_Optimization_CAPM_Report.pdf
│
├── part1_frontier_cml.png
├── part1_constrained_frontier.png
├── part1_weights.png
│
├── part2_BSE_Sensex_In-Index_Stocks.png
├── part2_BSE_Sensex_Non-Index_Stocks.png
├── part2_BSE_Sensex_SML.png
│
├── part2_NSE_Nifty_50_In-Index_Stocks.png
├── part2_NSE_Nifty_50_Non-Index_Stocks.png
├── part2_NSE_Nifty_50_SML.png
│
└── README.md
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Core implementation |
| **NumPy** | Numerical computation |
| **Pandas** | Data processing |
| **SciPy** | Constrained optimization |
| **Matplotlib** | Financial visualization |
| **yfinance** | Market data |
| **LaTeX** | Technical report |

---

## ▶️ Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd Portfolio-Optimization-CAPM
```

Install the required Python packages:

```bash
pip install numpy pandas matplotlib scipy yfinance
```

---

## ▶️ Running the Analysis

Run the complete analysis:

```bash
python portfolio_analysis.py
```

The program:

1. Computes the three-asset efficient frontier
2. Calculates the minimum-variance portfolio
3. Computes the tangency / market portfolio
4. Constructs the Capital Market Line
5. Generates the long-only feasible region
6. Generates pairwise minimum-variance curves
7. Computes portfolio-weight relationships
8. Loads BSE data
9. Loads NSE data
10. Computes efficient frontiers
11. Computes market portfolios
12. Constructs Capital Market Lines
13. Estimates stock betas
14. Constructs Security Market Lines
15. Compares actual and CAPM-implied returns

The corresponding analysis plots are saved as PNG files.

---

## 📄 Technical Report

The complete mathematical derivations, methodology, tables, plots, and empirical results are provided in:

```text
Portfolio_Optimization_CAPM_Report.pdf
```

The LaTeX source is also included:

```text
report.tex
```

To compile the report:

```bash
pdflatex report.tex
pdflatex report.tex
```

Running LaTeX twice ensures that cross-references and document elements are updated correctly.

---

## 📌 Key Results

The analysis demonstrates:

- Beta estimates obtained using covariance/variance and OLS regression are numerically consistent.
- The portfolio optimization framework produces the expected efficient-frontier structure.
- The tangency portfolio provides the maximum Sharpe ratio among feasible risky portfolios under the specified constraints.
- Actual stock returns can be compared directly with CAPM-implied returns through the SML.
- Several securities generated returns above their CAPM-implied values, while others underperformed relative to their systematic risk.
- BSE and NSE analyses exhibit broadly similar behaviour for corresponding companies.

> **Note:** Stock-level conclusions are sample-period observations and should not be interpreted as investment recommendations.

---

## 🧠 Quantitative Finance Concepts

This project demonstrates practical implementation of:

- Modern Portfolio Theory
- Mean-Variance Optimization
- Constrained Numerical Optimization
- Risk-Return Analysis
- Sharpe Ratio
- Capital Market Line
- Security Market Line
- Capital Asset Pricing Model
- Systematic Risk
- Beta Estimation
- Covariance Analysis
- Regression Analysis
- Empirical Financial Data Analysis

---

## 🔑 Project Takeaway

```text
Market Data
     │
     ▼
Daily Returns
     │
     ▼
Return & Covariance Estimation
     │
     ▼
Portfolio Optimization
     │
     ▼
Efficient Frontier
     │
     ▼
Tangency / Market Portfolio
     │
     ▼
Capital Market Line
     │
     ▼
Beta Estimation
     │
     ▼
CAPM
     │
     ▼
Security Market Line
     │
     ▼
Actual vs. CAPM-Expected Return
```

The project provides an end-to-end implementation connecting **portfolio construction, numerical optimization, and empirical asset pricing** using real Indian equity-market data.

---

<p align="center">
  <strong>Siba Sankar Mallick</strong><br>
  B.Tech — Mathematics & Computing<br>
  Indian Institute of Technology Guwahati
</p>
