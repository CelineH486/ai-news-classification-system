import os

print("=================================")
print(" News Analytics Dashboard ")
print("=================================")

files = [
    "output/top10_categories.png",
    "output/top20_keywords.png",
    "output/wordcloud.png",
    "output/news_trend_by_year.png"
]

print("\n分析結果：")

for file in files:

    if os.path.exists(file):
        print(f"✓ {file}")
    else:
        print(f"✗ {file}")

print("\nDashboard Ready!")