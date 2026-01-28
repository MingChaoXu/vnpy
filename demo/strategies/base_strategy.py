from vnpy.trader.object import Tick, Bar
from vnpy.trader.utility import virtual


class BaseStrategy:
    """
    策略基类
    """
    
    def __init__(self, engine, setting):
        self.engine = engine
        self.setting = setting
        self.vt_symbols = []
        self.active = False
    
    def initialize(self):
        """
        策略初始化
        """
        pass
    
    def on_start(self):
        """
        策略启动
        """
        self.active = True
    
    def on_stop(self):
        """
        策略停止
        """
        self.active = False
    
    @virtual
    def on_tick(self, tick: Tick):
        """
        行情推送
        """
        pass
    
    @virtual
    def on_bar(self, bar: Bar):
        """
        K线推送
        """
        pass
    
    def subscribe(self, vt_symbols):
        """
        订阅行情
        """
        self.vt_symbols.extend(vt_symbols)
        self.engine.subscribe(vt_symbols)
    
    def buy(self, vt_symbol, price, volume, stop=False):
        """
        买入开仓
        """
        return self.engine.buy(vt_symbol, price, volume, stop)
    
    def sell(self, vt_symbol, price, volume, stop=False):
        """
        卖出平仓
        """
        return self.engine.sell(vt_symbol, price, volume, stop)
    
    def short(self, vt_symbol, price, volume, stop=False):
        """
        卖出开仓
        """
        return self.engine.short(vt_symbol, price, volume, stop)
    
    def cover(self, vt_symbol, price, volume, stop=False):
        """
        买入平仓
        """
        return self.engine.cover(vt_symbol, price, volume, stop)
    
    def write_log(self, msg):
        """
        写入日志
        """
        self.engine.write_log(msg)
