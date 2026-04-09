import requests
import xml.etree.ElementTree as ET
import pandas as pd

url = "http://export.arxiv.org/api/query?search_query=ai&start=0&max_results=50"
response = requests.get(url)

root = ET.fromstring(response.text)

papers = []

for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
    title = entry.find('{http://www.w3.org/2005/Atom}title').text
    summary = entry.find('{http://www.w3.org/2005/Atom}summary').text
    
    papers.append({
        "title": title,
        "abstract": summary
    })

df = pd.DataFrame(papers)
df.to_csv("papers.csv", index=False)

print("✅ DONE - papers.csv created")