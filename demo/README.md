# 量化交易系统

基于vnpy框架开发的量化交易系统，包含策略回测、实盘交易、数据分析和风险控制等功能。

## 系统结构

```
demo/
├── strategies/        # 策略模块
│   ├── base_strategy.py    # 策略基类
│   ├── atr_rsi_strategy.py # ATR和RSI结合的策略
│   └── __init__.py
├── backtest/          # 回测模块
│   ├── backtest_engine.py   # 回测引擎包装类
│   ├── backtest_config.py   # 回测配置
│   └── __init__.py
├── trading/           # 实盘交易模块
│   ├── trading_engine.py    # 交易引擎包装类
│   ├── trading_config.py    # 交易配置
│   └── __init__.py
├── analysis/          # 数据分析模块
│   ├── analyzer.py          # 策略分析器
│   └── __init__.py
├── risk/              # 风险控制模块
│   ├── risk_manager.py      # 风险管理器
│   └── __init__.py
├── utils/             # 工具模块
├── run_backtest.py    # 回测启动脚本
├── run_trading.py     # 实盘交易启动脚本
├── run_analysis.py    # 数据分析脚本
└── README.md          # 文档
```

## 功能说明

### 1. 策略模块
- 实现了策略基类 `BaseStrategy`，提供了策略的基本框架
- 实现了 `AtrRsiStrategy` 示例策略，结合ATR和RSI指标进行交易

### 2. 回测模块
- 包装了vnpy的回测引擎，提供了简洁的接口
- 支持设置回测参数和运行回测
- 支持计算回测统计指标和显示回测图表

### 3. 实盘交易模块
- 包装了vnpy的交易引擎，提供了简洁的接口
- 支持连接交易接口和订阅行情
- 支持执行交易和管理策略

### 4. 数据分析模块
- 实现了策略分析器，计算策略的统计指标
- 支持绘制资金曲线、回撤曲线和每日收益率分布
- 支持生成分析报告

### 5. 风险控制模块
- 实现了风险管理器，提供了多种风险控制功能
- 支持仓位控制、止损控制、交易频率限制和保证金比例检查

## 安装依赖

```bash
pip install vnpy vnpy_ctastrategy pandas numpy matplotlib seaborn
```

## 使用方法

### 1. 运行回测

```bash
python demo/run_backtest.py
```

### 2. 运行实盘交易

```bash
python demo/run_trading.py
```

### 3. 运行数据分析

```bash
python demo/run_analysis.py
```

## 配置说明

### 1. 回测配置

在 `backtest/backtest_config.py` 文件中配置回测参数：

- `interval`: K线周期
- `start`: 回测开始时间
- `end`: 回测结束时间
- `rate`: 手续费率
- `slippage`: 滑点
- `size`: 合约乘数
- `pricetick`: 最小价格变动
- `capital`: 初始资金

### 2. 交易配置

在 `trading/trading_config.py` 文件中配置交易参数：

- `TRADING_CONFIG`: 交易接口配置
- `STRATEGY_CONFIG`: 策略配置

### 3. 策略参数

在 `strategies/atr_rsi_strategy.py` 文件中配置策略参数：

- `atr_length`: ATR指标长度
- `rsi_length`: RSI指标长度
- `rsi_entry`: RSI入场阈值
- `trailing_percent`: 跟踪止损比例
- `fixed_size`: 固定交易手数

## 风险提示

1. 本系统仅作为学习和研究用途，实盘交易存在风险
2. 在使用实盘交易功能前，请确保您已经了解相关风险
3. 建议先进行充分的回测和模拟交易，再进行实盘交易
4. 定期检查策略的表现，及时调整策略参数

## 免责声明

本系统不构成任何投资建议，使用者应自行承担交易风险。
