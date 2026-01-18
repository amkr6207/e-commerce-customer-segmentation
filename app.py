import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Config
st.set_page_config(page_title="E-commerce RFM Dashboard", layout="wide")

# Load Data
@st.cache_data
def load_data():
    rfm = pd.read_csv('rfm_segments.csv')
    return rfm

rfm = load_data()

# Sidebar
st.sidebar.title("📊 Filter Segments")
selected_segments = st.sidebar.multiselect(
    "Select Segments to View",
    options=rfm['Segment'].unique(),
    default=rfm['Segment'].unique()
)

filtered_rfm = rfm[rfm['Segment'].isin(selected_segments)]

# Header
st.title("🛍️ E-commerce Customer Segmentation (RFM)")
st.markdown("""
This dashboard uses **Recency, Frequency, and Monetary (RFM)** analysis to categorize customers into behavior-based segments.
This allows the marketing team to target customers with personalized strategies.
""")

# Top Level Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Customers", len(rfm))
col2.metric("Avg Monetary Value", f"${rfm['Monetary'].mean():.2f}")
col3.metric("Avg Frequency", f"{rfm['Frequency'].mean():.2f} orders")
col4.metric("Avg Recency", f"{rfm['Recency'].mean():.1f} days")

st.divider()

# Visualizations
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("👥 Customer Segment Distribution")
    fig, ax = plt.subplots(figsize=(8, 6))
    segment_counts = rfm['Segment'].value_counts()
    colors = sns.color_palette('viridis', len(segment_counts))
    segment_counts.plot(kind='pie', autopct='%1.1f%%', ax=ax, colors=colors, startangle=140)
    plt.ylabel("")
    st.pyplot(fig)

with row1_col2:
    st.subheader("💰 Revenue by Segment")
    fig, ax = plt.subplots(figsize=(8, 6))
    segment_revenue = rfm.groupby('Segment')['Monetary'].sum().sort_values(ascending=False)
    sns.barplot(x=segment_revenue.values, y=segment_revenue.index, palette='magma', ax=ax)
    plt.xlabel("Total Revenue ($)")
    st.pyplot(fig)

st.divider()

# Scatter Plot
st.subheader("📉 Recency vs. Monetary (by Segment)")
fig, ax = plt.subplots(figsize=(12, 6))
sns.scatterplot(
    data=filtered_rfm, 
    x='Recency', 
    y='Monetary', 
    hue='Segment', 
    size='Frequency', 
    sizes=(20, 200),
    alpha=0.7,
    ax=ax
)
plt.title("Customer Behavior: Recency vs spending")
st.pyplot(fig)

st.divider()

# Business Recommendations Table
st.subheader("💡 Strategic Marketing Recommendations")
recommendations = {
    'Champions': "Reward loyalty with VIP programs, early access to new products, and referrals.",
    'Loyal Customers': "Upsell higher-value products and offer personalized loyalty rewards.",
    'Potential Loyalists': "Recommend related products (cross-selling) and provide limited-time coupons.",
    'New Customers': "Nurture with onboarding emails and a 'second purchase' discount.",
    'At Risk': "Send 'We Miss You' emails and significant re-engagement discounts.",
    'Lost / Hibernating': "Run win-back campaigns with aggressive offers or focus resources elsewhere."
}

rec_df = pd.DataFrame(list(recommendations.items()), columns=['Segment', 'Action Plan'])
st.table(rec_df)

# Data Table
if st.checkbox("Show Raw Segment Data"):
    st.dataframe(filtered_rfm)
