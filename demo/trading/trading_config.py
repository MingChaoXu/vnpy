# 交易接口配置
TRADING_CONFIG = {
    "CTP": {
        "用户名": "",
        "密码": "",
        "经纪商代码": "",
        "交易服务器": "",
        "行情服务器": "",
        "产品名称": "vnpy",
        "授权编码": "",
        "产品信息": ""
    },
    "MINI": {
        "用户名": "",
        "密码": ""
    }
}

# 策略配置
STRATEGY_CONFIG = {
    "AtrRsiStrategy": {
        "vt_symbols": ["IF888.CFFEX", "rb888.SHFE"],
        "atr_length": 14,
        "rsi_length": 14,
        "rsi_entry": 20,
        "trailing_percent": 0.8,
        "fixed_size": 1
    }
}
