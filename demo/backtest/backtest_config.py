from datetime import datetime

# 回测配置
BACKTEST_CONFIG = {
    "IF888.CFFEX": {
        "interval": "1m",
        "start": datetime(2024, 1, 1),
        "end": datetime(2024, 12, 31),
        "rate": 0.3/10000,
        "slippage": 0.2,
        "size": 300,
        "pricetick": 0.2,
        "capital": 1000000
    },
    "rb888.SHFE": {
        "interval": "1m",
        "start": datetime(2024, 1, 1),
        "end": datetime(2024, 12, 31),
        "rate": 0.01/10000,
        "slippage": 1,
        "size": 10,
        "pricetick": 1,
        "capital": 1000000
    }
}

# 优化配置
OPTIMIZATION_CONFIG = {
    "atr_length": [10, 14, 20],
    "rsi_length": [10, 14, 20],
    "rsi_entry": [15, 20, 25],
    "trailing_percent": [0.6, 0.8, 1.0]
}
