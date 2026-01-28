from demo.trading import TradingEngine, TRADING_CONFIG, STRATEGY_CONFIG
from demo.strategies import AtrRsiStrategy
from demo.risk import RiskManager


def run_trading():
    """
    运行实盘交易
    """
    # 创建交易引擎
    engine = TradingEngine(gateway_name="CTP")
    
    # 连接交易接口
    config = TRADING_CONFIG.get("CTP")
    engine.connect(config)
    
    # 创建风险管理器
    risk_manager = RiskManager()
    
    # 创建并初始化策略
    strategy_config = STRATEGY_CONFIG.get("AtrRsiStrategy")
    strategy = AtrRsiStrategy(engine, strategy_config)
    
    # 订阅行情
    strategy.subscribe(strategy_config["vt_symbols"])
    
    # 添加策略到引擎
    engine.add_strategy(strategy)
    
    # 启动策略
    engine.start_strategy("AtrRsiStrategy")
    
    # 运行交易引擎
    engine.run()


if __name__ == "__main__":
    run_trading()
