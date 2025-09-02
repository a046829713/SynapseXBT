from config import config
import numpy as np
import os
import pandas as pd


class Strategy:
    def __init__(self, data: dict,formal:bool = False):
        self.checkData(data)
        self.config = config.StrategyConfig.from_dict(data)
        if self.config.symbolType == "FUTURES":
            fileName = f"{self.config.symbolName}-F-{self.config.freq_time}-{self.config.unit}.csv"
        
        self.load_data(local_data_path=os.path.join(self.config.historyDataPath, fileName))
        self.formal = formal  # 策略是否正式啟動

    def checkData(self, data: dict):
        return data

    def run(self, fakeMode: bool):
        if fakeMode:
            marketpostion_array = np.random.randint(0, 2)

    def load_data(self, local_data_path: str):
        """
            如果非正式交易的的時候，可以啟用
        """
        if self.formal:
            raise KeyError("This is formal trade,please Check")

        self.df = pd.read_csv(local_data_path)
        self.df.set_index("Datetime", inplace=True)
        print(self.df)