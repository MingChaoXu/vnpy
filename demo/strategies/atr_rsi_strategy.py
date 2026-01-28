from vnpy.trader.object import Tick, Bar
from .base_strategy import BaseStrategy


class AtrRsiStrategy(BaseStrategy):
    """
    ATR和RSI结合的策略
    """
    
    author = "QuantAI"
    
    atr_length = 14
    rsi_length = 14
    rsi_entry = 20
    trailing_percent = 0.8
    fixed_size = 1
    
    atr_value = 0
    rsi_value = 0
    rsi_buy = 0
    rsi_sell = 0
    intra_trade_high = 0
    intra_trade_low = 0
    long_entry = 0
    short_entry = 0
    long_stop = 0
    short_stop = 0
    
    parameters = [
        "atr_length",
        "rsi_length",
        "rsi_entry",
        "trailing_percent",
        "fixed_size"
    ]
    
    variables = [
        "atr_value",
        "rsi_value",
        "long_entry",
        "short_entry",
        "long_stop",
        "short_stop"
    ]
    
    def __init__(self, engine, setting):
        super().__init__(engine, setting)
        self.rsi_buy = 50 + self.rsi_entry
        self.rsi_sell = 50 - self.rsi_entry
    
    def initialize(self):
        """
        策略初始化
        """
        self.write_log("策略初始化")
        self.engine.set_data_range(self.atr_length + 1)
    
    def on_bar(self, bar: Bar):
        """
        K线推送
        """
        if not self.active:
            return
        
        # 计算ATR
        self.calculate_atr()
        
        # 计算RSI
        self.calculate_rsi()
        
        # 生成信号
        self.generate_signal(bar)
    
    def calculate_atr(self):
        """
        计算ATR
        """
        bars = self.engine.get_bars(self.vt_symbols[0], self.atr_length + 1)
        if len(bars) < self.atr_length + 1:
            return
        
        trs = []
        for i in range(1, len(bars)):
            bar = bars[i]
            prev_bar = bars[i-1]
            
            tr1 = abs(bar.high_price - bar.low_price)
            tr2 = abs(bar.high_price - prev_bar.close_price)
            tr3 = abs(bar.low_price - prev_bar.close_price)
            tr = max(tr1, tr2, tr3)
            trs.append(tr)
        
        self.atr_value = sum(trs) / len(trs)
    
    def calculate_rsi(self):
        """
        计算RSI
        """
        bars = self.engine.get_bars(self.vt_symbols[0], self.rsi_length + 1)
        if len(bars) < self.rsi_length + 1:
            return
        
        changes = []
        for i in range(1, len(bars)):
            bar = bars[i]
            prev_bar = bars[i-1]
            change = bar.close_price - prev_bar.close_price
            changes.append(change)
        
        gains = [c for c in changes if c > 0]
        losses = [-c for c in changes if c < 0]
        
        avg_gain = sum(gains) / len(gains) if gains else 0
        avg_loss = sum(losses) / len(losses) if losses else 0
        
        if avg_loss == 0:
            self.rsi_value = 100
        else:
            rs = avg_gain / avg_loss
            self.rsi_value = 100 - (100 / (1 + rs))
    
    def generate_signal(self, bar: Bar):
        """
        生成交易信号
        """
        if self.atr_value == 0 or self.rsi_value == 0:
            return
        
        # 多头信号
        if self.rsi_value >= self.rsi_buy:
            if not self.engine.get_position(self.vt_symbols[0]).long_quantity:
                self.long_entry = bar.close_price
                self.long_stop = self.long_entry - self.atr_value * self.trailing_percent
                self.buy(self.vt_symbols[0], self.long_entry, self.fixed_size)
                self.write_log(f"买入开仓：{self.vt_symbols[0]}，价格：{self.long_entry}")
            else:
                # 移动止损
                new_stop = bar.close_price - self.atr_value * self.trailing_percent
                if new_stop > self.long_stop:
                    self.long_stop = new_stop
        
        # 空头信号
        elif self.rsi_value <= self.rsi_sell:
            if not self.engine.get_position(self.vt_symbols[0]).short_quantity:
                self.short_entry = bar.close_price
                self.short_stop = self.short_entry + self.atr_value * self.trailing_percent
                self.short(self.vt_symbols[0], self.short_entry, self.fixed_size)
                self.write_log(f"卖出开仓：{self.vt_symbols[0]}，价格：{self.short_entry}")
            else:
                # 移动止损
                new_stop = bar.close_price + self.atr_value * self.trailing_percent
                if new_stop < self.short_stop:
                    self.short_stop = new_stop
        
        # 平仓信号
        position = self.engine.get_position(self.vt_symbols[0])
        if position.long_quantity:
            if bar.close_price <= self.long_stop:
                self.sell(self.vt_symbols[0], bar.close_price, self.fixed_size)
                self.write_log(f"多头平仓：{self.vt_symbols[0]}，价格：{bar.close_price}")
        
        if position.short_quantity:
            if bar.close_price >= self.short_stop:
                self.cover(self.vt_symbols[0], bar.close_price, self.fixed_size)
                self.write_log(f"空头平仓：{self.vt_symbols[0]}，价格：{bar.close_price}")
