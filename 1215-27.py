import numpy as np
import pandas as pd

# 1. 先用 list 建立 stock1
# 注意：在 pandas Series 中，None 與 np.nan 都會自動轉換為 NaN (float64 類型)
data = [120, 80, None, 60, 95, None, 110]
stock1 = pd.Series(data, dtype="float64")
print("stock1")
print(stock1)
print()

# 2. 再加入索引 Apple, Banana, Orange, Mango, Grape, Peach, Melon 建立 stock2
index_labels = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]
stock2 = pd.Series(data, index=index_labels, dtype="float64")
print("stock2")
print(stock2)
print()

# 3. 轉為字典由 stock3 接收
stock3 = stock2.to_dict()
print("stock3")
print(stock3)
print()

# 4. 最後輸出 stock1、stock2、stock3、Banana 的庫存值
print(f"Banana 庫存: {stock2['Banana']}")
print()

# 5. 計算缺失值數
print("缺失值檢查:")
missing_check = stock2.isna()
print(missing_check)
print()

# 6. 並將 stock2 存檔為 0520_stock1.csv
print(f"缺失值數量 : {missing_check.sum()}")
stock2.to_csv("0520_stock1.csv", header=False)
