import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Exoplanet Explorer")

# Collect basic information
name = "Jada Willemse"
field = "Astrophysics - Exoplanets"
institution = "Northwest University"

# Display basic profile information
st.header("Researcher Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Institution:** {institution}")

st.image(
    "https://news.mit.edu/sites/default/files/images/202101/TOI-1233-planets-tess-mit-a1.jpg",
    caption="Exoplanetary Science"
)

# Add a section for publications
st.header("Publications")
uploaded_file = st.file_uploader("Upload a CSV of Publications", type="csv")

if uploaded_file:
    publications = pd.read_csv(uploaded_file)
    st.dataframe(publications)

    # Add filtering for year or keyword
    keyword = st.text_input("Filter by keyword", "")
    if keyword:
        filtered = publications[
            publications.apply(lambda row: keyword.lower() in row.astype(str).str.lower().values, axis=1)
        ]
        st.write(f"Filtered Results for '{keyword}':")
        st.dataframe(filtered)
    else:
        st.write("Showing all publications")

# Add a section for visualizing publication trends
st.header("Publication Trends")
if uploaded_file:
    if "Year" in publications.columns:
        year_counts = publications["Year"].value_counts().sort_index()
        st.bar_chart(year_counts)
    else:
        st.write("The CSV does not have a 'Year' column to visualize trends.")

# Add STEM Data Section
st.header("Explore Exoplanet Data")

# Generate dummy exoplanet data
exoplanet_data = pd.DataFrame({
    "Exoplanet": ["Kepler-22b", "Proxima Centauri b", "TRAPPIST-1e", "Gliese 581g", "HD 209458b"],
    "Radius (Earth Units)": [2.4, 1.1, 0.9, 1.5, 1.3],
    "Orbital Period (days)": [290, 11.2, 6.1, 37, 3.5],
    "Discovery Year": [2011, 2016, 2017, 2010, 1999],
})

star_data = pd.DataFrame({
    "Star": ["Proxima Centauri", "TRAPPIST-1", "Kepler-22", "Gliese 581", "HD 209458"],
    "Type": ["M-dwarf", "Ultra-cool dwarf", "G-type", "M-dwarf", "G-type"],
    "Distance (ly)": [4.24, 39, 600, 20.4, 159],
})

# Tabbed view for Exoplanet data
st.subheader("Exoplanet Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["Exoplanets", "Stars"]
)

if data_option == "Exoplanets":
    st.write("### Exoplanet Data")
    st.dataframe(exoplanet_data)
    # Filter by orbital period
    period_filter = st.slider("Filter by Orbital Period (days)", 0.0, 400.0, (0.0, 400.0))
    filtered_exoplanets = exoplanet_data[
        exoplanet_data["Orbital Period (days)"].between(period_filter[0], period_filter[1])
    ]
    st.write(f"Filtered Results for Orbital Period {period_filter}:")
    st.dataframe(filtered_exoplanets)

elif data_option == "Stars":
    st.write("### Host Star Data")
    st.dataframe(star_data)
    # Filter by distance
    distance_filter = st.slider("Filter by Distance (light years)", 0.0, 700.0, (0.0, 700.0))
    filtered_stars = star_data[
        star_data["Distance (ly)"].between(distance_filter[0], distance_filter[1])
    ]
    st.write(f"Filtered Results for Distance Range {distance_filter}:")
    st.dataframe(filtered_stars)

# Add a contact section
st.header("Contact Information")
email = "jada.swillemse@gmail.com"
st.write(f"You can reach {name} at {email}.")
