from datetime import datetime
from vnpy_ctastrategy.backtesting import BacktestingEngine
from vnpy.trader.optimize import OptimizationSetting


class BacktestEngine:
    """
    回测引擎包装类
    """
    
    def __init__(self):
        self.engine = BacktestingEngine()
    
    def set_parameters(
        self,
        vt_symbol,
        interval,
        start,
        end,
        rate,
        slippage,
        size,
        pricetick,
        capital
    ):
        """
        设置回测参数
        """
        self.engine.set_parameters(
            vt_symbol=vt_symbol,
            interval=interval,
            start=start,
            end=end,
            rate=rate,
            slippage=slippage,
            size=size,
            pricetick=pricetick,
            capital=capital
        )
    
    def add_strategy(self, strategy_class, setting=None):
        """
        添加策略
        """
        if setting is None:
            setting = {}
        self.engine.add_strategy(strategy_class, setting)
    
    def load_data(self):
        """
        加载数据
        """
        self.engine.load_data()
    
    def run_backtesting(self):
        """
        运行回测
        """
        self.engine.run_backtesting()
    
    def calculate_result(self):
        """
        计算回测结果
        """
        return self.engine.calculate_result()
    
    def calculate_statistics(self):
        """
        计算统计指标
        """
        self.engine.calculate_statistics()
    
    def show_chart(self):
        """
        显示回测图表
        """
        self.engine.show_chart()
    
    def run_optimization(self, optimization_setting, output_file=None):
        """
        运行参数优化
        """
        return self.engine.run_optimization(optimization_setting, output_file)
