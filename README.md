# Customer Analytics Pipeline

# Team 
- Name : mohamed mahmoud
- Name : yousef waleed
- Name : omar ahmed

---

##  Project Description
This project implements a complete data analytics pipeline using Docker.  
The pipeline processes a raw dataset and performs preprocessing, analysis, visualization, and clustering.

---

## Technologies Used
- Python 3.11
- Pandas, NumPy
- Scikit-learn
- Matplotlib, Seaborn
- Docker

---

## How to Run

### 1. Build Docker Image
docker build -t analytics


### 2. Run Container
 docker run -it analytics


### 3. Run Pipeline
 python ingest.py dataset.csv

### Pipeline Flow
 ingest → preprocess → analytics → visualize → cluster

### Preprocessing Steps
- Data cleaning (remove duplicates, handle missing values)
- Encoding categorical variables
- Feature scaling (StandardScaler)
- Dimensionality reduction (PCA)
- Discretization (binning)

---

## Outputs

The pipeline generates:

- data_raw.csv
- data_preprocessed.csv
- insight1.txt
- insight2.txt
- insight3.txt
- summary_plot.png
- clusters.txt

All outputs are stored inside the `results/` folder.

---

## Insights Example
- Dataset shape and size
- Mean values of features
- Correlation between variables

---

## Clustering
- K-Means clustering applied
- Data grouped into 3 clusters
- Cluster distribution saved in `clusters.txt`

---

## Docker Usage
project run in Docker container to ensure consistency.

---

## Screenshots

![Pipeline Output](screenshot.png)

------

## Conclusion
 project does a complete end to end data analytics pipeline using docker from raw data ingestion to clustering and generation.