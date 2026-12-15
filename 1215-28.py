import pandas as pd

# 原始資料
products = ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"]
prices = [30, 20, 25, 60, 45, 35]
sales = [100, 150, 80, 60, 90, 54]

# ==========================================
# 方式一：使用「字典 (Dictionary)」建立 DataFrame
# ==========================================
data_dict = {"Product": products, "Price": prices, "Sales": sales}
df_from_dict = pd.DataFrame(data_dict)

# ==========================================
# 方式二：使用「列表（子列表）(List of Lists)」建立 DataFrame
# ==========================================
data_list = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54],
]
df_from_list = pd.DataFrame(data_list, columns=["Product", "Price", "Sales"])


# ==========================================
# 後續資料處理與分析（以 df_from_dict 為例）
# ==========================================
df = df_from_dict

# 1. 觀察前 5 筆與後 5 筆內容
print("--- 前 5 筆資料 ---")
print(df.head())
print("\n--- 後 5 筆資料 ---")
print(df.tail())

# 2. 使用 describe() 計算數值欄位統計資訊，並四捨五入至小數點後 2 位
stats = df.describe().round(2)
print("\n--- 統計資訊 ---")
print(stats)

# 3. 將統計資訊儲存為 0520_stock2.csv 檔案
stats.to_csv("0520_stock2.csv", index=True)
print("\n[提示] 統計資訊已成功儲存至 '0520_stock2.csv'")
