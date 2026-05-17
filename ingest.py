import sys
import pandas as pd
import os

# Check if the user provided the argument
if len(sys.argv) < 2:
    print("Error: Please provide the input file path.")
    print("Usage: python ingest.py <input_file.csv>")
    sys.exit(1)

input_path = sys.argv[1]

try:
    df = pd.read_csv(input_path)
    df.to_csv("data_raw.csv", index=False)
    print("Raw data saved.")

    # Dynamically use the exact Python executable currently running this script
    os.system(f'"{sys.executable}" preprocess.py data_raw.csv')
except FileNotFoundError:
    print(f"Error: The file '{input_path}' could not be found.")
