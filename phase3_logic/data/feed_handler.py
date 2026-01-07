import yfinance as yf
import time
import threading
from typing import List, Callable, Dict

class MarketDataDaemon:
    """
    Background daemon that streams market data.
    In production, this would connect to Polygon/Alpaca websockets.
    Here we poll yfinance for demonstration.
    """
    def __init__(self, tickers: List[str], interval_sec: int = 5):
        self.tickers = tickers
        self.interval = interval_sec
        self.running = False
        self._subscribers: List[Callable] = []

    def subscribe(self, callback: Callable):
        self._subscribers.append(callback)

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._poll_loop)
        self.thread.daemon = True
        self.thread.start()
        print(f"[DATA] Daemon started for {self.tickers}")

    def stop(self):
        self.running = False
        if hasattr(self, 'thread'):
            self.thread.join()

    def _poll_loop(self):
        """Mock efficient polling"""
        while self.running:
            try:
                # Fetching multiple tickers at once
                data = yf.download(self.tickers, period="1d", interval="1m", progress=False)
                
                # Extract latest close
                latest_prices = {}
                for ticker in self.tickers:
                    # Handle multi-index columns if necessary, simplified here
                    try:
                        price = data['Close'][ticker].iloc[-1]
                        latest_prices[ticker] = float(price)
                    except Exception:
                        pass # Data might not be available yet
                
                self._notify(latest_prices)
                
            except Exception as e:
                print(f"[DATA] Fetch Error: {e}")
            
            time.sleep(self.interval)

    def _notify(self, data: Dict[str, float]):
        timestamp = time.time()
        for sub in self._subscribers:
            sub(timestamp, data)

# --- Test ---
if __name__ == '__main__':
    def on_price_update(ts, prices):
        print(f"[STREAM] {ts:.0f} | Prices: {prices}")

    daemon = MarketDataDaemon(["AAPL", "MSFT", "GOOG"])
    daemon.start()
    
    try:
        time.sleep(15) # Run for 15 seconds
    finally:
        daemon.stop()
