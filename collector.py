import pandas as pd

print("=================================")
print(" News Data Collector Starting...")
print("=================================")

# 讀取原始資料
df = pd.read_json(
    "data/News_Category_Dataset_v3.json",
    lines=True
)

print(f"\n原始資料筆數：{len(df)}")

# 保留重要欄位
df = df[
    [
        "headline",
        "category",
        "date",
        "short_description"
    ]
]

# 移除空值
df = df.dropna()

print(f"清理後資料筆數：{len(df)}")

# 輸出資料
df.to_csv(
    "data/processed_news.csv",
    index=False
)

print("\nprocessed_news.csv 已建立")
print("\nData Collection Completed!")