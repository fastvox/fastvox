"""
Fetches price data and news headlines for a list of tickers.
"""
import time
import requests
import yfinance as yf
import pandas as pd
from bs4 import BeautifulSoup

# S&P 500 + high-liquidity NASDAQ stocks tradeable on Revolut
WATCHLIST = [
    # Mega-caps
    "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "AVGO", "JPM", "V",
    # Large-caps
    "UNH", "MA", "XOM", "HD", "LLY", "JNJ", "PG", "MRK", "COST", "ABBV",
    "CVX", "AMD", "NFLX", "CRM", "ADBE", "ACN", "TXN", "QCOM", "INTC", "MU",
    "AMAT", "LRCX", "KLAC", "MRVL", "ARM", "SMCI", "PLTR", "COIN", "HOOD",
    # High-beta / momentum names popular on Revolut
    "SOFI", "RIVN", "LCID", "NIO", "XPEV", "UBER", "LYFT", "SNAP", "RBLX",
    "SPOT", "DKNG", "PENN", "MARA", "RIOT", "HUT", "CLSK", "SQ", "PYPL",
    "ROKU", "TWLO", "ZM", "DOCU", "CRWD", "PANW", "NET", "DDOG", "SNOW",
    "SHOP", "MELI", "SE", "BABA", "JD", "PDD", "BIDU",
]


def fetch_price_data(tickers: list[str]) -> pd.DataFrame:
    """Download 1-month daily OHLCV + pre-market quote for each ticker."""
    print(f"  Fetching price data for {len(tickers)} tickers...")
    rows = []
    # Batch download for efficiency
    raw = yf.download(
        tickers,
        period="35d",
        interval="1d",
        auto_adjust=True,
        progress=False,
        threads=True,
    )

    for ticker in tickers:
        try:
            if len(tickers) == 1:
                closes = raw["Close"]
            else:
                closes = raw["Close"][ticker]

            closes = closes.dropna()
            if len(closes) < 6:
                continue

            prev_close = float(closes.iloc[-2])
            last_close = float(closes.iloc[-1])

            if len(tickers) == 1:
                volumes = raw["Volume"].dropna()
            else:
                volumes = raw["Volume"][ticker].dropna()

            avg_vol_30 = float(volumes.iloc[:-1].mean()) if len(volumes) > 1 else 0
            last_vol = float(volumes.iloc[-1])

            # 5-day momentum
            momentum_5d = (last_close - float(closes.iloc[-6])) / float(closes.iloc[-6]) * 100 if len(closes) >= 6 else 0

            rows.append({
                "ticker": ticker,
                "prev_close": prev_close,
                "last_close": last_close,
                "last_vol": last_vol,
                "avg_vol_30": avg_vol_30,
                "momentum_5d": momentum_5d,
            })
        except Exception:
            continue

    df = pd.DataFrame(rows)
    return df


def fetch_premarket_quotes(tickers: list[str]) -> dict[str, float]:
    """
    Fetch pre-market prices via yfinance fast_info.
    Returns {ticker: premarket_price} — falls back to last close if unavailable.
    """
    print("  Fetching pre-market quotes...")
    premarket = {}
    for ticker in tickers:
        try:
            t = yf.Ticker(ticker)
            info = t.fast_info
            pm_price = getattr(info, "pre_market_price", None)
            premarket[ticker] = float(pm_price) if pm_price else None
        except Exception:
            premarket[ticker] = None
        time.sleep(0.05)  # gentle rate limit
    return premarket


def fetch_news_headlines(ticker: str) -> list[str]:
    """Scrape recent headlines from Yahoo Finance news for a ticker."""
    try:
        t = yf.Ticker(ticker)
        news_items = t.news or []
        headlines = []
        for item in news_items[:8]:
            title = item.get("content", {}).get("title") or item.get("title", "")
            if title:
                headlines.append(title)
        return headlines
    except Exception:
        return []


def score_news_sentiment(headlines: list[str]) -> float:
    """
    Simple keyword-based sentiment scorer.
    Returns score in [-1.0, +1.0].
    """
    positive = [
        "beat", "beats", "record", "surge", "soar", "rally", "upgrade",
        "buy", "strong", "growth", "profit", "raises", "raise", "bullish",
        "outperform", "breakout", "gain", "gains", "wins", "contract",
        "approved", "fda", "partnership", "launch", "exceed", "exceeds",
        "boost", "higher", "upside", "momentum", "milestone", "breakthrough",
    ]
    negative = [
        "miss", "misses", "cut", "cuts", "downgrade", "sell", "weak",
        "loss", "losses", "decline", "fall", "drop", "lawsuit", "recall",
        "bearish", "underperform", "warning", "concerns", "risk", "fraud",
        "investigation", "lower", "downside", "layoffs", "bankrupt",
    ]

    if not headlines:
        return 0.0

    total = 0.0
    for headline in headlines:
        h = headline.lower()
        pos = sum(1 for w in positive if w in h)
        neg = sum(1 for w in negative if w in h)
        total += pos - neg

    # Normalise to [-1, 1]
    max_possible = len(headlines) * 3
    return max(-1.0, min(1.0, total / max_possible)) if max_possible else 0.0
