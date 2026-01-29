# Venezuela Oil Asset Segmentation & Strategy 🛢️

**Author:** Reginaldo Ahnaf
**Field of Study:** Information Technology Education (Pendidikan Teknologi Informasi)

---

### 🚀 Live Demo
**Access the interactive strategy dashboard [here](https://venezuela-oil-asset-segmentationgit-bp3ffggftyyrbqfznyda4u.streamlit.app/)**

---

## 📌 Background Problem
Venezuela holds massive oil reserves, yet managing these assets requires navigating complex operational variables. The challenges addressed in this project include:
* **Unstructured Technical Data:** Production data often exists in fragmented formats, slowing down rapid executive decision-making.
* **Small Sample Constraints:** Traditional predictive models (like Regression) tend to overfit on datasets with fewer than 50 records, leading to unreliable forecasts.
* **Prioritization Bias:** Without a standardized framework, it is difficult to objectively identify which fields require immediate capital investment (CAPEX) versus operational maintenance (OPEX).

## 💡 Business Insights & Strategy
Using **K-Means Clustering**, this project transforms raw geological data into a framework for **Data-Driven Portfolio Management**:

* **Strategic Tiering:** Assets are automatically grouped into 3 tiers, allowing management to allocate resources based on a field's actual potential vs. output.
* **EOR Candidate Identification:** Fields in the "Medium Asset" cluster are highlighted as prime candidates for **Enhanced Oil Recovery (EOR)** technology to maximize ROI.
* **Risk & Cost Mitigation:** By identifying "Marginal Assets" early, companies can implement strict cost controls or prepare for decommissioning, preventing "sunk cost" in depleting fields.
* **Maturity-Driven Decisions:** The correlation between `Field_Age` and `Production_Capacity` confirms the necessity of a specialized "Late-Life" management strategy for older basins.

## 🛠️ Project Overview
This project leverages **Unsupervised Machine Learning** to identify natural groupings of oil fields based on their **Proven Reserves** and **Production Capacity**. 

### Why Unsupervised Learning?
Clustering is the superior approach for this specific dataset because it utilizes **100% of the data** for pattern discovery and provides robust **strategic insights** rather than probabilistic guesses that are prone to error on small samples.

## 💻 Tech Stack
* **Language:** Python 3.9+
* **App Framework:** Streamlit
* **Machine Learning:** Scikit-Learn (K-Means, StandardScaler)
* **Data Tools:** Pandas, NumPy
* **Visualization:** Matplotlib, Seaborn

## 📊 Dataset
* **Source:** [Venezuela Oil Reservoirs & Fields 2026 (Kaggle)](https://www.kaggle.com/datasets/umarnabibhat/oil-reservoirs-dataset-of-venezuela)

## ⚙️ How to Run
1.  **Clone the repository:**
    ```bash
    git clone https://github.com/reginaldooo/venezuela-oil-asset-segmentation.git
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Launch the App:**
    ```bash
    streamlit run app.py
    ```

---
**Developed with  ☕  and Python by Reginaldo Ahnaf**
