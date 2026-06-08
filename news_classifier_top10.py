import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score

# ==========================
# 讀取資料
# ==========================
df = pd.read_json(
    "data/News_Category_Dataset_v3.json",
    lines=True
)

# ==========================
# 取前10大分類
# ==========================
top10_categories = (
    df["category"]
    .value_counts()
    .head(10)
    .index
)

df = df[
    df["category"].isin(top10_categories)
]

print("保留後資料筆數：", len(df))

# ==========================
# 特徵與標籤
# ==========================
X = df["headline"]
y = df["category"]

# ==========================
# 切分資料
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ==========================
# 建立模型
# ==========================
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", MultinomialNB())
])

# ==========================
# 訓練
# ==========================
print("開始訓練模型...")

model.fit(X_train, y_train)

print("模型訓練完成")

# ==========================
# 預測
# ==========================
y_pred = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    y_pred
)

print("\n模型準確率：")
print(f"{accuracy:.4f}")

# ==========================
# 測試
# ==========================
test_news = [
    "Donald Trump Wins Election",
    "Best Travel Destinations For Summer",
    "Healthy Food Tips For Families",
    "Stock Market Falls Today"
]

print("\n新聞分類測試：")

for news in test_news:

    prediction = model.predict([news])[0]

    print(f"\n新聞標題：{news}")
    print(f"預測分類：{prediction}")