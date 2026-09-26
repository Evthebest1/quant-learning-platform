import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from style import plt, COLORS, save
import numpy as np
from matplotlib.patches import FancyBboxPatch

MOD = "stage-3/time-series-analysis"


def box(ax, x, y, w, h, text, fc=None, fontsize=9.5, ec=None):
    fc = fc or COLORS["grid"]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.04",
                                 linewidth=1.2, edgecolor=ec or COLORS["muted"], facecolor=fc))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fontsize, color=COLORS["fg"])


def acf(x, max_lag):
    d = x - x.mean()
    denom = np.sum(d**2)
    return np.array([np.sum(d[k:] * d[:-k]) / denom for k in range(1, max_lag + 1)])


def pacf_from_acf(r, max_lag):
    """Durbin-Levinson recursion. r[k] = theoretical ACF at lag k, r[0]=1."""
    phi = np.zeros((max_lag + 1, max_lag + 1))
    pacf = np.zeros(max_lag + 1)
    phi[1, 1] = r[1]
    pacf[1] = r[1]
    for k in range(2, max_lag + 1):
        num = r[k] - sum(phi[k - 1, j] * r[k - j] for j in range(1, k))
        den = 1 - sum(phi[k - 1, j] * r[j] for j in range(1, k))
        phi[k, k] = num / den
        for j in range(1, k):
            phi[k, j] = phi[k - 1, j] - phi[k, k] * phi[k - 1, k - j]
        pacf[k] = phi[k, k]
    return pacf[1:]


# ---------------------------------------------------------------------------
# 01: prices drift, returns don't
# ---------------------------------------------------------------------------
def diagram_01():
    rng = np.random.default_rng(7)
    log_ret = rng.normal(0.0005, 0.01, size=1000)
    prices = 100 * np.exp(np.cumsum(log_ret))
    t = np.arange(1000)
    half = 500

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 5.0), sharex=True)
    ax1.plot(t, prices, color=COLORS["accent"], linewidth=1.2)
    ax1.plot([0, half], [prices[:half].mean()] * 2, color=COLORS["blue"], linewidth=1.8, linestyle="--")
    ax1.plot([half, 1000], [prices[half:].mean()] * 2, color=COLORS["blue"], linewidth=1.8, linestyle="--")
    ax1.axvline(half, color=COLORS["grid"], linewidth=1)
    ax1.annotate(f"1st-half mean\n{prices[:half].mean():.0f}", xy=(250, prices[:half].mean()),
                 xytext=(60, prices[:half].mean() + 12), fontsize=8, color=COLORS["fg"])
    ax1.annotate(f"2nd-half mean\n{prices[half:].mean():.0f}", xy=(750, prices[half:].mean()),
                 xytext=(700, prices[half:].mean() - 22), fontsize=8, color=COLORS["fg"])
    ax1.set_ylabel("Price")
    ax1.set_title("Price: the \"average\" depends on which window you pick")

    ax2.plot(t, log_ret, color=COLORS["muted"], linewidth=0.5, alpha=0.8)
    ax2.axhline(log_ret.mean(), color=COLORS["accent"], linewidth=1.6)
    ax2.axvline(half, color=COLORS["grid"], linewidth=1)
    ax2.set_ylabel("Log return")
    ax2.set_xlabel("Day")
    ax2.set_title("Return: hovers around the same mean in both halves")
    fig.tight_layout()
    save(fig, f"{MOD}/01-prices-vs-returns-stationarity")


# ---------------------------------------------------------------------------
# 02a: correlogram — white noise vs a series with memory
# ---------------------------------------------------------------------------
def diagram_02a():
    rng = np.random.default_rng(42)
    T = 1000
    noise = rng.normal(0, 1, T)
    ar = np.zeros(T)
    for t in range(1, T):
        ar[t] = 0.5 * ar[t - 1] + noise[t]
    band = 1.96 / np.sqrt(T)
    lags = np.arange(1, 6)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2), sharey=True)
    for ax, series, title in [(ax1, noise, "White noise"), (ax2, ar, "Series with memory (φ=0.5)")]:
        rho = acf(series, 5)
        colors = [COLORS["accent"] if abs(r) > band else COLORS["muted"] for r in rho]
        ax.bar(lags, rho, color=colors, width=0.5)
        ax.axhline(band, color=COLORS["blue"], linewidth=1, linestyle="--")
        ax.axhline(-band, color=COLORS["blue"], linewidth=1, linestyle="--")
        ax.axhline(0, color=COLORS["grid"], linewidth=1)
        ax.set_title(title, fontsize=9.5)
        ax.set_xlabel("Lag k")
        ax.set_xticks(lags)
    ax1.set_ylabel("Sample autocorrelation")
    fig.suptitle("A correlogram: bars outside the dashed 95% band are real memory", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    save(fig, f"{MOD}/02-correlogram-white-noise-vs-memory")


# ---------------------------------------------------------------------------
# 02b: returns uncorrelated, squared returns not (volatility clustering preview)
# ---------------------------------------------------------------------------
def diagram_02b():
    rng = np.random.default_rng(3)
    omega, alpha, beta = 0.000002, 0.08, 0.90
    T = 3000
    r = np.zeros(T)
    var = np.full(T, omega / (1 - alpha - beta))
    for t in range(1, T):
        var[t] = omega + alpha * r[t - 1] ** 2 + beta * var[t - 1]
        r[t] = np.sqrt(var[t]) * rng.normal()
    band = 1.96 / np.sqrt(T)
    lags = np.arange(1, 11)
    rho_r = acf(r, 10)
    rho_r2 = acf(r**2, 10)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.2), sharey=False)
    ax1.bar(lags, rho_r, color=COLORS["muted"], width=0.5)
    ax1.axhline(band, color=COLORS["blue"], linewidth=1, linestyle="--")
    ax1.axhline(-band, color=COLORS["blue"], linewidth=1, linestyle="--")
    ax1.axhline(0, color=COLORS["grid"], linewidth=1)
    ax1.set_title("Returns: inside the band", fontsize=9.5)
    ax1.set_xlabel("Lag k")
    ax1.set_ylabel("Autocorrelation")

    ax2.bar(lags, rho_r2, color=COLORS["accent"], width=0.5)
    ax2.axhline(band, color=COLORS["blue"], linewidth=1, linestyle="--")
    ax2.axhline(-band, color=COLORS["blue"], linewidth=1, linestyle="--")
    ax2.axhline(0, color=COLORS["grid"], linewidth=1)
    ax2.set_title("Squared returns: persistently high", fontsize=9.5)
    ax2.set_xlabel("Lag k")

    fig.suptitle("Direction is unpredictable; the size of moves is not", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    save(fig, f"{MOD}/02-returns-vs-squared-returns-acf")


# ---------------------------------------------------------------------------
# 03: ACF/PACF signatures — AR(1), MA(1), AR(2)
# ---------------------------------------------------------------------------
def diagram_03():
    max_lag = 8
    lags = np.arange(1, max_lag + 1)

    # AR(1), phi=0.6
    phi = 0.6
    r_ar1 = np.array([phi**k for k in range(max_lag + 1)])
    p_ar1 = pacf_from_acf(r_ar1, max_lag)

    # MA(1), theta=0.5
    theta = 0.5
    r_ma1 = np.zeros(max_lag + 1)
    r_ma1[0] = 1
    r_ma1[1] = theta / (1 + theta**2)
    p_ma1 = pacf_from_acf(r_ma1, max_lag)

    # AR(2), phi1=0.5, phi2=0.2 (matches Lesson 4's example process)
    phi1, phi2 = 0.5, 0.2
    r_ar2 = np.zeros(max_lag + 1)
    r_ar2[0] = 1
    r_ar2[1] = phi1 / (1 - phi2)
    for k in range(2, max_lag + 1):
        r_ar2[k] = phi1 * r_ar2[k - 1] + phi2 * r_ar2[k - 2]
    p_ar2 = pacf_from_acf(r_ar2, max_lag)

    fig, axes = plt.subplots(2, 3, figsize=(6.4, 4.6), sharex=True)
    cols = [("AR(1), φ=0.6", r_ar1[1:], p_ar1), ("MA(1), θ=0.5", r_ma1[1:], p_ma1),
            ("AR(2), φ₁=0.5, φ₂=0.2", r_ar2[1:], p_ar2)]
    for j, (title, rho, pac) in enumerate(cols):
        axes[0, j].bar(lags, rho, color=COLORS["accent"], width=0.5)
        axes[0, j].axhline(0, color=COLORS["grid"], linewidth=1)
        axes[0, j].set_title(title, fontsize=9)
        axes[0, j].set_ylim(-0.3, 1.0)
        axes[1, j].bar(lags, pac, color=COLORS["blue"], width=0.5)
        axes[1, j].axhline(0, color=COLORS["grid"], linewidth=1)
        axes[1, j].set_ylim(-0.3, 1.0)
        axes[1, j].set_xlabel("Lag", fontsize=8.5)
        for ax in (axes[0, j], axes[1, j]):
            ax.tick_params(labelsize=7.5)
    axes[0, 0].set_ylabel("ACF", fontsize=9)
    axes[1, 0].set_ylabel("PACF", fontsize=9)
    fig.suptitle("AR decays gradually; MA cuts off; AR(2) needs two PACF spikes", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    save(fig, f"{MOD}/03-acf-pacf-signatures")


# ---------------------------------------------------------------------------
# 04: AIC/BIC vs model order — where each criterion picks its minimum
# ---------------------------------------------------------------------------
def diagram_04():
    rng = np.random.default_rng(1)
    T = 500
    x = np.zeros(T)
    for t in range(2, T):
        x[t] = 0.1 + 0.5 * x[t - 1] + 0.2 * x[t - 2] + rng.normal()

    def fit_ar(x, p, max_p=4):
        y = x[max_p:]
        X = np.column_stack([np.ones(len(y))] + [x[max_p - k:len(x) - k] for k in range(1, p + 1)])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ beta
        n = len(y)
        sigma2 = np.sum(resid**2) / n
        loglik = -0.5 * n * (np.log(2 * np.pi * sigma2) + 1)
        k = p + 2
        return -2 * loglik + 2 * k, -2 * loglik + k * np.log(n)

    orders = range(5)
    aics, bics = zip(*[fit_ar(x, p) for p in orders])

    fig, ax = plt.subplots()
    ax.plot(orders, aics, color=COLORS["accent"], marker="o", markersize=6, label="AIC")
    ax.plot(orders, bics, color=COLORS["blue"], marker="o", markersize=6, label="BIC")
    aic_min, bic_min = np.argmin(aics), np.argmin(bics)
    ax.annotate(f"AIC picks AR({aic_min})", xy=(aic_min, aics[aic_min]), xytext=(aic_min + 0.3, aics[aic_min] + 12),
                fontsize=8.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.annotate(f"BIC picks AR({bic_min})\n(the true order)", xy=(bic_min, bics[bic_min]),
                xytext=(bic_min - 1.6, bics[bic_min] + 22),
                fontsize=8.5, color=COLORS["fg"], arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("AR order p")
    ax.set_ylabel("Information criterion")
    ax.set_xticks(list(orders))
    ax.set_title("BIC's heavier penalty favours the simpler, true model")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/04-aic-bic-vs-order")


# ---------------------------------------------------------------------------
# 05a: a GARCH path — return clustering and the conditional volatility that
# tracks it
# ---------------------------------------------------------------------------
def diagram_05a():
    rng = np.random.default_rng(3)
    omega, alpha, beta = 0.000002, 0.08, 0.90
    T = 1000
    r = np.zeros(T)
    var = np.full(T, omega / (1 - alpha - beta))
    for t in range(1, T):
        var[t] = omega + alpha * r[t - 1] ** 2 + beta * var[t - 1]
        r[t] = np.sqrt(var[t]) * rng.normal()
    vol_pct = np.sqrt(var) * 100
    t = np.arange(T)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.6), sharex=True)
    ax1.plot(t, r * 100, color=COLORS["accent"], linewidth=0.6)
    ax1.set_ylabel("Daily return (%)")
    ax1.set_title("Big moves cluster together, so do quiet spells")
    ax2.plot(t, vol_pct, color=COLORS["blue"], linewidth=1.2)
    ax2.axhline(np.sqrt(omega / (1 - alpha - beta)) * 100, color=COLORS["muted"], linewidth=1.2, linestyle="--")
    ax2.set_ylabel("Conditional vol (%)")
    ax2.set_xlabel("Day")
    ax2.set_title("GARCH(1,1): the conditional volatility that tracks it")
    fig.tight_layout()
    save(fig, f"{MOD}/05-garch-returns-and-volatility")


# ---------------------------------------------------------------------------
# 05b: volatility forecast mean-reverting to the long-run level after a shock
# ---------------------------------------------------------------------------
def diagram_05b():
    omega, alpha, beta = 0.000002, 0.08, 0.90
    V_L = omega / (1 - alpha - beta)
    sigma2_next = 0.000164  # from the lesson's post-shock example
    h = np.arange(1, 61)
    forecast = V_L + (alpha + beta) ** (h - 1) * (sigma2_next - V_L)
    vol_fc = np.sqrt(forecast) * 100

    fig, ax = plt.subplots()
    ax.plot(h, vol_fc, color=COLORS["accent"], linewidth=2)
    ax.axhline(np.sqrt(V_L) * 100, color=COLORS["muted"], linewidth=1.4, linestyle="--",
               label=f"Long-run volatility ≈ {np.sqrt(V_L)*100:.1f}%")
    half_life = np.log(0.5) / np.log(alpha + beta)
    ax.axvline(half_life, color=COLORS["blue"], linewidth=1, linestyle=":")
    ax.annotate(f"half-life ≈ {half_life:.0f} days", xy=(half_life, vol_fc[int(half_life)]),
                xytext=(half_life + 4, vol_fc[int(half_life)] + 0.05), fontsize=8.5, color=COLORS["fg"],
                arrowprops=dict(arrowstyle="->", color=COLORS["fg"], lw=0.8))
    ax.set_xlabel("Days ahead")
    ax.set_ylabel("Forecast daily volatility (%)")
    ax.set_title("After a shock, the volatility forecast decays slowly to V_L")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/05-garch-volatility-forecast-decay")


# ---------------------------------------------------------------------------
# 06: cointegrated pair — two wandering prices, one stationary spread
# ---------------------------------------------------------------------------
def diagram_06():
    rng = np.random.default_rng(10)
    T = 1000
    x = np.cumsum(rng.normal(0, 0.01, T)) + 4.0
    s = np.zeros(T)
    for t in range(1, T):
        s[t] = 0.9 * s[t - 1] + rng.normal(0, 0.01)
    y = 0.2 + 1.5 * x + s
    t = np.arange(T)
    mu, sd = s.mean(), s.std()

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.8), sharex=True)
    ax1.plot(t, y, color=COLORS["accent"], linewidth=1, label="log price Y")
    ax1.plot(t, 1.5 * x, color=COLORS["blue"], linewidth=1, label="1.5 × log price X")
    ax1.set_ylabel("Log price")
    ax1.set_title("Two boats tied by a rope: each wanders, together")
    ax1.legend(fontsize=8, loc="upper left")

    ax2.plot(t, s, color=COLORS["fg"], linewidth=0.8)
    ax2.axhline(mu, color=COLORS["muted"], linewidth=1.2, linestyle="--")
    ax2.axhline(mu + 2 * sd, color=COLORS["red"], linewidth=1, linestyle=":")
    ax2.axhline(mu - 2 * sd, color=COLORS["red"], linewidth=1, linestyle=":")
    ax2.annotate("z = +2: short the spread", xy=(50, mu + 2 * sd), xytext=(50, mu + 2 * sd + 0.012),
                 fontsize=8, color=COLORS["fg"])
    ax2.set_ylabel("Spread $s_t$")
    ax2.set_xlabel("Day")
    ax2.set_title("The rope: the spread keeps snapping back to its mean")
    fig.tight_layout()
    save(fig, f"{MOD}/06-cointegrated-pair-and-spread")


# ---------------------------------------------------------------------------
# 07a: walk-forward testing — expanding vs rolling window, on a timeline
# ---------------------------------------------------------------------------
def diagram_07a():
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.4))
    for ax in (ax1, ax2):
        ax.axis("off"); ax.grid(False); ax.set_xlim(0, 10); ax.set_ylim(0, 4.2)

    # expanding window: 3 successive origins, training block grows each time
    starts = [0.3, 0.3, 0.3]
    widths = [2.0, 3.2, 4.4]
    for i, (s, w) in enumerate(zip(starts, widths)):
        y = 3.2 - i * 1.2
        box(ax1, s, y, w, 0.7, "train", fc=COLORS["blue"], fontsize=8.5)
        box(ax1, s + w + 0.1, y, 0.5, 0.7, "▶", fc=COLORS["accent"], fontsize=8)
    ax1.set_title("Expanding window: training block grows, forecast rolls forward one step at a time",
                  fontsize=9.5, loc="left")

    # rolling window: fixed-width block slides forward
    starts2 = [0.3, 1.5, 2.7]
    for i, s in enumerate(starts2):
        y = 3.2 - i * 1.2
        box(ax2, s, y, 3.0, 0.7, "train", fc=COLORS["blue"], fontsize=8.5)
        box(ax2, s + 3.1, y, 0.5, 0.7, "▶", fc=COLORS["accent"], fontsize=8)
    ax2.set_title("Rolling window: fixed-size block slides forward, oldest data dropped",
                  fontsize=9.5, loc="left")

    fig.tight_layout()
    save(fig, f"{MOD}/07-walk-forward-windows")


# ---------------------------------------------------------------------------
# 07b: in-sample lies — real weak signal vs overfit noise, in vs out of sample
# ---------------------------------------------------------------------------
def diagram_07b():
    # Real, weak signal: AR(1) phi=0.1
    rng = np.random.default_rng(5)
    T = 2000
    r = np.zeros(T)
    for t in range(1, T):
        r[t] = 0.1 * r[t - 1] + rng.normal(0, 1)
    split = 1000
    phi_hat, c_hat = np.polyfit(r[:split - 1], r[1:split], 1)
    pred_in = c_hat + phi_hat * r[:split - 1]
    bench_in = r[:split].mean()
    r2_in_real = 1 - np.sum((r[1:split] - pred_in) ** 2) / np.sum((r[1:split] - bench_in) ** 2)
    pred_out = c_hat + phi_hat * r[split - 1:-1]
    r2_out_real = 1 - np.sum((r[split:] - pred_out) ** 2) / np.sum((r[split:] - r[:split].mean()) ** 2)

    # Overfit: AR(10) on pure noise (lesson's Example 2 numbers)
    r2_in_noise, r2_out_noise = 0.0131, -0.019

    fig, ax = plt.subplots()
    labels = ["Real weak signal\n(AR(1), φ=0.1)", "Overfit noise\n(AR(10) on noise)"]
    x = np.arange(2)
    w = 0.32
    ax.bar(x - w / 2, [r2_in_real, r2_in_noise], width=w, color=COLORS["accent"], label="In-sample R²")
    ax.bar(x + w / 2, [r2_out_real, r2_out_noise], width=w, color=COLORS["blue"], label="Out-of-sample R²")
    ax.axhline(0, color=COLORS["grid"], linewidth=1)
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=9)
    ax.set_ylabel("R²")
    ax.set_title("In-sample fit can't tell a real edge from overfit noise")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/07-in-sample-vs-out-of-sample")


# ---------------------------------------------------------------------------
# 08a: Kalman filter — tracking a hidden random walk through noisy observations
# ---------------------------------------------------------------------------
def diagram_08a():
    rng = np.random.default_rng(21)
    T, Q, R = 500, 0.01, 0.25
    true = 100 + np.cumsum(rng.normal(0, np.sqrt(Q), T))
    obs = true + rng.normal(0, np.sqrt(R), T)

    x_hat, P = obs[0], 1.0
    est, gains = np.zeros(T), np.zeros(T)
    for t in range(T):
        P_pred = P + Q
        K = P_pred / (P_pred + R)
        x_hat = x_hat + K * (obs[t] - x_hat)
        P = (1 - K) * P_pred
        est[t], gains[t] = x_hat, K

    n = 150
    t = np.arange(n)
    fig, ax = plt.subplots()
    ax.scatter(t, obs[:n], color=COLORS["muted"], s=8, alpha=0.6, label="Noisy observations")
    ax.plot(t, true[:n], color=COLORS["blue"], linewidth=1.4, linestyle="--", label="True hidden value")
    ax.plot(t, est[:n], color=COLORS["accent"], linewidth=1.8, label="Kalman filter estimate")
    ax.set_xlabel("Day")
    ax.set_ylabel("Value")
    ax.set_title("The filter tracks the truth far more closely than any single print")
    ax.legend(fontsize=8, loc="upper left")
    save(fig, f"{MOD}/08-kalman-filter-tracking")


# ---------------------------------------------------------------------------
# 08b: the Kalman gain settles to a steady state
# ---------------------------------------------------------------------------
def diagram_08b():
    rng = np.random.default_rng(21)
    T, Q, R = 500, 0.01, 0.25
    obs = 100 + np.cumsum(rng.normal(0, np.sqrt(Q), T)) + rng.normal(0, np.sqrt(R), T)
    x_hat, P = obs[0], 1.0
    gains = np.zeros(T)
    for t in range(T):
        P_pred = P + Q
        K = P_pred / (P_pred + R)
        x_hat = x_hat + K * (obs[t] - x_hat)
        P = (1 - K) * P_pred
        gains[t] = K
    steady = (Q + np.sqrt(Q**2 + 4 * Q * R)) / 2 / ((Q + np.sqrt(Q**2 + 4 * Q * R)) / 2 + R)

    fig, ax = plt.subplots()
    ax.plot(np.arange(T), gains, color=COLORS["accent"], linewidth=1.8)
    ax.axhline(steady, color=COLORS["muted"], linewidth=1.2, linestyle="--", label=f"Steady-state gain ≈ {steady:.3f}")
    ax.set_xlabel("Day")
    ax.set_ylabel("Kalman gain $K_t$")
    ax.set_title("The gain starts high, then settles: more data, less reacting")
    ax.legend(fontsize=8.5)
    save(fig, f"{MOD}/08-kalman-gain-settling")


if __name__ == "__main__":
    diagram_01()
    diagram_02a()
    diagram_02b()
    diagram_03()
    diagram_04()
    diagram_05a()
    diagram_05b()
    diagram_06()
    diagram_07a()
    diagram_07b()
    diagram_08a()
    diagram_08b()
