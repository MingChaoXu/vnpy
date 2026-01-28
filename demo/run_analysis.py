import pandas as pd
from demo.analysis import StrategyAnalyzer
from demo.backtest import BacktestEngine, BACKTEST_CONFIG
from demo.strategies import AtrRsiStrategy


def run_analysis():
    """
    运行策略分析
    """
    # 创建回测引擎
    engine = BacktestEngine()
    
    # 设置回测参数
    symbol = "IF888.CFFEX"
    config = BACKTEST_CONFIG.get(symbol)
    
    engine.set_parameters(
        vt_symbol=symbol,
        interval=config["interval"],
        start=config["start"],
        end=config["end"],
        rate=config["rate"],
        slippage=config["slippage"],
        size=config["size"],
        pricetick=config["pricetick"],
        capital=config["capital"]
    )
    
    # 添加策略
    strategy_setting = {
        "atr_length": 14,
        "rsi_length": 14,
        "rsi_entry": 20,
        "trailing_percent": 0.8,
        "fixed_size": 1
    }
    engine.add_strategy(AtrRsiStrategy, strategy_setting)
    
    # 加载数据
    engine.load_data()
    
    # 运行回测
    engine.run_backtesting()
    
    # 计算结果
    df = engine.calculate_result()
    
    # 创建分析器
    analyzer = StrategyAnalyzer(df)
    
    # 生成分析报告
    analyzer.generate_report()


if __name__ == "__main__":
    run_analysis()
