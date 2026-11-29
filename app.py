from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Spotify Analytics",
    page_icon="🎵",
    layout="wide"
)

st.title("🎵 Spotify Catalogue Analysis Dashboard")
st.write("Interactive analysis of Spotify music data")

# Load dataset
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "spotify_data.csv"


@st.cache_data
def load_data():
    df = pd.read_csv(DATA)
    df = df.drop_duplicates().copy()

    if "Release Date" in df.columns:
        df["Release Date"] = pd.to_datetime(df["Release Date"], errors="coerce")
        df["Release Year"] = df["Release Date"].dt.year

    if "Duration" in df.columns:
        df["Duration (Minutes)"] = df["Duration"] / 60000

    return df


df = load_data()

if df.empty:
    st.error("The dataset is empty.")
    st.stop()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_album = []
if "Album Name" in df.columns:
    albums = sorted(df["Album Name"].dropna().unique())
    selected_album = st.sidebar.multiselect("Select Album", albums)

year_range = None
if "Release Year" in df.columns:
    years = df["Release Year"].dropna()
    if not years.empty:
        min_year, max_year = int(years.min()), int(years.max())
        if min_year == max_year:
            st.sidebar.caption(f"Release Year: {min_year}")
            year_range = (min_year, max_year)
        else:
            year_range = st.sidebar.slider(
                "Release Year",
                min_year,
                max_year,
                (min_year, max_year)
            )

# Apply filters
filtered_df = df.copy()

if selected_album and "Album Name" in filtered_df.columns:
    filtered_df = filtered_df[filtered_df["Album Name"].isin(selected_album)]

if year_range is not None and "Release Year" in filtered_df.columns:
    filtered_df = filtered_df[filtered_df["Release Year"].between(*year_range)]

if filtered_df.empty:
    st.warning("No records found. Change your filters.")
    st.stop()

# KPI metrics
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Tracks", len(filtered_df))

c2.metric(
    "Total Albums",
    filtered_df["Album Name"].nunique() if "Album Name" in filtered_df.columns else 0
)

avg_energy = (
    round(filtered_df["Energy"].mean(), 3)
    if "Energy" in filtered_df.columns and not filtered_df["Energy"].dropna().empty
    else "N/A"
)
c3.metric("Average Energy", avg_energy)

avg_dance = (
    round(filtered_df["Danceability"].mean(), 3)
    if "Danceability" in filtered_df.columns and not filtered_df["Danceability"].dropna().empty
    else "N/A"
)
c4.metric("Average Danceability", avg_dance)

st.divider()

# Release year chart
st.subheader("Tracks by Release Year")

if "Release Year" in filtered_df.columns and not filtered_df["Release Year"].dropna().empty:
    year_data = (
        filtered_df.dropna(subset=["Release Year"])
        .assign(**{"Release Year": lambda d: d["Release Year"].astype(int)})
        .groupby("Release Year", as_index=False)
        .size()
        .rename(columns={"size": "Tracks"})
        .sort_values("Release Year")
    )

    fig1 = px.bar(
        year_data,
        x="Release Year",
        y="Tracks",
        title="Number of Tracks Released per Year"
    )
    fig1.update_xaxes(type="category")

    st.plotly_chart(fig1, width="stretch")
else:
    st.info("No valid release year data available to plot.")