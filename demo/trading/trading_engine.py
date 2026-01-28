from vnpy_scripttrader import ScriptEngine
from vnpy.trader.object import OrderRequest, CancelRequest


class TradingEngine:
    """
    实盘交易引擎包装类
    """
    
    def __init__(self, gateway_name="CTP"):
        self.engine = ScriptEngine()
        self.gateway_name = gateway_name
        self.strategies = {}
    
    def connect(self, setting):
        """
        连接交易接口
        """
        self.engine.connect_gateway(setting, self.gateway_name)
    
    def subscribe(self, vt_symbols):
        """
        订阅行情
        """
        for vt_symbol in vt_symbols:
            self.engine.subscribe(vt_symbol)
    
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
    
    def cancel_order(self, vt_orderid):
        """
        撤单
        """
        return self.engine.cancel_order(vt_orderid)
    
    def get_tick(self, vt_symbol):
        """
        获取最新行情
        """
        return self.engine.get_tick(vt_symbol)
    
    def get_contract(self, vt_symbol):
        """
        获取合约信息
        """
        return self.engine.get_contract(vt_symbol)
    
    def get_position(self, vt_symbol):
        """
        获取持仓信息
        """
        return self.engine.get_position(vt_symbol)
    
    def get_account(self, vt_accountid=None):
        """
        获取账户信息
        """
        return self.engine.get_account(vt_accountid)
    
    def get_order(self, vt_orderid):
        """
        获取订单信息
        """
        return self.engine.get_order(vt_orderid)
    
    def get_trade(self, vt_tradeid):
        """
        获取成交信息
        """
        return self.engine.get_trade(vt_tradeid)
    
    def write_log(self, msg):
        """
        写入日志
        """
        self.engine.write_log(msg)
    
    def add_strategy(self, strategy):
        """
        添加策略
        """
        strategy_name = strategy.__class__.__name__
        self.strategies[strategy_name] = strategy
    
    def start_strategy(self, strategy_name):
        """
        启动策略
        """
        if strategy_name in self.strategies:
            strategy = self.strategies[strategy_name]
            strategy.on_start()
    
    def stop_strategy(self, strategy_name):
        """
        停止策略
        """
        if strategy_name in self.strategies:
            strategy = self.strategies[strategy_name]
            strategy.on_stop()
    
    def run(self):
        """
        运行交易引擎
        """
        self.engine.run()
    
    def stop(self):
        """
        停止交易引擎
        """
        self.engine.stop()
