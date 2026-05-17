import sys
import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.decomposition import PCA

input_path = sys.argv[1]
df = pd.read_csv(input_path)

# --- Data Cleaning ---
df = df.drop_duplicates()

# Fill missing numeric values
df = df.fillna(df.mean(numeric_only=True))

# --- Encoding categorical columns ---
for col in df.select_dtypes(include='object'):
    df[col] = LabelEncoder().fit_transform(df[col])

# --- Scaling ---
scaler = StandardScaler()
df[df.columns] = scaler.fit_transform(df)

# --- PCA (Dimensionality Reduction) ---
pca = PCA(n_components=min(3, len(df.columns)))
df_pca = pd.DataFrame(pca.fit_transform(df))

# --- Save the processed data ---
df_pca.to_csv("data_processed.csv", index=False)
print("Preprocessing done.")

# --- Trigger the next step ---
os.system(f'"{sys.executable}" analytics.py data_processed.csv')
