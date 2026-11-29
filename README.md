# Spotify Music Data Analysis using python

## Project overview
Analyze a 595-row Spotify track catalogue (16 columns) using Python. The project includes data cleaning, exploratory data analysis, visualizations, and a Streamlit dashboard.

## Dataset
Place `spotify_data.csv` in the project root. The supplied dataset contains:
Track Name, Album Name, Tempo, Key, Mode, Release Date, Energy, Danceability,
Loudness, Speechiness, Acousticness, Instrumentalness, Liveness,
Time Signature, Valence, Duration.

## Libraries
- pandas, numpy: cleaning and analysis
- matplotlib, seaborn: static charts
- plotly: interactive charts
- streamlit: dashboard

## Setup (Windows)
```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Copy `spotify_data.csv` into this folder, then run:
 "spotify music analysis.ipynb" in jupyter notebook or vscode 

This creates cleaned data, summary tables, and charts inside `outputs/`.

Run the dashboard:
```bash
streamlit run app.py
```

## Questions explored
1. How are tracks distributed by release year?
2. Which albums have the most tracks?
3. What are the distributions of energy, danceability, valence and tempo?
4. How are audio features correlated?
5. What are the most energetic and danceable tracks?
6. How does average energy or danceability vary by release year?

## Important interpretation
Spotify audio features are scores/measurements, not subjective quality ratings. The dataset does not contain artist names, streams, popularity, or listener demographics, so the project does not claim to analyze those fields.
