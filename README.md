# Venezuela Oil Asset Segmentation & Strategy 🛢️

## Project Overview
This project leverages **Unsupervised Machine Learning (K-Means Clustering)** to analyze the Venezuela Oil Reservoirs dataset. 

Instead of performing traditional regression or classification on a limited dataset, this project focuses on **Strategic Asset Segmentation**. By using clustering algorithms, we identify natural groupings of oil fields based on their **Proven Reserves** and **Production Capacity**, allowing for unbiased categorization of assets into strategic tiers (e.g., Giant/Tier 1 vs. Marginal/Tier 3).

## Dataset
The dataset used in this project provides a curated table of major Venezuelan oil reservoirs, including operational attributes such as basin regions, proven reserves, production capacity, and oil grades.

Source: [Venezuela Oil Reservoirs & Fields 2026 (Kaggle)](https://www.kaggle.com/datasets/umarnabibhat/oil-reservoirs-dataset-of-venezuela)

## Key Features
* **Smart Segmentation:** Uses K-Means to group oil fields without human bias.
* **Strategic Tiers:** Automatically classifies assets into actionable categories (e.g., High Priority Investment vs. Maintenance Mode).
* **Interactive Dashboard:** A **Streamlit** web app that allows stakeholders to visualize the asset map and predict the tier of new discoveries.
* **Data-Driven:** Overcomes the limitations of small datasets by focusing on pattern recognition rather than unstable predictive modeling.

## Why Unsupervised Learning?
The available dataset contains fewer than 50 records. Standard supervised learning models (Random Forest, XGBoost) are prone to severe overfitting and instability on such small data. 

**Clustering is the superior approach here because:**
1.  It utilizes **100% of the data** for pattern discovery (no need to split training/testing data).
2.  It identifies **intrinsic structures** in the geological data.
3.  It provides robust **business insights** (asset tiering) rather than probabilistic guesses.

## Tech Stack
* **Language:** Python 3.9+
* **App Framework:** Streamlit
* **Machine Learning:** Scikit-Learn (K-Means, StandardScaler)
* **Data Manipulation:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn

## How to Run
1.  **Clone the repository:**
    ```bash
    git clone https://github.com/reginaldooo/venezuela-oil-asset-segmentation.git
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Process Data & Train Model:**
    Run the Jupyter Notebook `main.ipynb` to generate the model file (`oil_clustering_model.pkl`).
4.  **Launch the App:**
    ```bash
    streamlit run app.py
    ```

## Limitations
* **Dataset Size:** The analysis is based on a small snapshot of public data. Clusters may shift significantly if more data is added.
* **Feature Scope:** The current segmentation relies heavily on Reserves and Production Capacity. It does not account for operational costs, oil viscosity, or depth, which are also critical factors.

## 🚀 Recommendations for Future Development
If you wish to extend or improve this project, here are the recommended next steps:

1.  **Integrate Geospatial Analysis:**
    * Use libraries like **Folium** or **Plotly Mapbox** to plot the clusters on a real map of Venezuela. Visualizing the geographic distribution of "Tier 1" assets would add immense value.
    
2.  **Advanced Clustering Algorithms:**
    * Experiment with **DBSCAN** (Density-Based Spatial Clustering) to handle outliers better.
    * Try **Hierarchical Clustering** (Dendrograms) to see sub-groups within the main tiers.

3.  **Enrich the Dataset:**
    * Scrape external sources (OPEC reports, S&P Global) to add financial columns like *Estimated Breakeven Price ($)*. This would allow for "Profitability Clustering".

4.  **Deployment:**
    * Deploy the Streamlit app to **Streamlit Community Cloud** or **Hugging Face Spaces** so it can be accessed publicly without running code locally.