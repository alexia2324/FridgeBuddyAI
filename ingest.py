import pandas as pd
import chromadb

client = chromadb.PersistentClient(path="./chroma")

collection = client.get_or_create_collection(
    name="recipes"
)

df = pd.read_csv("data/recipes_clean.csv")

for idx, row in df.iterrows():

    text = f"""
    Title:
    {row['title']}

    Ingredients:
    {row['ingredients']}

    Directions:
    {row['directions']}
    """

    collection.add(
        documents=[text],
        ids=[str(idx)]
    )

print("Done")