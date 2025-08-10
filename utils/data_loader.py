import yfinance as yf
import pandas as pd

class MarketDataLoader:
    async def load_realtime_data(self, ticker):
        data = yf.download(ticker, period="1y", interval="1d")
        return data
