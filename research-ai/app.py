import streamlit as st
import pandas as pd

df = pd.read_csv("final.csv")

st.title("🔍 AI Research Gap Finder")

st.write("## 📄 Research Papers")
st.write(df[['title', 'topic']])

st.write("## 📊 Topic Distribution")
topic_counts = df['topic'].value_counts()
st.bar_chart(topic_counts)


st.write("## 🔥 Research Gaps")
for topic, count in topic_counts.items():
    if count < 10:
        st.write(f"👉 Topic {topic} has only {count} papers → GAP")


keywords = ["future work", "limitations", "more research"]

st.write("## 🧠 Advanced Gap Detection")

for i, row in df.iterrows():
    for word in keywords:
        if word in row['abstract']:
            st.write(f"👉 Paper suggests gap: {row['title']}")
            break