import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class StrategyAnalyzer:
    """
    策略分析器
    """
    
    def __init__(self, df):
        self.df = df
    
    def calculate_statistics(self):
        """
        计算策略统计指标
        """
        # 计算每日收益率
        self.df['daily_return'] = self.df['balance'].pct_change()
        
        # 基本统计
        total_return = (self.df['balance'].iloc[-1] / self.df['balance'].iloc[0] - 1) * 100
        annual_return = (1 + total_return/100) ** (252/len(self.df)) - 1
        annual_volatility = self.df['daily_return'].std() * np.sqrt(252)
        sharpe_ratio = annual_return / annual_volatility if annual_volatility > 0 else 0
        
        # 最大回撤
        self.df['cum_max'] = self.df['balance'].cummax()
        self.df['drawdown'] = (self.df['balance'] / self.df['cum_max'] - 1) * 100
        max_drawdown = self.df['drawdown'].min()
        
        # 胜率
        win_days = len(self.df[self.df['daily_return'] > 0])
        loss_days = len(self.df[self.df['daily_return'] < 0])
        win_rate = win_days / (win_days + loss_days) * 100 if (win_days + loss_days) > 0 else 0
        
        statistics = {
            "总收益率": round(total_return, 2),
            "年化收益率": round(annual_return * 100, 2),
            "年化波动率": round(annual_volatility * 100, 2),
            "Sharpe Ratio": round(sharpe_ratio, 2),
            "最大回撤": round(max_drawdown, 2),
            "胜率": round(win_rate, 2),
            "交易天数": len(self.df)
        }
        
        return statistics
    
    def plot_equity_curve(self):
        """
        绘制资金曲线
        """
        plt.figure(figsize=(12, 6))
        plt.plot(self.df.index, self.df['balance'], label='Equity Curve')
        plt.title('Equity Curve')
        plt.xlabel('Date')
        plt.ylabel('Balance')
        plt.legend()
        plt.grid(True)
        plt.show()
    
    def plot_drawdown(self):
        """
        绘制回撤曲线
        """
        plt.figure(figsize=(12, 6))
        plt.plot(self.df.index, self.df['drawdown'], label='Drawdown')
        plt.fill_between(self.df.index, self.df['drawdown'], 0, where=(self.df['drawdown'] < 0), color='red', alpha=0.3)
        plt.title('Drawdown Curve')
        plt.xlabel('Date')
        plt.ylabel('Drawdown (%)')
        plt.legend()
        plt.grid(True)
        plt.show()
    
    def plot_daily_return(self):
        """
        绘制每日收益率分布
        """
        plt.figure(figsize=(12, 6))
        sns.histplot(self.df['daily_return'].dropna(), bins=50, kde=True)
        plt.title('Daily Return Distribution')
        plt.xlabel('Daily Return')
        plt.ylabel('Frequency')
        plt.grid(True)
        plt.show()
    
    def generate_report(self):
        """
        生成分析报告
        """
        statistics = self.calculate_statistics()
        
        print("策略分析报告")
        print("=" * 50)
        for key, value in statistics.items():
            print(f"{key}: {value}")
        print("=" * 50)
        
        # 绘制图表
        self.plot_equity_curve()
        self.plot_drawdown()
        self.plot_daily_return()
