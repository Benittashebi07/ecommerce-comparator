import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load dataset
df = pd.read_csv("flipkart_amazon_large_dataset.csv")

# Page Config
st.set_page_config(page_title="E-commerce Review Dashboard", layout="wide")

# ----------------------------
# SIDEBAR FILTERS
# ----------------------------
st.sidebar.header("Filter Data")

platform_filter = st.sidebar.multiselect(
    "Select Platform(s)",
    df["Platform"].unique(),
    default=df["Platform"].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category(ies)",
    df["Category"].unique(),
    default=df["Category"].unique()
)

date_filter = st.sidebar.date_input(
    "Select Review Date Range",
    value=[df["Review Date"].min(), df["Review Date"].max()]
)

# Convert filter inputs
df["Review Date"] = pd.to_datetime(df["Review Date"])
df_filtered = df[
    (df["Platform"].isin(platform_filter)) &
    (df["Category"].isin(category_filter)) &
    (df["Review Date"] >= pd.to_datetime(date_filter[0])) &
    (df["Review Date"] <= pd.to_datetime(date_filter[-1]))
]

# ----------------------------
# KPIs SECTION
# ----------------------------
st.markdown("## 🛍️ E-commerce Review Analysis Dashboard")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Average Rating ⭐", round(df_filtered["Rating"].mean(), 2))

with col2:
    st.metric("Total Reviews", len(df_filtered))

with col3:
    st.metric("Avg. Delivery Time 🚚", str(round(df_filtered["Delivery Time (days)"].mean(), 1)) + " days")

with col4:
    dominant_sentiment = df_filtered["Sentiment"].mode()[0]
    st.metric("Dominant Sentiment 😊", dominant_sentiment)

# ----------------------------
# PLATFORM COMPARISON
# ----------------------------
st.markdown("## 📊 Platform Comparison")

left, right = st.columns(2)

# Average rating bar chart
with left:
    avg_rating = df_filtered.groupby("Platform")["Rating"].mean().reset_index()
    fig1 = px.bar(avg_rating, x="Platform", y="Rating",
                  color="Platform", title="Average Rating by Platform")
    st.plotly_chart(fig1, use_container_width=True)

# Review volume pie chart
with right:
    platform_counts = df_filtered["Platform"].value_counts().reset_index()
    fig2 = px.pie(platform_counts, names="Platform", values="count",
                  title="Review Volume by Platform")
    st.plotly_chart(fig2, use_container_width=True)

# ----------------------------
# CATEGORY PERFORMANCE + SENTIMENT DISTRIBUTION
# ----------------------------
st.markdown("## 📦 Category Performance and Sentiment")

colA, colB = st.columns(2)

# Stacked sentiment bar chart
with colA:
    sentiment_dist = df_filtered.groupby(["Category", "Sentiment"]).size().reset_index(name="Count")
    fig3 = px.bar(sentiment_dist, x="Category", y="Count",
                  color="Sentiment", title="Sentiment Distribution by Category")
    st.plotly_chart(fig3, use_container_width=True)

# Top 5 Most Reviewed Products
with colB:
    top_products = df_filtered["Product Name"].value_counts().head(5).reset_index()
    top_products.columns = ["Product Name", "Reviews"]
    fig4 = px.bar(top_products, x="Reviews", y="Product Name",
                  orientation="h", title="Top 5 Most Reviewed Products")
    st.plotly_chart(fig4, use_container_width=True)

# ----------------------------
# RATING TREND OVER TIME
# ----------------------------
st.markdown("## 📈 Rating Trend Over Time")

df_trend = df_filtered.groupby(df_filtered["Review Date"].dt.to_period("W"))["Rating"].mean()
df_trend.index = df_trend.index.to_timestamp()

fig5 = go.Figure()
fig5.add_trace(go.Scatter(
    x=df_trend.index,
    y=df_trend.values,
    mode="lines+markers",
    line=dict(width=2)
))
fig5.update_layout(title="Weekly Average Rating Trend",
                   xaxis_title="Date", yaxis_title="Rating")
st.plotly_chart(fig5, use_container_width=True)
