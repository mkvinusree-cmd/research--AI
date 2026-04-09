import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

# Load data
df = pd.read_csv("papers.csv")

# Clean text
df['abstract'] = df['abstract'].str.lower()

# Convert text → numbers
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(df['abstract'])

# Group into topics
kmeans = KMeans(n_clusters=3)
df['topic'] = kmeans.fit_predict(X)

# Count papers per topic
topic_counts = df['topic'].value_counts()

print("\n📊 Topic Distribution:")
print(topic_counts)

# Detect research gaps
print("\n🔍 Research Gaps:")
for topic, count in topic_counts.items():
    if count < 10:
        print(f"👉 Topic {topic} has only {count} papers → GAP")

# Save result
df.to_csv("final.csv", index=False)

print("\n✅ DONE - final.csv created")