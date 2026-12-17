"""Measure how one changed observation affects a least-squares fit."""
from statistics import mean


def fit(x: list[int], y: list[int]) -> tuple[float, float]:
    if len(x) != len(y) or len(set(x)) < 2:
        raise ValueError("Provide paired values with at least two distinct inputs.")
    x_bar, y_bar = mean(x), mean(y)
    numerator = sum((a - x_bar) * (b - y_bar) for a, b in zip(x, y, strict=True))
    slope = numerator / sum((a - x_bar) ** 2 for a in x)
    return slope, y_bar - slope * x_bar


if __name__ == "__main__":
    # Synthetic request rates (requests/s) and response times (ms).
    rates = [10, 20, 30, 40, 50]
    print("scenario,slope,intercept_ms,prediction_at_60_ms")
    for scenario, spike in [("baseline", None), ("mid_load", 2), ("high_load", 4)]:
        latency = [60, 70, 80, 90, 100]
        if spike is not None:
            latency[spike] += 50
        slope, intercept = fit(rates, latency)
        print(f"{scenario},{slope:.1f},{intercept:.1f},{60*slope+intercept:.1f}")
