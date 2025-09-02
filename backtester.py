from config import config
from strategy import Strategy


class PortfolioManagement():
    def __init__(self, symbols: list, formal: bool = False):
        self.symbols = symbols
        self.config = config.PortfolioManagementConfig(
            capital=15000.0,
            leverage=4.0
        )
        self.strategys = []
        self.formal = formal  # 策略是否正式啟動

    def generate_strategys(self):
        strategy_names = []
        for symbol in self.symbols:
            data = {
                "strategy_name": self._strategy_name("DQN", symbol, "30m"),
                "symbol_name": symbol,
                "symbol_type": "FUTURES",
                "fee_percent": 0.0005,
                "slippage_percent": 0.0025,
                "freq_time": "30",
                "unit": "Min",
                "history_data_path": "simulation/",
                "strategy_type": "DQN"
            }
            if self._strategy_name("DQN", symbol, "30m") not in strategy_names:
                strategy_names.append(
                    self._strategy_name("DQN", symbol, "30m"))
            else:
                raise ValueError("Strategy Name Can't be the same.")

            self.strategys.append(Strategy(data=data,formal = self.formal))

    def run(self):
        """
            1. read from order file

        """
        self.generate_strategys()
        for strategy in self.strategys:
            strategy.run(fakeMode=True)

    def _strategy_name(self, strategytype: str, symbol_name: str, freq_time: str):
        return f"{strategytype}-{symbol_name}-{freq_time}"


class BackTester():
    def __init__(self, manager: PortfolioManagement = None):
        self.pfm = manager
        

    def run(self):
        all_orders = self.pfm.run()


if __name__ == "__main__":
    manager = PortfolioManagement(symbols=["BNBUSDT"], formal = False)
    bt = BackTester(manager=manager)
    bt.run()
