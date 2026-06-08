import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud
import re

# ==========================
# 1. 讀取資料
# ==========================
df = pd.read_json(
    "data/News_Category_Dataset_v3.json",
    lines=True
)

print("資料筆數：", len(df))

# ==========================
# 2. Top 10 新聞分類分析
# ==========================
top10_categories = df["category"].value_counts().head(10)

print("\n前10大新聞分類：")
print(top10_categories)

plt.figure(figsize=(12, 6))
top10_categories.plot(kind="bar")

plt.title("Top 10 News Categories")
plt.xlabel("Category")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/top10_categories.png")
plt.show()

# ==========================
# 3. Top 20 關鍵字分析
# ==========================
all_headlines = " ".join(df["headline"].astype(str))
all_headlines = all_headlines.lower()
all_headlines = re.sub(r"[^a-zA-Z\s]", "", all_headlines)

words = all_headlines.split()

stop_words = {
    "the", "a", "an", "and", "or", "to", "of", "in", "on", "for",
    "with", "is", "are", "was", "were", "be", "been", "being",
    "at", "by", "from", "that", "this", "it", "as", "about",
    "after", "before", "into", "over", "under", "up", "down",
    "out", "off", "not", "but", "you", "your", "how", "what",
    "why", "when", "who", "will", "would", "could", "should",
    "new", "more", "can", "her", "his", "its", "have", "has",
    "one", "get", "all", "day"
}

filtered_words = [
    word for word in words
    if word not in stop_words and len(word) > 2
]

word_counts = Counter(filtered_words)
top20 = word_counts.most_common(20)

top20_df = pd.DataFrame(
    top20,
    columns=["Word", "Count"]
)

print("\n前20大關鍵字：")
print(top20_df)

plt.figure(figsize=(12, 6))
plt.bar(top20_df["Word"], top20_df["Count"])

plt.title("Top 20 Keywords")
plt.xlabel("Keyword")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/top20_keywords.png")
plt.show()

# ==========================
# 4. Word Cloud 關鍵字雲
# ==========================
text_for_cloud = " ".join(filtered_words)

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color="white"
).generate(text_for_cloud)

plt.figure(figsize=(15, 8))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("News Keyword Word Cloud")

plt.savefig("output/wordcloud.png", bbox_inches="tight")
plt.show()

# ==========================
# 5. 年度新聞趨勢分析
# ==========================
df["date"] = pd.to_datetime(df["date"])

year_counts = (
    df["date"]
    .dt.year
    .value_counts()
    .sort_index()
)

print("\n各年度新聞數量：")
print(year_counts)

plt.figure(figsize=(12, 6))

plt.plot(
    year_counts.index,
    year_counts.values,
    marker="o"
)

plt.title("News Trend by Year")
plt.xlabel("Year")
plt.ylabel("Number of News")
plt.grid(True)
plt.tight_layout()

plt.savefig("output/news_trend_by_year.png")
plt.show()