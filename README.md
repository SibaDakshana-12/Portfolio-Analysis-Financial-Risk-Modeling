# 📊 Portfolio Optimization & CAPM Analysis

<p align="center">

**Markowitz Mean-Variance Optimization · Capital Market Line · CAPM · Security Market Line**

A quantitative finance project implementing portfolio optimization and asset-pricing models from scratch, with applications to real BSE and NSE equity data from 2021–2025.

</p>

---

## 👤 Author

**Siba Sankar Mallick**  
B.Tech — Mathematics & Computing  
Indian Institute of Technology Guwahati

---

## 📌 Overview

This project develops a reusable **portfolio optimization and asset-pricing engine** based on Modern Portfolio Theory and CAPM.

The analysis is performed in two stages:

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
| Beta | $\displaystyle \beta_i=\frac{\operatorname{Cov}(r_i,r_M)}{\operatorname{Var}(r_M)}$ |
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
\text{Sharpe Ratio}
=
\frac{\mu_p-r_f}{\sigma_p}.
$$

The resulting portfolio is treated as the **market / tangency portfolio** for the analysis.

The Capital Market Line is:

$$
\mu_p
=
r_f+
\frac{\mu_M-r_f}{\sigma_M}\sigma_p.
$$

The project computes and visualizes the CML together with the efficient frontier.

---

## 📊 CAPM & Security Market Line

For each stock, systematic risk is measured using beta:

$$
\beta_i=
\frac{\operatorname{Cov}(r_i,r_M)}
{\operatorname{Var}(r_M)}.
$$

Beta is independently estimated using two methods:

1. **Covariance / variance method**
2. **OLS regression**

The CAPM-implied expected return is:

$$
E[R_i]
=
r_f+\beta_i\left(E[R_M]-r_f\right).
$$

This produces the Security Market Line:

$$
E[R_i]
=
r_f+\beta_i\left(E[R_M]-r_f\right).
$$

Actual stock returns are plotted against their betas to identify securities that lie above or below the theoretical SML.

---

## 🔬 CAPM Interpretation

### Above the SML

$$
R_i>E[R_i]
$$

The stock generated a higher return than predicted by CAPM for its level of systematic risk.

### Below the SML

$$
R_i<E[R_i]
$$

The stock generated a lower return than predicted by CAPM for its level of systematic risk.

The analysis therefore provides an empirical comparison between **realized returns and CAPM-implied returns**.

---

## 💾 Data

### Source

Daily market data obtained from **Yahoo Finance using `yfinance`**.

### Period

**January 1, 2021 – December 30, 2025**

### BSE Dataset

#### Index Constituents

```text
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
Non-Index Stocks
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
Market Benchmark
^BSESN
NSE Dataset

The NSE dataset uses the corresponding .NS listings of the same 20 stocks.

Market benchmark:

^NSEI
📊 Return Construction

Daily returns are calculated from the price series as:

$$ R_t= \frac{P_t-P_{t-1}}{P_{t-1}}. $$

Annualized expected returns are estimated as:

$$ \mu_{\text{annual}} = 252\cdot\bar{R}_{\text{daily}}. $$

The annualized covariance matrix is calculated as:

$$ C_{\text{annual}} = 252C_{\text{daily}}. $$
⚙️ Implementation

The project is organized around a generic n-asset portfolio engine, allowing the same optimization functions to work with different asset universes.

Core Portfolio Functions
Function	Purpose
port_return()	Portfolio expected return
port_risk()	Portfolio standard deviation
min_risk_for_target_return()	Minimum-risk portfolio for a target return
global_min_variance_portfolio()	Global minimum-variance portfolio
tangency_portfolio()	Maximum-Sharpe / tangency portfolio
efficient_frontier()	Efficient frontier generation
CAPM Functions
Function	Purpose
beta_covariance_method()	Beta using covariance / variance
beta_regression_method()	Beta using OLS regression
capm_analysis()	End-to-end CAPM and SML analysis

Optimization is performed using:

scipy.optimize.minimize

with the SLSQP method.

The same framework supports both:

Short-sale-allowed portfolios
Long-only portfolios
📁 Repository Structure

All project files are stored directly in the repository root.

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
🔄 Analysis Workflow
📊 Analysis Components
Markowitz Analysis

The project generates:

Efficient frontier
Global minimum-variance portfolio
Tangency / market portfolio
Capital Market Line
Long-only feasible region
Pairwise minimum-variance curves
Portfolio weights along the minimum-variance curve
BSE Analysis

The project analyzes:

BSE Sensex market data
Index-stock portfolio
Non-index-stock portfolio
Efficient frontiers
Tangency portfolios
Capital Market Lines
Stock betas
Security Market Line
NSE Analysis

The same framework is applied using:

Nifty 50 market data
Index-stock portfolio
Non-index-stock portfolio
Efficient frontiers
Tangency portfolios
Capital Market Lines
Stock betas
Security Market Line
🖼️ Visualizations
Three-Asset Portfolio Analysis
Efficient Frontier & CML

Long-Only Feasible Region & Pairwise Curves

Portfolio Weights

BSE Analysis
BSE — Index Stocks

BSE — Non-Index Stocks

BSE — Security Market Line

NSE Analysis
NSE — Index Stocks

NSE — Non-Index Stocks

NSE — Security Market Line

🛠️ Tech Stack
Technology	Purpose
Python	Core implementation
NumPy	Numerical computation
Pandas	Data processing
SciPy	Constrained optimization
Matplotlib	Financial visualization
yfinance	Market data
LaTeX	Technical report
▶️ Installation

Clone the repository:

git clone <your-repository-url>
cd Portfolio-Optimization-CAPM

Install the required Python packages:

pip install numpy pandas matplotlib scipy
▶️ Running the Analysis

Run the complete analysis:

python portfolio_analysis.py

The program:

Computes the three-asset efficient frontier
Calculates the minimum-variance portfolio
Computes the tangency / market portfolio
Constructs the Capital Market Line
Generates the long-only feasible region
Generates pairwise minimum-variance curves
Computes portfolio-weight relationships
Loads BSE data
Loads NSE data
Computes efficient frontiers
Computes market portfolios
Constructs Capital Market Lines
Estimates stock betas
Constructs Security Market Lines
Compares actual and CAPM-implied returns

The analysis generates the corresponding plots as PNG files.

📄 Technical Report

The complete mathematical derivations, methodology, tables, plots, and empirical results are provided in:

Portfolio_Optimization_CAPM_Report.pdf

The LaTeX source is also included:

report.tex

To compile the report:

pdflatex report.tex
pdflatex report.tex

Running LaTeX twice ensures that cross-references and document elements are updated correctly.

📌 Key Results

The analysis demonstrates:

Beta estimates obtained using covariance/variance and OLS regression are numerically consistent.
The portfolio optimization framework produces the expected efficient-frontier structure.
The tangency portfolio provides the maximum Sharpe ratio among feasible risky portfolios under the specified constraints.
Actual stock returns can be compared directly with CAPM-implied returns through the SML.
Several securities generated returns above their CAPM-implied values, while others underperformed relative to their systematic risk.
BSE and NSE analyses exhibit broadly similar behaviour for corresponding companies.

Note: Stock-level conclusions are sample-period observations and should not be interpreted as investment recommendations.

🧠 Quantitative Finance Concepts

This project demonstrates practical implementation of:

Modern Portfolio Theory
Mean-Variance Optimization
Constrained Numerical Optimization
Risk-Return Analysis
Sharpe Ratio
Capital Market Line
Security Market Line
Capital Asset Pricing Model
Systematic Risk
Beta Estimation
Covariance Analysis
Regression Analysis
Empirical Financial Data Analysis
🔑 Project Takeaway
Market Data
     ↓
Daily Returns
     ↓
Return & Covariance Estimation
     ↓
Portfolio Optimization
     ↓
Efficient Frontier
     ↓
Tangency / Market Portfolio
     ↓
Capital Market Line
     ↓
Beta Estimation
     ↓
CAPM
     ↓
Security Market Line
     ↓
Actual vs. CAPM-Expected Return

The project provides an end-to-end implementation connecting portfolio construction, numerical optimization, and empirical asset pricing using real Indian equity-market data.

<p align="center">

Siba Sankar Mallick
B.Tech — Mathematics & Computing
Indian Institute of Technology Guwahati

</p> ```