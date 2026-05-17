import sys
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend (needed inside Docker)
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv(sys.argv[1])

plt.figure(figsize=(10, 8))

# Histogram
df.hist()
plt.tight_layout()
plt.savefig("summary_plot.png")

# Heatmap
plt.figure()
sns.heatmap(df.corr(), annot=True)
plt.tight_layout()
plt.savefig("heatmap_plot.png")

print("Visualization done.")

os.system(f'"{sys.executable}" cluster.py data_processed.csv')  # Fixed filename
