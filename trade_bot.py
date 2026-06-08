from lumibot.brokers import Alpaca
from lumibot.backtesting import YahooDataBacktesting
from lumibot.strategies.strategy import Strategy
from lumibot.traders import Trader
from datetime import datetime, timedelta
from alpaca_trade_api import REST 
from timedelta import Timedelta 
from finbert_utilis import estimate_sentiment


 


API_KEY  ="Your API Key"
API_SECRET = "Your API Secret"
API_URL = "https://paper-api.alpaca.markets"

ALPACA_CREDS = {
    "API_KEY": API_KEY,
    "API_SECRET": API_SECRET,
    "PAPER": True
}

class MLTrader(Strategy):

    def initialize(self, symbol:str="SPY", cash_at_risk:float= 0.5):
        self.symbol= symbol
        self.sleeptime = "24H"
        self.cash_at_risk = cash_at_risk
        self.last_trade = None
        self.api = REST(base_url=API_URL, key_id=API_KEY, secret_key=API_SECRET)


    def position_slizing(self):
        cash = self.get_cash()
        last_price = self.get_last_price(self.symbol)
        quantity = round(cash * self.cash_at_risk/ last_price, 0)
        return cash , last_price, quantity
    
    def get_dates(self):
        today_clock = self.get_datetime()
        past_three_days = today_clock - timedelta(days=3)
        return today_clock.strftime('%Y:%m:%d'), past_three_days.strftime('%Y:%m:%d')
    
    def get_sentiment(self):
        today_clock , past_three_days = self.get_dates()
        news = self.api.get_news(symbol=self.symbol, start_date= past_three_days, end_date=today_clock)
        news= [ev.__dict__["_raw"]["headline"] for ev in news]
        probability , sentiment = estimate_sentiment(news)
        return probability , sentiment


    def on_trading_iteration(self):
        cash , last_price, quantity= self.position_slizing()
        probability , sentiment = self.get_sentiment()

        if cash > last_price:
            if sentiment == "positive" and probability > .999:
                if self.last_trade == "sell":
                    self.sell_all()

                order = self.create_order(
                    self.symbol,
                    quantity,
                    "buy",
                    type="bracket",
                    take_profit_price=1.2*last_price,  # your formula here
                    stop_loss_price=0.95*last_price,    # your formula here
                    )
                self.submit_order(order)
                self.last_trade = "buy"
             
       
            elif sentiment == "negative" and probability > .999:
                if self.last_trade == "buy":
                    self.sell_all()

                order = self.create_order(
                    self.symbol,
                    quantity,
                    "sell",
                    type="bracket",
                    take_profit_price=0.8*last_price,  # your formula here
                    stop_loss_price=1.05*last_price,    # your formula here
                    )
                self.submit_order(order)
                self.last_trade = "sell"            
            
start_date = datetime(2020,1,1)
end_date = datetime(2023,12,31)
broker = Alpaca(ALPACA_CREDS)
strategy = MLTrader(name='mlstrat', broker=broker,
                    parameters={"symbol":"SPY",
                                "cash_at_risk":.5})
strategy.backtest(
    YahooDataBacktesting,
    start_date,
    end_date,
    parameters={"symbol":"SPY", "cash_at_risk":.5}
)
        
# trader = Trader()
# trader.add_strategy(strategy)
# trader.run_all()

        
       