import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -----------------------------------
# 1. PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="PropValue Real Estate Analytics",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 PropValue Real Estate Analytics")
st.subheader("Real Estate Market Performance Dashboard")

# -----------------------------------
# 2. LOAD DATASET
# -----------------------------------

@st.cache_data
def load_data():

    # Locate the CSV file correctly
    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "raw"
        / "da_realestate_listings.csv"
    )

    data = pd.read_csv(file_path)

    data["listed_date"] = pd.to_datetime(data["listed_date"])

    return data


df = load_data()

# -----------------------------------
# 3. SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("Dashboard Filters")

selected_city = st.sidebar.multiselect(
    "Select City",
    options=sorted(df["city"].unique()),
    default=sorted(df["city"].unique())
)

selected_type = st.sidebar.multiselect(
    "Select Property Type",
    options=sorted(df["type"].unique()),
    default=sorted(df["type"].unique())
)

selected_transaction = st.sidebar.multiselect(
    "Transaction Type",
    options=sorted(df["transaction_type"].unique()),
    default=sorted(df["transaction_type"].unique())
)

# Apply filters
filtered_df = df[
    (df["city"].isin(selected_city))
    & (df["type"].isin(selected_type))
    & (df["transaction_type"].isin(selected_transaction))
]

# -----------------------------------
# 4. KPI METRICS
# -----------------------------------

st.divider()
st.header("Business Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Listings",
    f"{len(filtered_df):,}"
)

if not filtered_df.empty:

    col2.metric(
        "Average Price / Sq.Ft.",
        f"₹{filtered_df['price_per_sqft'].mean():,.0f}"
    )

    col3.metric(
        "Median Price / Sq.Ft.",
        f"₹{filtered_df['price_per_sqft'].median():,.0f}"
    )

    col4.metric(
        "Average Property Age",
        f"{filtered_df['age_years'].mean():.1f} years"
    )

else:
    st.warning("No properties match the selected filters.")

if filtered_df.empty:
    st.stop()

st.divider()

# -----------------------------------
# 5. PANEL 1 - MONTHLY LISTING TRENDS
# -----------------------------------

st.header("1. Monthly Market Trends")

monthly_data = (
    filtered_df
    .groupby(filtered_df["listed_date"].dt.to_period("M"))
    .size()
    .reset_index(name="Total Listings")
)

monthly_data["Month"] = monthly_data["listed_date"].astype(str)

fig1 = px.line(
    monthly_data,
    x="Month",
    y="Total Listings",
    markers=True,
    title="Monthly Property Listing Trends",
    labels={
        "Month": "Month",
        "Total Listings": "Number of Listings"
    }
)

fig1.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# -----------------------------------
# 6. PANEL 2 - CITY PERFORMANCE
# -----------------------------------

st.header("2. City Performance")

city_data = (
    filtered_df
    .groupby("city")
    .agg(
        Total_Listings=("listing_id", "count"),
        Average_Price=("price_per_sqft", "mean")
    )
    .reset_index()
)

city_data = city_data.sort_values(
    by="Average_Price",
    ascending=False
)

fig2 = px.bar(
    city_data,
    x="city",
    y="Average_Price",
    color="Average_Price",
    text_auto=".0f",
    title="Average Property Price per Sq.Ft. by City",
    labels={
        "city": "City",
        "Average_Price": "Average Price per Sq.Ft."
    }
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.subheader("City Performance Details")

st.dataframe(
    city_data.round(2),
    use_container_width=True,
    hide_index=True
)

# -----------------------------------
# 7. PANEL 3 - PROPERTY TYPE PERFORMANCE
# -----------------------------------

st.header("3. Property Type Performance")

type_data = (
    filtered_df
    .groupby("type")
    .agg(
        Total_Listings=("listing_id", "count"),
        Average_Price=("price_per_sqft", "mean")
    )
    .reset_index()
)

type_data = type_data.sort_values(
    by="Average_Price",
    ascending=False
)

fig3 = px.bar(
    type_data,
    x="type",
    y="Average_Price",
    color="type",
    text_auto=".0f",
    title="Average Price per Sq.Ft. by Property Type",
    labels={
        "type": "Property Type",
        "Average_Price": "Average Price per Sq.Ft."
    }
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# -----------------------------------
# 8. PROPERTY LISTING DETAILS
# -----------------------------------

st.divider()

st.header("Property Listing Details")

st.write(
    "Explore individual property listings using the filters "
    "available in the sidebar."
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------------
# 9. FOOTER
# -----------------------------------

st.divider()

st.caption(
    "PropValue Real Estate Analytics | "
    "Data Analyst Internship | Week 3"
)