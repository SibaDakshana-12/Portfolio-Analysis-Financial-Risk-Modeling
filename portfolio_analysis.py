import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize

np.set_printoptions(precision=4, suppress=True)
pd.set_option("display.float_format", lambda x: f"{x:.4f}")


def port_return(w, mu):
    return float(np.dot(w, mu))


def port_risk(w, C):
    return float(np.sqrt(w @ C @ w))


def min_risk_for_target_return(mu, C, target, allow_short=True):
    n = len(mu)
    w0 = np.ones(n) / n
    cons = (
        {"type": "eq", "fun": lambda w: np.sum(w) - 1},
        {"type": "eq", "fun": lambda w: port_return(w, mu) - target},
    )
    bounds = None if allow_short else tuple((0, 1) for _ in range(n))
    res = minimize(lambda w: port_risk(w, C), w0, bounds=bounds,
                    constraints=cons, method="SLSQP")
    return res.x


def global_min_variance_portfolio(mu, C, allow_short=True):
    n = len(mu)
    w0 = np.ones(n) / n
    cons = ({"type": "eq", "fun": lambda w: np.sum(w) - 1},)
    bounds = None if allow_short else tuple((0, 1) for _ in range(n))
    res = minimize(lambda w: port_risk(w, C), w0, bounds=bounds,
                    constraints=cons, method="SLSQP")
    w = res.x
    return w, port_return(w, mu), port_risk(w, C)


def tangency_portfolio(mu, C, rf, allow_short=True):
    n = len(mu)
    w0 = np.ones(n) / n
    cons = ({"type": "eq", "fun": lambda w: np.sum(w) - 1},)
    bounds = None if allow_short else tuple((0, 1) for _ in range(n))

    def neg_sharpe(w):
        r, s = port_return(w, mu), port_risk(w, C)
        return -(r - rf) / s

    res = minimize(neg_sharpe, w0, bounds=bounds, constraints=cons, method="SLSQP")
    w = res.x
    return w, port_return(w, mu), port_risk(w, C)


def efficient_frontier(mu, C, n_points=100, allow_short=True):
    lo, hi = min(mu), max(mu)
    span = hi - lo
    targets = np.linspace(lo - 0.5 * span, hi + 0.5 * span, n_points)
    risks, weights = [], []
    for t in targets:
        w = min_risk_for_target_return(mu, C, t, allow_short)
        risks.append(port_risk(w, C))
        weights.append(w)
    return targets, np.array(risks), np.array(weights)


def run_three_asset_analysis():
    print("\n" + "=" * 70)
    print("PART 1: THREE-ASSET MARKOWITZ ANALYSIS")
    print("=" * 70)

    mu = np.array([0.10, 0.25, 0.15])
    C = np.array([
        [0.005, -0.010, 0.004],
        [-0.010, 0.040, -0.002],
        [0.004, -0.002, 0.023],
    ])
    rf = 0.08
    asset_names = ["Asset 1", "Asset 2", "Asset 3"]

    returns_u, risks_u, weights_u = efficient_frontier(mu, C, n_points=200, allow_short=True)
    gmv_w, gmv_r, gmv_s = global_min_variance_portfolio(mu, C, allow_short=True)

    upper_mask = returns_u >= gmv_r
    print("\n(A) Efficient frontier computed (short sales allowed).")
    print(f"    Global Minimum Variance Portfolio: return={gmv_r:.4f}, risk={gmv_s:.4f}")
    print(f"    Weights = {gmv_w}")

    eff_idx_pool = np.where(returns_u >= gmv_r)[0]
    sample_idx = eff_idx_pool[np.linspace(0, len(eff_idx_pool) - 1, 10).astype(int)]
    table_rows = []
    for i in sample_idx:
        w = weights_u[i]
        table_rows.append({
            "w1": w[0], "w2": w[1], "w3": w[2],
            "Return": returns_u[i], "Risk": risks_u[i],
        })
    table_df = pd.DataFrame(table_rows)
    print("\n(B) 10 sample portfolios on the efficient frontier:")
    print(table_df.to_string(index=False))

    target_risk = 0.15
    fine_returns, fine_risks, fine_weights = efficient_frontier(mu, C, n_points=4000, allow_short=True)
    upper = fine_returns >= gmv_r
    lower = ~upper

    def closest_at_risk(mask, risk_target):
        idx_pool = np.where(mask)[0]
        diffs = np.abs(fine_risks[idx_pool] - risk_target)
        best = idx_pool[np.argmin(diffs)]
        return fine_returns[best], fine_risks[best], fine_weights[best]

    max_ret, max_risk_actual, max_w = closest_at_risk(upper, target_risk)
    min_ret, min_risk_actual, min_w = closest_at_risk(lower, target_risk)

    print(f"\n(C) At ~{target_risk*100:.0f}% risk:")
    print(f"    Maximum return = {max_ret:.4f} (risk={max_risk_actual:.4f}), weights={max_w}")
    print(f"    Minimum return = {min_ret:.4f} (risk={min_risk_actual:.4f}), weights={min_w}")

    target_return = 0.18
    w_18 = min_risk_for_target_return(mu, C, target_return, allow_short=True)
    risk_18 = port_risk(w_18, C)
    print(f"\n(D) For {target_return*100:.0f}% return, minimum-risk portfolio:")
    print(f"    Weights = {w_18}, Risk = {risk_18:.4f}")

    mkt_w, mkt_r, mkt_s = tangency_portfolio(mu, C, rf, allow_short=True)
    print(f"\n(E) Market portfolio (rf = {rf*100:.0f}%):")
    print(f"    Weights = {mkt_w}, Return = {mkt_r:.4f}, Risk = {mkt_s:.4f}")
    cml_slope = (mkt_r - rf) / mkt_s
    print(f"    Capital Market Line: mu = {rf:.4f} + {cml_slope:.4f} * sigma")

    print("\n(F) Risky + risk-free combinations:")
    print("    A risk-free asset + the market portfolio gives ONE CML, so a "
          "target risk maps to exactly one point on it (alpha = target_risk "
          "/ mkt_s). A second, distinct portfolio at the same risk can be "
          "built by pairing the risk-free asset with a different (non-"
          "tangency) risky portfolio instead -- it is feasible but sits "
          "below the CML.")

    def rf_plus_risky(risky_w, risky_r, risky_s, target_risk):
        a = target_risk / risky_s
        r = rf + a * (risky_r - rf)
        return a, r

    combo_results = {}
    for target_r in (0.10, 0.25):
        print(f"\n    --- Target risk = {target_r*100:.0f}% ---")

        alpha1, ret1 = rf_plus_risky(mkt_w, mkt_r, mkt_s, target_r)
        rf_w1 = 1 - alpha1
        risky_w1 = alpha1 * mkt_w
        print(f"    Portfolio 1 (on CML, uses market portfolio):")
        print(f"      alpha (in market portfolio) = {alpha1:.4f}, risk-free weight = {rf_w1:.4f}")
        print(f"      risky asset weights = {risky_w1}")
        print(f"      combined return = {ret1:.4f}, combined risk = {target_r:.4f}")
        if alpha1 < 1:
            print("      -> Lending (part in risk-free asset).")
        elif alpha1 == 1:
            print("      -> Fully invested in the market portfolio.")
        else:
            print("      -> Borrowing at rf to leverage the market portfolio.")

        alpha2, ret2 = rf_plus_risky(gmv_w, gmv_r, gmv_s, target_r)
        rf_w2 = 1 - alpha2
        risky_w2 = alpha2 * gmv_w
        print(f"    Portfolio 2 (off CML, uses global min-variance portfolio instead):")
        print(f"      alpha (in GMV portfolio) = {alpha2:.4f}, risk-free weight = {rf_w2:.4f}")
        print(f"      risky asset weights = {risky_w2}")
        print(f"      combined return = {ret2:.4f}, combined risk = {target_r:.4f}")
        print(f"      -> Same risk ({target_r*100:.0f}%) as Portfolio 1 but LOWER return "
              f"({ret2:.4f} < {ret1:.4f}) since it is not on the CML.")
        combo_results[target_r] = dict(alpha1=alpha1, ret1=ret1, rf_w1=rf_w1,
                                        alpha2=alpha2, ret2=ret2, rf_w2=rf_w2)

    print("\n    Conclusion: at both 10% and 25% risk, two distinct risky+"
          "risk-free portfolios can be built with the same risk but "
          "different (generally lower) return, by pairing the risk-free "
          "asset with any risky portfolio other than the market portfolio. "
          "Only the market-portfolio combination is efficient (on the CML).")

    plt.figure(figsize=(9, 6))
    plt.plot(risks_u[upper_mask], returns_u[upper_mask], "g-", lw=2, label="Efficient Frontier")
    plt.plot(risks_u[~upper_mask], returns_u[~upper_mask], "b--", lw=1.5, label="Inefficient (lower) branch")
    plt.scatter([gmv_s], [gmv_r], color="black", zorder=5, label="Global Min-Variance Portfolio")
    plt.scatter([mkt_s], [mkt_r], color="orange", s=90, zorder=5, label="Market Portfolio")
    cml_x = np.linspace(0, max(risks_u) * 1.1, 100)
    cml_y = rf + cml_slope * cml_x
    plt.plot(cml_x, cml_y, "r-", lw=2, label="Capital Market Line")
    plt.axhline(rf, color="grey", lw=0.5)
    plt.xlabel("Risk (sigma)")
    plt.ylabel("Return (mu)")
    plt.title("Markowitz Efficient Frontier & Capital Market Line (3 Assets)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("part1_frontier_cml.png", dpi=120)
    plt.close()

    returns_c, risks_c, weights_c = efficient_frontier(mu, C, n_points=200, allow_short=False)

    np.random.seed(0)
    rand_w = np.random.dirichlet(np.ones(3), 6000)
    rand_r = rand_w @ mu
    rand_s = np.sqrt(np.einsum("ij,jk,ik->i", rand_w, C, rand_w))

    pairs = [(0, 1), (0, 2), (1, 2)]
    pair_curves = {}
    for i, j in pairs:
        mu_p, C_p = mu[[i, j]], C[np.ix_([i, j], [i, j])]
        r_vals = np.linspace(min(mu_p), max(mu_p), 100)
        s_vals = [port_risk(min_risk_for_target_return(mu_p, C_p, r, allow_short=False), C_p)
                  for r in r_vals]
        pair_curves[(i, j)] = (r_vals, s_vals)

    plt.figure(figsize=(9, 6))
    plt.scatter(rand_s, rand_r, s=2, alpha=0.25, color="lightgrey", label="Feasible Region (long-only)")
    plt.plot(risks_c, returns_c, "r-", lw=2, label="Minimum Variance Curve (no short sales)")
    for (i, j), (r, s) in pair_curves.items():
        plt.plot(s, r, "--", label=f"{asset_names[i]} & {asset_names[j]} only")
    plt.xlabel("Risk (sigma)")
    plt.ylabel("Return (mu)")
    plt.title("Long-Only Minimum Variance Curve, Feasible Region & Pairwise Curves")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("part1_constrained_frontier.png", dpi=120)
    plt.close()

    plt.figure(figsize=(9, 5))
    for k in range(3):
        plt.plot(returns_u, weights_u[:, k], label=f"w{k+1}")
    plt.xlabel("Portfolio Return (mu)")
    plt.ylabel("Weight")
    plt.title("Portfolio Weights Along the Minimum Variance Curve")
    plt.axhline(0, color="grey", lw=0.5)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("part1_weights.png", dpi=120)
    plt.close()

    C_inv = np.linalg.inv(C)
    ones = np.ones(len(mu))
    A = ones @ C_inv @ mu
    B = mu @ C_inv @ mu
    C1 = ones @ C_inv @ ones
    D = B * C1 - A ** 2
    g = C_inv @ (B * ones - A * mu) / D
    h = C_inv @ (C1 * mu - A * ones) / D

    print("\nEquation satisfied by weights on the minimum-variance curve:")
    print("  w(mu_p) = g + h * mu_p")
    print(f"  g = {g}")
    print(f"  h = {h}")
    print(f"  A = {A:.6f}, B = {B:.6f}, C1 = {C1:.6f}, D = {D:.6f}")

    return dict(mu=mu, C=C, rf=rf, mkt_w=mkt_w, mkt_r=mkt_r, mkt_s=mkt_s,
                gmv_w=gmv_w, gmv_r=gmv_r, gmv_s=gmv_s, cml_slope=cml_slope,
                table_df=table_df, max_ret=max_ret, max_risk_actual=max_risk_actual, max_w=max_w,
                min_ret=min_ret, min_risk_actual=min_risk_actual, min_w=min_w,
                w_18=w_18, risk_18=risk_18, combo_results=combo_results,
                g=g, h=h, A=A, B=B, C1=C1, D=D)


def load_returns(path):
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    df.set_index("Date", inplace=True)
    returns = df.pct_change().dropna()
    return returns


def beta_covariance_method(stock_returns, market_returns):
    cov = np.cov(stock_returns, market_returns)[0, 1]
    var_m = np.var(market_returns, ddof=1)
    return cov / var_m


def beta_regression_method(stock_returns, market_returns):
    slope, _ = np.polyfit(market_returns, stock_returns, 1)
    return slope


def capm_analysis(path, exchange_label, rf=0.05):
    print("\n" + "=" * 70)
    print(f"PART 2: {exchange_label} ANALYSIS")
    print("=" * 70)

    returns = load_returns(path)
    market_col = returns.columns[-1]
    market = returns[market_col]

    index_stocks = returns.columns[0:10]
    nonindex_stocks = returns.columns[10:20]

    mu_market = market.mean() * 252
    risk_market = market.std() * np.sqrt(252)
    print(f"\nMarket ({market_col}) annualized return = {mu_market*100:.2f}%")
    print(f"Market ({market_col}) annualized risk   = {risk_market*100:.2f}%")

    group_stats = {}
    for group_name, cols in [("In-Index Stocks", index_stocks), ("Non-Index Stocks", nonindex_stocks)]:
        sub = returns[cols]
        mu = sub.mean().values * 252
        C = sub.cov().values * 252

        ret_grid, risk_grid, w_grid = efficient_frontier(mu, C, n_points=150, allow_short=False)
        gmv_w, gmv_r, gmv_s = global_min_variance_portfolio(mu, C, allow_short=False)
        upper = ret_grid >= gmv_r

        tan_w, tan_r, tan_s = tangency_portfolio(mu, C, rf, allow_short=False)

        plt.figure(figsize=(9, 6))
        plt.plot(risk_grid[upper], ret_grid[upper], "g-", lw=2, label="Efficient Frontier")
        plt.plot(risk_grid[~upper], ret_grid[~upper], "b--", lw=1.2, label="Lower branch")
        plt.scatter([gmv_s], [gmv_r], color="black", zorder=5, label="Min-Variance Portfolio")
        plt.scatter([tan_s], [tan_r], color="orange", s=90, zorder=5, label="Tangency (Market) Portfolio")
        cml_slope = (tan_r - rf) / tan_s
        cml_x = np.linspace(0, max(risk_grid) * 1.1, 100)
        plt.plot(cml_x, rf + cml_slope * cml_x, "r-", lw=2, label="Capital Market Line")
        plt.xlabel("Risk (annualized sigma)")
        plt.ylabel("Return (annualized mu)")
        plt.title(f"{exchange_label} - {group_name}: Efficient Frontier & CML")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        fname = f"part2_{exchange_label.replace(' ', '_')}_{group_name.replace(' ', '_')}.png"
        plt.savefig(fname, dpi=120)
        plt.close()

        print(f"\n[{group_name}] Min-Variance Portfolio: return={gmv_r:.4f}, risk={gmv_s:.4f}")
        print(f"[{group_name}] Tangency Portfolio      : return={tan_r:.4f}, risk={tan_s:.4f}")
        print(f"[{group_name}] Tangency weights = {tan_w}")

        group_stats[group_name] = dict(mu=mu, C=C, cols=cols, gmv_r=gmv_r, gmv_s=gmv_s,
                                        tan_r=tan_r, tan_s=tan_s, tan_w=tan_w)

    all_cols = list(index_stocks) + list(nonindex_stocks)
    beta_cov, beta_reg, actual_ret, expected_ret = [], [], [], []
    for col in all_cols:
        s = returns[col]
        b_cov = beta_covariance_method(s.values, market.values)
        b_reg = beta_regression_method(s.values, market.values)
        beta_cov.append(b_cov)
        beta_reg.append(b_reg)
        actual_ret.append(s.mean() * 252)
        expected_ret.append(rf + b_cov * (mu_market - rf))

    beta_df = pd.DataFrame({
        "Stock": all_cols,
        "Beta (Covariance method)": beta_cov,
        "Beta (Regression method)": beta_reg,
        "Beta Diff": np.abs(np.array(beta_cov) - np.array(beta_reg)),
        "Actual Return": actual_ret,
        "CAPM Expected Return": expected_ret,
    })
    print(f"\n{exchange_label} -- Beta comparison & CAPM expected vs actual return:")
    print(beta_df.to_string(index=False))

    b_line = np.linspace(min(beta_cov) - 0.2, max(beta_cov) + 0.2, 100)
    sml = rf + b_line * (mu_market - rf)

    plt.figure(figsize=(9, 6))
    plt.plot(b_line, sml, "r-", lw=2, label="Security Market Line (SML)")
    plt.scatter(beta_cov[:10], actual_ret[:10], color="green", label="In-Index Stocks", zorder=5)
    plt.scatter(beta_cov[10:], actual_ret[10:], color="purple", marker="^", label="Non-Index Stocks", zorder=5)
    for i, name in enumerate(all_cols):
        plt.annotate(name.split(".")[0],
                     (beta_cov[i], actual_ret[i]), fontsize=7,
                     xytext=(3, 3), textcoords="offset points")
    plt.xlabel("Beta")
    plt.ylabel("Return")
    plt.title(f"Security Market Line -- {exchange_label} (rf = {rf*100:.0f}%)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f"part2_{exchange_label.replace(' ', '_')}_SML.png", dpi=120)
    plt.close()

    print(f"\n{exchange_label} -- CAPM inference (stock above SML = undervalued / "
          "outperforming for its risk; below = overvalued / underperforming):")
    for i, name in enumerate(all_cols):
        gap = actual_ret[i] - expected_ret[i]
        verdict = "ABOVE SML (outperforming)" if gap > 0 else "BELOW SML (underperforming)"
        print(f"  {name:<16} beta={beta_cov[i]:.3f}  actual={actual_ret[i]:.4f}  "
              f"expected={expected_ret[i]:.4f}  -> {verdict}")

    return dict(beta_df=beta_df, mu_market=mu_market, risk_market=risk_market,
                group_stats=group_stats, market_col=market_col)


if __name__ == "__main__":
    run_three_asset_analysis()
    BSE_PATH = "bsedata1.csv"
    NSE_PATH = "nsedata1.csv"
    capm_analysis(BSE_PATH, "BSE Sensex", rf=0.05)
    capm_analysis(NSE_PATH, "NSE Nifty 50", rf=0.05)