class Backtester:
    def run(self, trader, market_data):
        cash = 10000
        position = 0
        for date, row in market_data.iterrows():
            action = trader.predict(row)
            if action == "buy" and cash >= row['Close']:
                position += 1
                cash -= row['Close']
            elif action == "sell" and position > 0:
                position -= 1
                cash += row['Close']
        return {"final_cash": cash, "position": position}
