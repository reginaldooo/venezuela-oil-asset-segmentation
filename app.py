import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Oil Asset Segmentation", layout="centered")

@st.cache_resource
def load_data():
    return joblib.load('oil_clustering_model.pkl')

data = load_data()
kmeans = data['kmeans']
scaler = data['scaler']
df_reff = data['data_preview']

st.title("🛢️ Venezuela Oil Asset Segmentation")
st.markdown("Using **Unsupervised Machine Learning (K-Means)** to cluster oil assets into strategic categories without human label bias.")

# --- Part 1: Visualize Existing Data ---
st.subheader("Asset Strength Map (Existing Fields)")

# Build plot
fig, ax = plt.subplots(figsize=(8, 6))
# Color by cluster
sns.scatterplot(data=df_reff, x='Proven_Reserves_Clean', y='Production_Capacity_Clean', 
                hue='Cluster', palette='viridis', s=200, style='Status', ax=ax)

plt.title("Clustering: Reserves vs Production")
plt.xlabel("Proven Reserves (Billion Barrels)")
plt.ylabel("Production Capacity (Barrels/Day)")
plt.grid(True, linestyle='--', alpha=0.6)
st.pyplot(fig)

st.info("""
**How to read this chart:**
* **Top-right corner:** \"Sultan\" assets (Large Reserves, High Production).
* **Bottom-left corner:** Small/old assets.
* **Color:** Shows cluster groups created by the AI.
""")

# --- Part 2: New Field Analysis ---
st.divider()
st.subheader("🔍 New Field Analysis")
with st.form("check_field"):
    col1, col2 = st.columns(2)
    with col1:
        reserves = st.number_input("Reserves (Billion Barrels)", value=10.0)
    with col2:
        capacity = st.number_input("Production (Barrels/Day)", value=50000.0)
    
    check = st.form_submit_button("Check Asset Category")

if check:
    # 1. Scale input (must match the training pipeline)
    input_data = [[reserves, capacity]]
    input_scaled = scaler.transform(input_data)
    
    # 2. Predict cluster
    cluster_res = kmeans.predict(input_scaled)[0]
    
    st.success(f"Ladang ini masuk ke **Cluster {cluster_res}**")
    
    # Provide a simple interpretation (Note: adjust thresholds based on your notebook summary)
    # This is simple display logic only
    if reserves > 100:
        st.markdown("### 💎 **Tier 1: Giant Asset**")
        st.write("Top priority for investment and maintenance.")
    elif reserves > 10:
        st.markdown("### ⚖️ **Tier 2: Medium Asset**")
        st.write("Stable asset, suitable for EOR (Enhanced Oil Recovery).")
    else:
        st.markdown("### 📉 **Tier 3: Small/Marginal Asset**")
        st.write("Requires strict cost efficiency.")