import streamlit as st
import pandas as pd
import plotly.express as px

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Intertech Melbourne Real Estate Hub",
    page_icon="🏠",
    layout="wide"
)

# --- 2. DATA LOADING & PREPROCESSING ---
@st.cache_data
def load_data():
    df = pd.read_csv('melb_data.csv')
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
    return df

df = load_data()

# --- 3. SIDEBAR BRANDING & FILTERS ---
st.sidebar.image("https://via.placeholder.com/200x80?text=INTERTECH+ARD", use_column_width=True)
st.sidebar.title("Strategic Filters")

# Filters
regions = st.sidebar.multiselect("Select Regions", df['Regionname'].unique(), default=df['Regionname'].unique())
prop_types = st.sidebar.multiselect("Property Type", df['Type'].unique(), default=df['Type'].unique())
room_range = st.sidebar.slider("Number of Rooms", int(df['Rooms'].min()), int(df['Rooms'].max()), (1, 5))

# Filtered Data
filtered_df = df[
    (df['Regionname'].isin(regions)) & 
    (df['Type'].isin(prop_types)) & 
    (df['Rooms'].between(room_range[0], room_range[1]))
]

st.sidebar.divider()
st.sidebar.info("Operational Context: Analysis of 13,500+ Melbourne property transactions.")
st.sidebar.write("#intertechardsystems #jassim #roboverse")

# --- 4. EXECUTIVE DASHBOARD ---
st.title("🏠 Melbourne Real Estate Intelligence Hub")
st.markdown("### Market Dynamics & Urban Investment Analytics | Powered by Intertech AI")

# KPI Metrics
c1, c2, c3, c4 = st.columns(4)
avg_price = filtered_df['Price'].mean()
total_listings = len(filtered_df)
median_dist = filtered_df['Distance'].median()
avg_rooms = filtered_df['Rooms'].mean()

c1.metric("Average Sale Price", f"${avg_price:,.0f}")
c2.metric("Total Listings", f"{total_listings:,}")
c3.metric("Median Distance to CBD", f"{median_dist} km")
c4.metric("Avg Rooms per Unit", f"{avg_rooms:.1f}")

st.divider()

# --- 5. VISUAL ANALYTICS ---
t1, t2, t3 = st.tabs(["🗺️ Geographic Distribution", "📊 Price Analysis", "🏘️ Regional Trends"])

with t1:
    st.subheader("Property Mapping & Density")
    # Using Lattitude/Longtitude for mapping
    fig_map = px.scatter_mapbox(filtered_df, lat="Lattitude", lon="Longtitude", 
                                color="Price", size="Rooms",
                                hover_name="Suburb", hover_data=["Address", "SellerG"],
                                color_continuous_scale=px.colors.sequential.Viridis,
                                zoom=9, height=600)
    fig_map.update_layout(mapbox_style="carto-positron")
    st.plotly_chart(fig_map, use_container_width=True)

with t2:
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Price Distribution")
        fig_price = px.histogram(filtered_df, x="Price", nbins=50, 
                                 title="Volume of Sales by Price Bracket",
                                 color_discrete_sequence=['#2ecc71'])
        st.plotly_chart(fig_price, use_container_width=True)
    
    with col_b:
        st.subheader("Price vs. Distance to CBD")
        fig_dist = px.scatter(filtered_df, x="Distance", y="Price", color="Type",
                              trendline="ols", title="Impact of Centrality on Value")
        st.plotly_chart(fig_dist, use_container_width=True)

with t3:
    st.subheader("Regional Market Share")
    reg_data = filtered_df.groupby('Regionname').agg({'Price': 'mean', 'Suburb': 'count'}).reset_index()
    reg_data.columns = ['Region', 'Avg Price', 'Listings']
    
    fig_reg = px.bar(reg_data.sort_values('Avg Price', ascending=False), 
                     x='Region', y='Avg Price', color='Listings',
                     title="Average Price per Region (Colored by Volume)")
    st.plotly_chart(fig_reg, use_container_width=True)

# --- 6. DATA EXPLORER ---
st.divider()
with st.expander("🔍 Deep Search: Property Inventory"):
    st.dataframe(filtered_df[['Suburb', 'Address', 'Rooms', 'Type', 'Price', 'SellerG', 'Date', 'Distance']], use_container_width=True)

# --- 7. EXPORT ---
st.download_button("Export Market Intelligence", filtered_df.to_csv(index=False), "Intertech_Melbourne_Report.csv", "text/csv")