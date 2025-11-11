"""Day 11 helper: summary statistics and a Welch t statistic for two methods."""
import math
import statistics

# Two-sided 95% critical t-values by degrees of freedom (small table).
T_CRIT = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365,
          8: 2.306, 9: 2.262, 10: 2.228, 15: 2.131, 20: 2.086, 30: 2.042}


def t_critical(df):
    """Look up the nearest tabulated critical value at or below df."""
    usable = [k for k in T_CRIT if k <= df]
    return T_CRIT[max(usable)] if usable else T_CRIT[1]


def summarise(values):
    """Return mean, sd, SEM and 95% CI half-width."""
    n = len(values)
    mean = statistics.mean(values)
    sd = statistics.stdev(values)
    sem = sd / math.sqrt(n)
    return {"n": n, "mean": mean, "sd": sd, "sem": sem, "ci95": t_critical(n - 1) * sem}


def welch_t(a, b):
    """Return Welch's t statistic and approximate degrees of freedom."""
    va, vb = statistics.variance(a) / len(a), statistics.variance(b) / len(b)
    t = (statistics.mean(a) - statistics.mean(b)) / math.sqrt(va + vb)
    df = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    return t, df


def fmt(s):
    """Format as 'mean +/- sd (n=..)' for tables."""
    return f"{s['mean']:.2f} +/- {s['sd']:.2f} (n={s['n']})"


if __name__ == "__main__":
    method_a = [91.5, 90.8, 92.1, 91.0, 91.9, 90.7]
    method_b = [89.9, 89.2, 90.4, 88.8, 89.7, 90.1]
    sa, sb = summarise(method_a), summarise(method_b)
    print("Method A:", fmt(sa), "| 95% CI +/-", round(sa["ci95"], 2))
    print("Method B:", fmt(sb), "| 95% CI +/-", round(sb["ci95"], 2))
    t, df = welch_t(method_a, method_b)
    print(f"Welch t = {t:.2f}, df = {df:.1f}, critical = {t_critical(int(df))}")
    print("Exceeds critical value:", abs(t) > t_critical(int(df)))
