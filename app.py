
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Netflix Insights",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# 2. NETFLIX THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0B0B0F;
    color: #FFFFFF;
}

[data-testid="stSidebar"] {
    display: none;
}

[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 100% !important;
    padding: 0.45rem 1.3rem 0.3rem 1.3rem !important;
}

.hero {
    height: 96px;
    border-radius: 11px;
    padding: 12px 25px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    background:
      linear-gradient(90deg,
        rgba(5,5,8,0.98) 0%,
        rgba(10,7,10,0.88) 48%,
        rgba(10,7,10,0.25) 100%),
      url("https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?auto=format&fit=crop&w=1800&q=85");
    background-size: cover;
    background-position: center;
    border: 1px solid #382027;
    margin-bottom: 7px;
}

.hero-label {
    color: #FF4B55;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 30px;
    line-height: 1.1;
    font-weight: 900;
    margin: 3px 0;
}

.hero-subtitle {
    color: #D5CDD0;
    font-size: 10px;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stSlider"] label {
    color: #DAD5D8 !important;
    font-size: 9px !important;
    font-weight: 700 !important;
    margin-bottom: 0 !important;
}

div[data-testid="stSelectbox"] > div > div {
    background: #19191F;
    min-height: 31px;
}

div[data-testid="stSelectbox"] {
    margin-bottom: 0 !important;
}

.result-strip {
    background: #19151A;
    border: 1px solid #39232B;
    border-radius: 7px;
    padding: 6px 12px;
    color: #C9C1C6;
    font-size: 10px;
    margin: 3px 0 8px 0;
}

.result-number {
    color: #FF4B55;
    font-weight: 800;
}

div[data-testid="stMetric"] {
    background: linear-gradient(140deg, #24191F, #17171D);
    border: 1px solid #40252D;
    border-left: 3px solid #E50914;
    border-radius: 8px;
    padding: 6px 10px;
    min-height: 58px;
}

div[data-testid="stMetricLabel"] {
    color: #BDB7BC;
    font-size: 9px;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF;
    font-size: 21px;
    font-weight: 800;
}

.section-title {
    font-size: 12px;
    font-weight: 800;
    color: #FFFFFF;
    border-left: 3px solid #E50914;
    padding: 2px 0 2px 8px;
    margin: 0 0 7px 0;
}

div[data-testid="stPlotlyChart"] {
    background: #121218;
    border: 1px solid #29262E;
    border-radius: 9px;
    padding: 2px 4px;
}

hr {
    border-color: #302830;
    margin: 7px 0 !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.45rem;
}

@media (max-width: 1000px) {
    .block-container {
        padding-left: 0.6rem !important;
        padding-right: 0.6rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD DATASET
# =========================================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_PATHS = [
    PROJECT_DIR / "analysis_outputs" / "netflix_final.csv",
    PROJECT_DIR / "dashboard" / "analysis_outputs" / "netflix_final.csv",
    Path(r"C:\Users\nagaa\Downloads\archive (1)\analysis_outputs\netflix_final.csv"),
    Path(r"C:\Users\nagaa\Downloads\archive (1)\netflix_final.csv")
]


@st.cache_data
def load_data():

    csv_path = next(
        (p for p in DATA_PATHS if p.exists()),
        None
    )

    if csv_path is None:
        raise FileNotFoundError(
            "netflix_final.csv not found. Checked:\n" +
            "\n".join(str(p) for p in DATA_PATHS)
        )

    data = pd.read_csv(csv_path)
    data.columns = data.columns.str.strip()

    for col in data.select_dtypes(include="object").columns:
        data[col] = (
            data[col]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

    for col in ["release_year", "duration_value"]:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

    required = [
        "type", "release_year", "listed_in",
        "country", "rating"
    ]

    missing = [c for c in required if c not in data.columns]

    if missing:
        raise ValueError(
            "Missing columns: " + ", ".join(missing)
        )

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Dataset loading error: {error}")
    st.stop()


# =========================================================
# 4. HEADER
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-label">CONTENT INTELLIGENCE PLATFORM</div>
    <div class="hero-title">NETFLIX INSIGHTS</div>
    <div class="hero-subtitle">
        Discover the stories behind the world's entertainment catalogue.
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# 5. FILTER 1 — CONTENT TYPE
# =========================================================

f1, f2, f3, f4 = st.columns(
    [0.9, 1.0, 1.7, 1.1],
    gap="small"
)

with f1:
    content_type = st.selectbox(
        "CONTENT TYPE",
        ["All", "Movie", "TV Show"],
        key="type_filter"
    )


# =========================================================
# 6. FILTER 2 — DYNAMIC CONTENT RATING
# =========================================================

type_base = df.copy()

if content_type != "All":
    type_base = type_base[
        type_base["type"] == content_type
    ]

rating_options = sorted(
    x for x in type_base["rating"].unique()
    if x and x != "Unknown"
)

rating_choices = ["All"] + rating_options

# Reset an old rating if it is not valid for this type

if (
    "rating_filter" not in st.session_state
    or st.session_state.rating_filter not in rating_choices
):
    st.session_state.rating_filter = "All"

with f2:
    selected_rating = st.selectbox(
        "CONTENT RATING",
        rating_choices,
        key="rating_filter"
    )


# =========================================================
# 7. FILTER DATA FOR AVAILABLE YEARS
# =========================================================

year_base = type_base.copy()

if selected_rating != "All":
    year_base = year_base[
        year_base["rating"] == selected_rating
    ]

valid_years = (
    year_base["release_year"]
    .dropna()
    .astype(int)
)

if valid_years.empty:
    st.warning("No release-year information is available for this selection.")
    st.stop()

min_year = int(valid_years.min())
max_year = int(valid_years.max())


# =========================================================
# 8. FILTER 3 — DYNAMIC RELEASE YEAR
# =========================================================

# Keep the old range where possible, but clamp it
# to the years available for the selected type and rating.

if "year_filter" not in st.session_state:
    st.session_state.year_filter = (min_year, max_year)
else:
    old_start, old_end = st.session_state.year_filter

    new_start = max(min_year, min(int(old_start), max_year))
    new_end = max(min_year, min(int(old_end), max_year))

    if new_start > new_end:
        new_start, new_end = min_year, max_year

    st.session_state.year_filter = (new_start, new_end)

with f3:
    year_range = st.slider(
        "RELEASE YEAR",
        min_value=min_year,
        max_value=max_year,
        key="year_filter"
    )


# =========================================================
# 9. FILTER DATA FOR AVAILABLE COUNTRIES
# =========================================================

country_base = year_base[
    year_base["release_year"].between(
        year_range[0],
        year_range[1]
    )
].copy()

country_values = (
    country_base["country"]
    .fillna("Unknown")
    .astype(str)
    .str.split(", ")
    .explode()
    .str.strip()
)

available_countries = sorted(
    country_values[
        (country_values != "") &
        (country_values != "Unknown")
    ].unique().tolist()
)

country_choices = ["All Countries"] + available_countries

# Reset country if it is no longer available

if (
    "country_filter" not in st.session_state
    or st.session_state.country_filter not in country_choices
):
    st.session_state.country_filter = "All Countries"


# =========================================================
# 10. FILTER 4 — DYNAMIC COUNTRY
# =========================================================

with f4:
    selected_country = st.selectbox(
        "COUNTRY",
        country_choices,
        key="country_filter"
    )


# =========================================================
# 11. APPLY FINAL FILTERS
# =========================================================

filtered = country_base.copy()

if selected_country != "All Countries":
    filtered = filtered[
        filtered["country"].apply(
            lambda value: selected_country in
            str(value).split(", ")
        )
    ]


# =========================================================
# 12. FILTER RESULT INDICATOR
# =========================================================

st.markdown(
    f"""
    <div class="result-strip">
        SHOWING
        <span class="result-number">{len(filtered):,}</span>
        MATCHING TITLES
        &nbsp; | &nbsp;
        TYPE: {content_type.upper()}
        &nbsp; | &nbsp;
        RATING: {selected_rating.upper()}
        &nbsp; | &nbsp;
        COUNTRY: {selected_country.upper()}
        &nbsp; | &nbsp;
        YEARS: {year_range[0]}–{year_range[1]}
        &nbsp; | &nbsp;
        AVAILABLE COUNTRIES: {len(available_countries)}
    </div>
    """,
    unsafe_allow_html=True
)

if filtered.empty:
    st.warning(
        "No titles match your selected filters. "
        "Please change your selections."
    )
    st.stop()


# =========================================================
# 13. KPI CARDS
# =========================================================

total_titles = len(filtered)

movies = int(
    (filtered["type"] == "Movie").sum()
)

shows = int(
    (filtered["type"] == "TV Show").sum()
)

unique_countries = (
    filtered["country"]
    .str.split(", ")
    .explode()
    .replace("Unknown", pd.NA)
    .dropna()
    .nunique()
)

st.markdown(
    '<div class="section-title">CATALOGUE AT A GLANCE</div>',
    unsafe_allow_html=True
)

k1, k2, k3, k4 = st.columns(4, gap="small")

k1.metric("TOTAL TITLES", f"{total_titles:,}")
k2.metric("MOVIES", f"{movies:,}")
k3.metric("TV SHOWS", f"{shows:,}")
k4.metric("COUNTRIES REPRESENTED", f"{unique_countries:,}")


# =========================================================
# 14. CHART HELPERS
# =========================================================

RED = "#E50914"
GOLD = "#F5A623"
MUTED = "#A6A0A7"
GRID = "#302B32"


def section(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )


def chart_style(fig, height=155):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#F5F2F4",
            size=8
        ),
        margin=dict(l=7, r=7, t=7, b=7),
        legend=dict(
            orientation="h",
            y=-0.16,
            x=0,
            font=dict(size=8, color=MUTED)
        ),
        hoverlabel=dict(
            bgcolor="#29232C",
            font_color="white"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        tickfont=dict(size=8, color=MUTED)
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False,
        tickfont=dict(size=8, color=MUTED)
    )

    return fig


def split_column(data, column):

    values = (
        data[column]
        .fillna("Unknown")
        .astype(str)
        .str.split(", ")
        .explode()
        .str.strip()
    )

    return values[
        (values != "") &
        (values != "Unknown")
    ]


# =========================================================
# 15. PREPARE CHART DATA
# =========================================================

content_mix = (
    filtered["type"]
    .value_counts()
    .rename_axis("Type")
    .reset_index(name="Titles")
)

release_data = (
    filtered.groupby("release_year")
    .size()
    .reset_index(name="Titles")
    .sort_values("release_year")
)

genre_data = (
    split_column(filtered, "listed_in")
    .value_counts()
    .head(7)
    .rename_axis("Genre")
    .reset_index(name="Titles")
)

country_data = (
    split_column(filtered, "country")
    .value_counts()
    .rename_axis("Country")
    .reset_index(name="Titles")
)

rating_data = (
    filtered["rating"]
    .replace("Unknown", pd.NA)
    .dropna()
    .value_counts()
    .rename_axis("Rating")
    .reset_index(name="Titles")
    .sort_values("Titles")
)


# =========================================================
# 16. FIRST ROW — THREE CHARTS
# =========================================================

st.markdown("---")

c1, c2, c3 = st.columns(
    [1, 1.25, 1.15],
    gap="medium"
)

# CONTENT MIX

with c1:

    section("CONTENT MIX")

    fig = px.pie(
        content_mix,
        names="Type",
        values="Titles",
        hole=0.62,
        color="Type",
        color_discrete_map={
            "Movie": RED,
            "TV Show": GOLD
        }
    )

    fig.update_traces(
        textinfo="percent",
        textposition="inside",
        marker=dict(
            line=dict(color="#121218", width=3)
        )
    )

    fig = chart_style(fig, 155)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# RELEASE TRENDS

with c2:

    section("RELEASE TRENDS")

    fig = px.area(
        release_data,
        x="release_year",
        y="Titles"
    )

    fig.update_traces(
        line=dict(color=RED, width=2.5),
        fillcolor="rgba(229,9,20,0.20)"
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="Release year",
        yaxis_title="Titles"
    )

    fig = chart_style(fig, 155)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# TOP GENRES

with c3:

    section("TOP GENRES")

    fig = px.bar(
        genre_data.sort_values("Titles"),
        x="Titles",
        y="Genre",
        orientation="h",
        color="Titles",
        color_continuous_scale=["#65121B", RED]
    )

    fig.update_layout(
        coloraxis_showscale=False,
        showlegend=False,
        xaxis_title="Titles",
        yaxis_title=""
    )

    fig = chart_style(fig, 155)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )


# =========================================================
# 17. SECOND ROW — THREE CHARTS
# =========================================================

c4, c5, c6 = st.columns(
    [1.3, 1, 1.05],
    gap="medium"
)


# GLOBAL CONTENT MAP

with c4:

    section("GLOBAL CONTENT MAP")

    if not country_data.empty:

        fig = px.choropleth(
            country_data,
            locations="Country",
            locationmode="country names",
            color="Titles",
            hover_name="Country",
            color_continuous_scale=[
                "#351017",
                "#801722",
                RED,
                "#FF8990"
            ]
        )

        fig.update_geos(
            showframe=False,
            showcoastlines=True,
            coastlinecolor="#59535B",
            showland=True,
            landcolor="#24232A",
            showocean=True,
            oceancolor="#101015",
            bgcolor="rgba(0,0,0,0)",
            projection_type="natural earth"
        )

        fig.update_layout(
            coloraxis_colorbar=dict(
                title="Titles",
                thickness=7,
                len=0.65,
                tickfont=dict(size=7)
            )
        )

        fig = chart_style(fig, 165)

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    else:
        st.info("No country information available.")


# CONTENT RATINGS

with c5:

    section("CONTENT RATINGS")

    if not rating_data.empty:

        fig = px.bar(
            rating_data,
            x="Titles",
            y="Rating",
            orientation="h",
            color="Titles",
            color_continuous_scale=["#65121B", RED]
        )

        fig.update_layout(
            coloraxis_showscale=False,
            showlegend=False,
            xaxis_title="Titles",
            yaxis_title=""
        )

        fig = chart_style(fig, 165)

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
        )

    else:
        st.info("No rating data available.")


# DURATION PROFILE

with c6:

    section("DURATION PROFILE")

    if "duration_value" in filtered.columns:

        duration_data = filtered.copy()

        duration_data["duration_value"] = pd.to_numeric(
            duration_data["duration_value"],
            errors="coerce"
        )

        movie_data = duration_data[
            (duration_data["type"] == "Movie") &
            duration_data["duration_value"].notna()
        ]

        show_data = duration_data[
            (duration_data["type"] == "TV Show") &
            duration_data["duration_value"].notna()
        ]

        if not movie_data.empty:

            fig = px.histogram(
                movie_data,
                x="duration_value",
                nbins=18,
                color_discrete_sequence=[RED]
            )

            fig.update_layout(
                showlegend=False,
                xaxis_title="Minutes",
                yaxis_title="Movies"
            )

            fig = chart_style(fig, 105)

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:
            st.caption("No movie duration data.")

        a, b = st.columns(2, gap="small")

        a.metric(
            "AVG. MOVIE",
            f"{movie_data['duration_value'].mean():.1f} min"
            if not movie_data.empty else "N/A"
        )

        b.metric(
            "AVG. SEASONS",
            f"{show_data['duration_value'].mean():.2f}"
            if not show_data.empty else "N/A"
        )

    else:
        st.info("Duration data unavailable.")


# =========================================================
# 18. FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div style="
display:flex;
justify-content:space-between;
flex-wrap:wrap;
gap:5px;
font-size:9px;
color:#817A83;
padding-bottom:2px;">
<span>NETFLIX INSIGHTS | CONTENT INTELLIGENCE</span>
<span>Python · Pandas · Plotly · Streamlit</span>
<span>Catalogue metadata only — not viewing figures</span>
</div>
""", unsafe_allow_html=True)
