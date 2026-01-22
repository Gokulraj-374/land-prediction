import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load Data
df = pd.read_csv("cleaned_house_data.csv")

# Train Model (if not already trained)
X = df[['number of bedrooms', 'number of bathrooms', 'number of floors',
        'condition of the house', 'grade of the house', 'Built Year',
        'Renovation Year', 'Number of schools nearby', 'Distance from the airport']]
y = df['Price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
pickle.dump(model, open("house_price_model.pkl", "wb"))

# Sidebar Navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["🏠 Home", "📊 Data Analysis", "📈 More Visualizations"])

if page == "🏠 Home":
    st.title("🏡 House Price Prediction Dashboard")
    
    st.sidebar.header("Enter House Details")
    bedrooms = st.sidebar.number_input("Number of Bedrooms", min_value=1, max_value=10, value=3)
    bathrooms = st.sidebar.number_input("Number of Bathrooms", min_value=1, max_value=5, value=2)
    floors = st.sidebar.number_input("Number of Floors", min_value=1, max_value=3, value=1)
    condition = st.sidebar.slider("Condition of the House (1-5)", 1, 5, 3)
    grade = st.sidebar.slider("Grade of the House (1-10)", 1, 10, 5)
    built_year = st.sidebar.number_input("Built Year", min_value=1900, max_value=2025, value=2000)
    renovation_year = st.sidebar.number_input("Renovation Year", min_value=1900, max_value=2025, value=2000)
    schools_nearby = st.sidebar.number_input("Number of Schools Nearby", min_value=0, max_value=10, value=2)
    airport_distance = st.sidebar.number_input("Distance from Airport (km)", min_value=1, max_value=50, value=10)

    model = pickle.load(open("house_price_model.pkl", "rb"))
    if st.sidebar.button("Predict Price"):
        input_data = np.array([[bedrooms, bathrooms, floors, condition, grade,
                                built_year, renovation_year, schools_nearby, airport_distance]])
        predicted_price = model.predict(input_data)[0]
        st.success(f"💰 Predicted House Price: ${predicted_price:,.2f}")

elif page == "📊 Data Analysis":
    st.title("📊 Data Analysis & Visualization")
    st.subheader("Dataset Overview")
    st.dataframe(df.head(10))
    st.subheader("Statistical Summary")
    st.write(df.describe())
    
    st.subheader("📉 Price Distribution")
    fig = px.histogram(df, x='Price', nbins=30, marginal="box", title="Price Distribution")
    st.plotly_chart(fig)
    
    st.subheader("📌 Scatter Plot: Price vs Bedrooms")
    fig = px.scatter(df, x='number of bedrooms', y='Price', title="Price vs Bedrooms", color='Price')
    st.plotly_chart(fig)
    
    st.subheader("📈 Box Plot: Price vs Condition")
    fig = px.box(df, x='condition of the house', y='Price', title="Price vs Condition")
    st.plotly_chart(fig)
    
    st.subheader("🏠 Price vs Grade")
    fig = px.bar(df, x='grade of the house', y='Price', title="Price vs Grade")
    st.plotly_chart(fig)
    
    st.subheader("📊 Pie Chart: House Grades")
    fig = px.pie(df, names='grade of the house', title="House Grade Distribution")
    st.plotly_chart(fig)
    
    st.subheader("📊 Violin Plot: Floors vs Price")
    fig = px.violin(df, x='number of floors', y='Price', title="Floors vs Price", box=True, points='all')
    st.plotly_chart(fig)

elif page == "📈 More Visualizations":
    st.title("📈 Additional Visualizations")
    
    st.subheader("🏡 Bar Chart: House Prices by Number of Bathrooms")
    fig = px.bar(df, x='number of bathrooms', y='Price', title="House Prices by Number of Bathrooms")
    st.plotly_chart(fig)
    
    st.subheader("📊 Pie Chart: House Condition Distribution")
    fig = px.pie(df, names='condition of the house', title="House Condition Distribution")
    st.plotly_chart(fig)
    
    # Interactive Map Visualization
    st.subheader("🗺️ House Locations Map")
    
    city_coords = {
        # Tamil Nadu Cities
        "Chennai": (13.0827, 80.2707),
        "Coimbatore": (11.0168, 76.9558),
        "Madurai": (9.9252, 78.1198),
        "Tiruchirappalli": (10.7905, 78.7047),
        "Salem": (11.6643, 78.1460),
        "Erode": (11.3410, 77.7172),
        "Vellore": (12.9165, 79.1325),
        "Tirunelveli": (8.7139, 77.7567),
        "Thoothukudi": (8.7642, 78.1348),
        "Kanchipuram": (12.8342, 79.7036),

        # Major Indian Cities
        "Bangalore": (12.9716, 77.5946),
        "Hyderabad": (17.3850, 78.4867),
        "Mumbai": (19.0760, 72.8777),
        "Delhi": (28.7041, 77.1025),
        "Kolkata": (22.5726, 88.3639),
        "Pune": (18.5204, 73.8567),
        "Ahmedabad": (23.0225, 72.5714),
        "Jaipur": (26.9124, 75.7873),
        "Lucknow": (26.8467, 80.9462),
        "Visakhapatnam": (17.6868, 83.2185)
    }
    
    if 'latitude' in df.columns and 'longitude' in df.columns:
        st.map(df[['latitude', 'longitude']])
        fig = px.scatter_mapbox(df, lat='latitude', lon='longitude', color='Price',
                                size='Price', zoom=5, mapbox_style="open-street-map",
                                title="House Price Map")
        st.plotly_chart(fig)
    
    else:
        st.warning("⚠️ Latitude and Longitude data Using default locations.")

        # Default sample data with more cities
        default_map_data = pd.DataFrame({
            'latitude': [val[0] for val in city_coords.values()],
            'longitude': [val[1] for val in city_coords.values()],
            'city': list(city_coords.keys())
        })
        st.map(default_map_data)
        
        # City selection dropdown
        location = st.selectbox("Select a city for visualization:", list(city_coords.keys()))
        
        lat, lon = city_coords[location]
        
        fig = px.scatter_mapbox(pd.DataFrame({'latitude': [lat], 'longitude': [lon], 'city': [location]}), 
                                lat='latitude', lon='longitude', zoom=10, 
                                mapbox_style="open-street-map", title=f"🏠 {location} House Map")
        st.plotly_chart(fig)
