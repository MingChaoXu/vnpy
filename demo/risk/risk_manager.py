class RiskManager:
    """
    风险管理器
    """
    
    def __init__(self):
        self.max_position_percent = 0.3  # 单个合约最大持仓比例
        self.max_total_position = 0.8  # 总持仓最大比例
        self.max_single_loss = 5000  # 单笔交易最大亏损
        self.max_daily_loss = 20000  # 每日最大亏损
        self.max_trades_per_day = 50  # 每日最大交易次数
        self.min_margin_ratio = 0.1  # 最低保证金比例
        
        self.daily_trades = 0
        self.daily_loss = 0
        self.position_dict = {}
    
    def set_parameters(self, **kwargs):
        """
        设置风险参数
        """
        for key, value in kwargs.items():
            if hasattr(self, key):
                setattr(self, key, value)
    
    def check_position_limit(self, vt_symbol, size, price, margin_rate):
        """
        检查仓位限制
        """
        # 计算所需保证金
        required_margin = size * price * margin_rate
        
        # 检查单个合约持仓限制
        if vt_symbol in self.position_dict:
            current_position = self.position_dict[vt_symbol]
            new_position = current_position + required_margin
        else:
            new_position = required_margin
        
        # 检查总持仓限制
        total_position = sum(self.position_dict.values()) + required_margin
        
        return new_position <= self.max_position_percent and total_position <= self.max_total_position
    
    def check_loss_limit(self, loss):
        """
        检查亏损限制
        """
        # 检查单笔亏损限制
        if abs(loss) > self.max_single_loss:
            return False
        
        # 检查每日亏损限制
        if self.daily_loss + abs(loss) > self.max_daily_loss:
            return False
        
        return True
    
    def check_trade_frequency(self):
        """
        检查交易频率
        """
        if self.daily_trades >= self.max_trades_per_day:
            return False
        return True
    
    def check_margin_ratio(self, account_balance, total_margin):
        """
        检查保证金比例
        """
        margin_ratio = total_margin / account_balance if account_balance > 0 else 0
        return margin_ratio >= self.min_margin_ratio
    
    def update_position(self, vt_symbol, size, price, margin_rate):
        """
        更新持仓信息
        """
        required_margin = size * price * margin_rate
        if vt_symbol in self.position_dict:
            self.position_dict[vt_symbol] += required_margin
        else:
            self.position_dict[vt_symbol] = required_margin
    
    def update_daily_loss(self, loss):
        """
        更新每日亏损
        """
        self.daily_loss += abs(loss)
    
    def update_trade_count(self):
        """
        更新交易次数
        """
        self.daily_trades += 1
    
    def reset_daily_stats(self):
        """
        重置每日统计信息
        """
        self.daily_trades = 0
        self.daily_loss = 0
    
    def can_trade(self, vt_symbol, size, price, margin_rate, loss=0):
        """
        综合检查是否可以交易
        """
        # 检查交易频率
        if not self.check_trade_frequency():
            return False, "交易频率超过限制"
        
        # 检查仓位限制
        if not self.check_position_limit(vt_symbol, size, price, margin_rate):
            return False, "仓位超过限制"
        
        # 检查亏损限制
        if not self.check_loss_limit(loss):
            return False, "亏损超过限制"
        
        return True, "可以交易"
