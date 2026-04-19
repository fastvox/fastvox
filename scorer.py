"""
Computes a composite score for each ticker across four signals.

Signal weights (sum to 100):
  pre-market gap   35 pts  — strongest intraday predictor
  volume spike     25 pts  — confirms conviction behind the move
  news sentiment   25 pts  — fundamental catalyst
  momentum 5d      15 pts  — trend context
"""
import pandas as pd


# ── individual signal scorers ────────────────────────────────────────────────

def score_gap(premarket_price: float | None, prev_close: float) -> float:
    """
    Score based on pre-market % gap vs previous close.
    Capped at 35 points.  Negative gaps score 0.
    """
    if premarket_price is None or prev_close <= 0:
        return 0.0
    gap_pct = (premarket_price - prev_close) / prev_close * 100
    if gap_pct <= 0:
        return 0.0
    # 1% gap → ~7 pts, 3% → ~18 pts, 5%+ → 35 pts
    return min(35.0, gap_pct * 7.0)


def score_volume(last_vol: float, avg_vol_30: float) -> float:
    """
    Score based on volume ratio vs 30-day average.
    Capped at 25 points.
    """
    if avg_vol_30 <= 0:
        return 0.0
    ratio = last_vol / avg_vol_30
    if ratio < 1.0:
        return 0.0
    # 1.5x → ~8 pts, 2x → ~16 pts, 3x+ → 25 pts
    return min(25.0, (ratio - 1.0) * 12.5)


def score_sentiment(sentiment: float) -> float:
    """
    Map sentiment in [-1, 1] → [0, 25].
    """
    return max(0.0, sentiment * 25.0)


def score_momentum(momentum_5d: float) -> float:
    """
    Score based on 5-day price momentum %.
    Capped at 15 points.  Negative momentum scores 0.
    """
    if momentum_5d <= 0:
        return 0.0
    # 2% → ~6 pts, 5% → ~12 pts, 7%+ → 15 pts
    return min(15.0, momentum_5d * 2.0)


# ── composite scorer ─────────────────────────────────────────────────────────

def compute_scores(
    price_df: pd.DataFrame,
    premarket_map: dict[str, float | None],
    sentiment_map: dict[str, float],
) -> pd.DataFrame:
    """
    Returns a DataFrame with per-ticker scores and a composite total.
    """
    records = []

    for _, row in price_df.iterrows():
        ticker = row["ticker"]
        pm_price = premarket_map.get(ticker)

        s_gap = score_gap(pm_price, row["prev_close"])
        s_vol = score_volume(row["last_vol"], row["avg_vol_30"])
        s_sent = score_sentiment(sentiment_map.get(ticker, 0.0))
        s_mom = score_momentum(row["momentum_5d"])
        total = s_gap + s_vol + s_sent + s_mom

        gap_pct = (
            (pm_price - row["prev_close"]) / row["prev_close"] * 100
            if pm_price and row["prev_close"] > 0
            else None
        )
        vol_ratio = row["last_vol"] / row["avg_vol_30"] if row["avg_vol_30"] > 0 else None

        records.append({
            "ticker": ticker,
            "score": round(total, 1),
            "score_gap": round(s_gap, 1),
            "score_volume": round(s_vol, 1),
            "score_sentiment": round(s_sent, 1),
            "score_momentum": round(s_mom, 1),
            "gap_pct": round(gap_pct, 2) if gap_pct is not None else None,
            "vol_ratio": round(vol_ratio, 2) if vol_ratio is not None else None,
            "momentum_5d": round(row["momentum_5d"], 2),
            "prev_close": row["prev_close"],
            "premarket_price": pm_price,
        })

    df = pd.DataFrame(records)
    df = df.sort_values("score", ascending=False).reset_index(drop=True)
    return df
