import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np # Tambahkan ini untuk handle array

st.set_page_config(page_title="Oil Asset Segmentation", layout="centered")

# Gunakan try-except agar tidak crash jika file model belum di-upload
@st.cache_resource
def load_data():
    try:
        return joblib.load('oil_clustering_model.pkl')
    except FileNotFoundError:
        return None

data = load_data()

if data is None:
    st.error("⚠️ Model file 'oil_clustering_model.pkl' not found. Please run the notebook first and upload the file.")
    st.stop()

kmeans = data['kmeans']
scaler = data['scaler']
df_reff = data['data_preview']

st.title("🛢️ Venezuela Oil Asset Segmentation")
st.markdown("Using **Unsupervised Machine Learning (K-Means)** to cluster oil assets into strategic categories without human label bias.")

# --- Part 1: Visualize Existing Data ---
st.subheader("Asset Strength Map (Existing Fields)")

# Build plot (Gunakan style seaborn agar lebih profesional)
sns.set_theme(style="whitegrid")
fig, ax = plt.subplots(figsize=(10, 6))

# Color by cluster
scatter = sns.scatterplot(
    data=df_reff, 
    x='Proven_Reserves_Clean', 
    y='Production_Capacity_Clean', 
    hue='Cluster', 
    palette='viridis', 
    s=200, 
    style='Status', 
    ax=ax
)

ax.set_title("Clustering Results: Reserves vs Production", fontsize=14)
ax.set_xlabel("Proven Reserves (Billion Barrels)", fontsize=12)
ax.set_ylabel("Production Capacity (Barrels/Day)", fontsize=12)

# Masukkan fig ke dalam st.pyplot
st.pyplot(fig)

st.info("""
**How to read this chart:**
* **Top-right corner:** "Sultan" assets (Large Reserves, High Production).
* **Bottom-left corner:** Small or declining assets.
* **Color:** Shows cluster groups created by the AI based on data patterns.
""")

# --- Part 2: New Field Analysis ---
st.divider()
st.subheader("🔍 New Field Analysis")
st.write("Input reservoir data to see which strategic cluster it belongs to.")

with st.form("check_field"):
    col1, col2 = st.columns(2)
    with col1:
        reserves = st.number_input("Reserves (Billion Barrels)", min_value=0.0, value=10.0, step=0.1)
    with col2:
        capacity = st.number_input("Production (Barrels/Day)", min_value=0.0, value=50000.0, step=1000.0)
    
    check = st.form_submit_button("Check Asset Category")

if check:
    # 1. Scale input
    input_data = np.array([[reserves, capacity]]) # Gunakan numpy array
    input_scaled = scaler.transform(input_data)
    
    # 2. Predict cluster
    cluster_res = kmeans.predict(input_scaled)[0]
    
    st.success(f"This field is classified under **Cluster {cluster_res}**")
    
    # Logic interpretasi (Bisa kamu sesuaikan lagi setelah melihat cluster_summary di notebook)
    if reserves > 100:
        st.markdown("### 💎 **Strategic Tier: Giant Asset**")
        st.write("This asset is a top priority for national production. Focus on long-term infrastructure and maintenance.")
    elif reserves > 10:
        st.markdown("### ⚖️ **Strategic Tier: Medium Asset**")
        st.write("Stable asset. Highly suitable for Enhanced Oil Recovery (EOR) to maximize output.")
    else:
        st.markdown("### 📉 **Strategic Tier: Small/Marginal Asset**")
        st.write("Requires strict cost efficiency. Monitor for potential decommissioning or small-scale optimization.")