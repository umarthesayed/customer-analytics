import sys
import pandas as pd
import os

df = pd.read_csv(sys.argv[1])  # Fixed: was sys.argv[0] (which is the script name)

with open("insight1.txt", "w") as f:
    f.write(f"Dataset shape: {df.shape}")

with open("insight2.txt", "w") as f:
    f.write(f"Mean values:\n{df.mean().to_string()}")

with open("insight3.txt", "w") as f:
    f.write(f"Correlation:\n{df.corr().to_string()}")

print("Analytics done.")

os.system(f'"{sys.executable}" visualize.py data_processed.csv')  # Fixed filename
