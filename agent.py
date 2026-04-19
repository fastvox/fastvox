#!/usr/bin/env python3
"""
FastVox Stock Prediction Agent
================================
Ranks stocks by their likelihood of a large intraday rise today.
Run before 9:30 AM ET for best results (pre-market data available).

Usage:
    python agent.py              # analyse full watchlist, show top 5
    python agent.py --top 3      # show top 3
    python agent.py --tickers NVDA AAPL TSLA   # custom list
"""
import argparse
import sys
import time
from datetime import datetime

try:
    from colorama import Fore, Style, init as colorama_init
    colorama_init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False


from fetcher import WATCHLIST, fetch_price_data, fetch_premarket_quotes, fetch_news_headlines, score_news_sentiment
from scorer import compute_scores


# ── pretty printing ──────────────────────────────────────────────────────────

def c(text: str, color: str) -> str:
    if not HAS_COLOR:
        return text
    colors = {
        "green":  Fore.GREEN,
        "yellow": Fore.YELLOW,
        "red":    Fore.RED,
        "cyan":   Fore.CYAN,
        "bold":   Style.BRIGHT,
        "dim":    Style.DIM,
    }
    return colors.get(color, "") + str(text) + Style.RESET_ALL


def bar(score: float, max_score: float = 100, width: int = 20) -> str:
    filled = int(score / max_score * width)
    return "[" + "█" * filled + "░" * (width - filled) + "]"


def print_header():
    now = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
    print()
    print(c("=" * 62, "cyan"))
    print(c("  FastVox  ·  Stock Prediction Agent", "bold"))
    print(c(f"  {now}", "dim"))
    print(c("=" * 62, "cyan"))
    print()


def print_candidate(rank: int, row: dict, headlines: list[str]):
    ticker = row["ticker"]
    score = row["score"]

    # Score colour
    if score >= 60:
        score_col = "green"
    elif score >= 35:
        score_col = "yellow"
    else:
        score_col = "red"

    print(c(f"  #{rank}  {ticker:<6}  Score: {score:>5.1f}/100  {bar(score)}", score_col))
    print()

    # Signal breakdown
    gap_str = (
        f"+{row['gap_pct']:.2f}% pre-mkt  (→ {row['premarket_price']:.2f})"
        if row["gap_pct"] is not None and row["gap_pct"] > 0
        else "no pre-mkt gap data"
    )
    vol_str = (
        f"{row['vol_ratio']:.1f}x avg volume"
        if row["vol_ratio"] is not None
        else "vol data unavailable"
    )
    mom_str = f"{row['momentum_5d']:+.2f}% over 5 days"
    sent_score = row["score_sentiment"]
    sent_str = (
        "positive news" if sent_score > 10
        else "neutral news" if sent_score > 2
        else "no positive news"
    )

    print(f"      Gap       {row['score_gap']:>4.1f}/35   {gap_str}")
    print(f"      Volume    {row['score_volume']:>4.1f}/25   {vol_str}")
    print(f"      News      {row['score_sentiment']:>4.1f}/25   {sent_str}")
    print(f"      Momentum  {row['score_momentum']:>4.1f}/15   {mom_str}")
    print()

    # Top headlines
    if headlines:
        print(c("      Recent headlines:", "dim"))
        for h in headlines[:3]:
            print(c(f"        • {h[:80]}", "dim"))
    print()
    print(c("  " + "─" * 58, "dim"))
    print()


def print_disclaimer():
    print(c("  ⚠  DISCLAIMER", "yellow"))
    print(c("  This tool provides a data-driven shortlist, NOT financial", "dim"))
    print(c("  advice. Past signals ≠ future returns. Only invest money", "dim"))
    print(c("  you can afford to lose. Stocks can move against any signal.", "dim"))
    print()


# ── main agent logic ─────────────────────────────────────────────────────────

def run(tickers: list[str], top_n: int):
    print_header()

    # 1. Price data
    print(c("  [1/3] Downloading price & volume data...", "cyan"))
    price_df = fetch_price_data(tickers)
    if price_df.empty:
        print("  No price data retrieved. Check your internet connection.")
        sys.exit(1)
    valid_tickers = price_df["ticker"].tolist()

    # 2. Pre-market quotes
    print(c("  [2/3] Fetching pre-market quotes...", "cyan"))
    premarket_map = fetch_premarket_quotes(valid_tickers)

    # 3. News sentiment
    print(c("  [3/3] Scoring news sentiment...", "cyan"))
    sentiment_map: dict[str, float] = {}
    headlines_cache: dict[str, list[str]] = {}
    for i, ticker in enumerate(valid_tickers):
        sys.stdout.write(f"\r      {i+1}/{len(valid_tickers)}  {ticker:<6}")
        sys.stdout.flush()
        headlines = fetch_news_headlines(ticker)
        headlines_cache[ticker] = headlines
        sentiment_map[ticker] = score_news_sentiment(headlines)
        time.sleep(0.1)
    print("\r" + " " * 40 + "\r", end="")

    # 4. Score & rank
    scored = compute_scores(price_df, premarket_map, sentiment_map)
    top = scored.head(top_n)

    # 5. Print results
    print()
    print(c(f"  TOP {top_n} PICKS FOR TODAY", "bold"))
    print(c("  " + "─" * 58, "dim"))
    print()

    for rank, (_, row) in enumerate(top.iterrows(), start=1):
        print_candidate(rank, row.to_dict(), headlines_cache.get(row["ticker"], []))

    print_disclaimer()

    # 6. Summary line
    top1 = top.iloc[0]
    print(c(f"  Best pick: {top1['ticker']}  (score {top1['score']:.1f}/100)", "green"))
    if top1["gap_pct"] and top1["gap_pct"] > 0:
        print(c(f"  Pre-market gap: +{top1['gap_pct']:.2f}%  →  watch for continuation at open", "green"))
    print()


# ── entry point ──────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="FastVox Stock Prediction Agent")
    parser.add_argument("--top", type=int, default=5, help="Number of top picks to display (default: 5)")
    parser.add_argument("--tickers", nargs="+", help="Custom ticker list (overrides built-in watchlist)")
    args = parser.parse_args()

    tickers = args.tickers if args.tickers else WATCHLIST
    run(tickers=tickers, top_n=args.top)


if __name__ == "__main__":
    main()
