# 🎬 Netflix Insights — Content Intelligence & Catalogue Analytics

An interactive data analytics dashboard built using Python, Pandas, Plotly and Streamlit to explore Netflix's content catalogue and uncover insights about movies, TV shows, genres, ratings, countries and release trends.

## 📌 Project Overview

Netflix Insights is a data analytics project that transforms Netflix catalogue data into meaningful visual insights through an interactive, single-page dashboard.

The project focuses on understanding the composition and distribution of Netflix's content catalogue using data cleaning, exploratory data analysis (EDA), data visualization and interactive filtering.

## ✨ Dashboard Features

- **Content Overview:** Explore the distribution of movies and TV shows.
- **Key Performance Indicators:** View total titles, movies, TV shows and countries represented.
- **Content Mix:** Compare movies and TV shows using an interactive chart.
- **Release Trends:** Analyze content release patterns over the years.
- **Genre Analysis:** Identify the most frequently represented genres.
- **Global Content Distribution:** Explore country associations in the catalogue.
- **Content Ratings:** Understand the distribution of content ratings.
- **Duration Analysis:** Examine movie durations and TV show seasons.
- **Interactive Filters:** Filter the dashboard by content type, rating, release year and country.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit

## 📊 Dataset

**Dataset:** Netflix Movies and TV Shows

**Source:** Kaggle — Netflix Movies and TV Shows

The dataset contains information about Netflix titles, including title, director, cast, country, release year, rating, duration and genre.

Note: This project analyzes catalogue metadata. It does not contain Netflix viewership or audience engagement data, so the analysis does not represent actual viewing popularity.

## 📁 Project Structure

```text
Netflix-Insights/
│
├── app.py
├── common.py
├── requirements.txt
├── README.md
│
└── analysis_outputs/
    └── netflix_final.csv
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/manaswini791/Netflix-Insights.git
cd Netflix-Insights
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Prepare the dataset

Download the Netflix Movies and TV Shows dataset from Kaggle.

Prepare the cleaned dataset and place it at:

```text
analysis_outputs/netflix_final.csv
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 🎯 Project Objectives

- Perform data cleaning and preprocessing.
- Conduct exploratory data analysis.
- Identify patterns in Netflix catalogue metadata.
- Build meaningful interactive visualizations.
- Present analytical findings through a user-friendly dashboard.

## 👩‍💻 Author

**Manaswini Vayyasi**

B.Tech — Artificial Intelligence and Data Science

GitHub: [manaswini791](https://github.com/manaswini791)

---

⭐ If you find this project interesting, consider giving the repository a star!
