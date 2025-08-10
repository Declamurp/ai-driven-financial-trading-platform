import asyncio
from utils.data_loader import MarketDataLoader
from strategies.reinforcement_learning import RLTrader
from backtesting.backtester import Backtester

async def main():
    data_loader = MarketDataLoader()
    market_data = await data_loader.load_realtime_data('AAPL')
    
    trader = RLTrader()
    trader.train(market_data)
    
    backtester = Backtester()
    results = backtester.run(trader, market_data)
    
    print("Backtest Results:", results)

if __name__ == "__main__":
    asyncio.run(main())
