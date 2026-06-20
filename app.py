import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(
    page_title="E-commerce Dashboard",
    layout="wide"
)

# ======================
# LOAD DATA
# ======================
df = pd.read_csv("products_500.csv")
df["revenue"] = df["price"] * df["quantity_sold"]

# ======================
# SIDEBAR MENU (PAGES)
# ======================
st.sidebar.title("🧭 Navigation")

page = st.sidebar.radio(
    "Go to",
    ["📊 Overview", "📦 Products", "📈 Analytics"]
)

# ======================
# PAGE 1: OVERVIEW
# ======================
if page == "📊 Overview":

    st.title("📊 Dashboard Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Products", len(df))
    col2.metric("Total Revenue", f"${int(df['revenue'].sum()):,}")
    col3.metric("Avg Price", f"${round(df['price'].mean(), 2)}")

    st.divider()

    st.subheader("🏆 Top 10 Products")

    top = df.sort_values("quantity_sold", ascending=False).head(10)

    fig, ax = plt.subplots()
    ax.bar(top["product_name"], top["quantity_sold"])
    plt.xticks(rotation=45, ha='right') # Added 'ha' to align text nicely
    plt.tight_layout() # Fixes text getting cut off

    st.pyplot(fig)

# ======================
# PAGE 2: PRODUCTS
# ======================
elif page == "📦 Products":

    st.title("📦 Products List")

    # CATEGORY FILTER
    category = st.selectbox("Select Category", ["All"] + list(df["category"].unique()))

    if category != "All":
        df = df[df["category"] == category]

    st.dataframe(df, use_container_width=True)

# ======================
# PAGE 3: ANALYTICS
# ======================
elif page == "📈 Analytics":

    st.title("📈 Data Analytics")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💰 Revenue by Category")
        cat_rev = df.groupby("category")["revenue"].sum()

        fig1, ax1 = plt.subplots()
        ax1.pie(cat_rev, labels=cat_rev.index, autopct="%1.1f%%")
        st.pyplot(fig1)

    with col2:
        st.subheader("📊 Price Distribution")

        fig2, ax2 = plt.subplots()
        sns.histplot(df["price"], bins=20, kde=True, ax=ax2)
        st.pyplot(fig2)
