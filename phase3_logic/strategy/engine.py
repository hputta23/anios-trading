import backtrader as bt
import datetime

class AIOSStrategy(bt.Strategy):
    """
    Standard Strategy Template for the OS.
    Can be loaded dynamically by the Strategy Engine.
    """
    params = (
        ('maperiod', 15),
    )

    def log(self, txt, dt=None):
        dt = dt or self.datas[0].datetime.date(0)
        print(f'[STRATEGY] {dt.isoformat()} {txt}')

    def __init__(self):
        self.dataclose = self.datas[0].close
        self.sma = bt.indicators.SimpleMovingAverage(
            self.datas[0], period=self.params.maperiod)
        self.order = None

    def next(self):
        # Simply log the close price
        # self.log(f'Close, {self.dataclose[0]:.2f}')

        if self.order:
            return

        if not self.position:
            if self.dataclose[0] > self.sma[0]:
                self.log(f'BUY CREATE, {self.dataclose[0]:.2f}')
                self.order = self.buy()
        else:
            if self.dataclose[0] < self.sma[0]:
                self.log(f'SELL CREATE, {self.dataclose[0]:.2f}')
                self.order = self.sell()

class StrategyEngine:
    """
    Wraps Backtrader Cerebro to act as the 'Execution Unit' of the OS.
    """
    def __init__(self):
        self.cerebro = bt.Cerebro()
        self.cerebro.broker.setcash(100000.0)

    def run_backtest(self, ticker: str = "AAPL"):
        print(f"--- Starting Backtest for {ticker} ---")
        
        # Use Yahoo Finance CSV Data (or mock for offline safety)
        # For this demo, assuming we don't have local CSVs, we'll try to fetch or skip
        # Note: Backtrader's yfinance support can be flaky without specific libraries.
        # We will set up a mock data feed for stability in this 'OS' simulation.
        
        data = bt.feeds.GenericCSVData(
            dataname='./mock_data.csv',
            fromdate=datetime.datetime(2023, 1, 1),
            todate=datetime.datetime(2023, 12, 31),
            nullvalue=0.0,
            dtformat=('%Y-%m-%d'),
            datetime=0,
            open=1,
            high=2,
            low=3,
            close=4,
            volume=5,
            openinterest=-1
        )
        
        self.cerebro.adddata(data)
        self.cerebro.addstrategy(AIOSStrategy)
        
        print('[ENGINE] Starting Portfolio Value: %.2f' % self.cerebro.broker.getvalue())
        self.cerebro.run()
        print('[ENGINE] Final Portfolio Value: %.2f' % self.cerebro.broker.getvalue())

# --- Mock Data Creation for Demo ---
def create_mock_csv():
    import random
    with open('./mock_data.csv', 'w') as f:
        price = 100.0
        # date,open,high,low,close,volume
        current_date = datetime.datetime(2023, 1, 1)
        for _ in range(365):
            change = random.uniform(-2, 2.5)
            price += change
            f.write(f"{current_date.strftime('%Y-%m-%d')},{price},{price+1},{price-1},{price},{random.randint(1000,5000)}\n")
            current_date += datetime.timedelta(days=1)

if __name__ == "__main__":
    create_mock_csv()
    engine = StrategyEngine()
    engine.run_backtest()
