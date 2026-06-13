import pandas as pd

print("=== START PROCESARE ȘI CURĂȚARE DATASET ===")

# 1. Citim direct din fișierul mare doar primele 700 de rânduri (mult mai rapid!)
df = pd.read_csv("data/recipes.csv", nrows=700)
print("S-au extras primele 700 de rânduri brute din recipes.csv.")

# 2. Aplicăm curățarea direct pe ele în memorie
df = df.drop_duplicates()
df = df.dropna()

for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].astype(str).str.strip()

print(f"După eliminarea duplicatelor și valorilor goale, au rămas: {len(df)} rânduri.")

# 3. Salvăm SINGURUL fișier de care avem nevoie
df.to_csv("data/recipes_clean.csv", index=False)
print("✅ Succes! Fișierul curățat a fost salvat în: data/recipes_clean.csv")

print("\n=== STRUCTURA DATELOR TRIMISE SPRE RAG ===")
# Aici am adăugat afișarea numelor coloanelor sub formă de listă
print("Coloanele prezente în dataset sunt:")
print(df.columns.tolist())

print("\nDetalii tehnice tipuri de date (info):")
print(df.info())