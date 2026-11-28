
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

DATA_PATHS = [
    PROJECT_DIR / "analysis_outputs" / "netflix_final.csv",
    PROJECT_DIR / "dashboard" / "analysis_outputs" / "netflix_final.csv",
    Path(r"C:\Users\nagaa\Downloads\archive (1)\analysis_outputs\netflix_final.csv"),
    Path(r"C:\Users\nagaa\Downloads\archive (1)\netflix_final.csv"),
]


# --------------------------------------------------
# THEME
# --------------------------------------------------

RED = "#E50914"
DARK = "#101014"
CARD = "#1B1B23"
TEXT = "#F5F5F7"
MUTED = "#A6A6B0"
GRID = "#35353E"

CHART_TEMPLATE = "plotly_dark"


def apply_chart_style(fig, height=340):
    """Apply consistent styling to Plotly charts."""

    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            color=TEXT,
            size=12
        ),
        margin=dict(l=20, r=20, t=35, b=25),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=TEXT)
        ),
        hoverlabel=dict(
            bgcolor="#252530",
            font_color="white"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor=GRID
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False
    )

    return fig


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    """Load the cleaned Netflix dataset."""

    csv_path = next(
        (path for path in DATA_PATHS if path.exists()),
        None
    )

    if csv_path is None:
        checked_paths = "\n".join(str(path) for path in DATA_PATHS)

        raise FileNotFoundError(
            "Could not find netflix_final.csv.\n\n"
            "Please check these locations:\n" + checked_paths
        )

    df = pd.read_csv(csv_path)

    # Standardise column names
    df.columns = df.columns.str.strip()

    # Clean text columns
    text_columns = df.select_dtypes(include="object").columns

    for column in text_columns:
        df[column] = df[column].fillna("Unknown").astype(str).str.strip()

    # Numeric columns
    for column in ["release_year", "duration_value",
                   "genre_count", "country_count"]:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Date column
    if "date_added" in df.columns:
        df["date_added"] = pd.to_datetime(
            df["date_added"], errors="coerce"
        )

    # Derive year added if not present
    if "year_added" not in df.columns and "date_added" in df.columns:
        df["year_added"] = df["date_added"].dt.year

    # Derive month name if not present
    if "month_name" not in df.columns and "date_added" in df.columns:
        df["month_name"] = df["date_added"].dt.month_name()

    return df


# --------------------------------------------------
# FILTERED DATA
# --------------------------------------------------

def get_filtered_data(
    df,
    content_type=None,
    year_range=None,
    rating=None
):
    filtered = df.copy()

    if content_type and content_type != "All":
        filtered = filtered[
            filtered["type"] == content_type
        ]

    if year_range and "release_year" in filtered.columns:
        filtered = filtered[
            filtered["release_year"].between(
                year_range[0], year_range[1]
            )
        ]

    if rating and rating != "All":
        filtered = filtered[
            filtered["rating"] == rating
        ]

    return filtered


# --------------------------------------------------
# KPI HELPERS
# --------------------------------------------------

def show_kpi(label, value, help_text=None):
    st.metric(
        label=label,
        value=value,
        help=help_text
    )


def format_number(number):
    return f"{number:,.0f}"


# --------------------------------------------------
# MULTI-VALUE DATA HELPERS
# --------------------------------------------------

def explode_column(df, column):
    """Split comma-separated values into individual rows."""

    if column not in df.columns:
        return pd.DataFrame(columns=[column])

    result = df[[column]].copy()

    result[column] = result[column].fillna("Unknown").astype(str)

    result[column] = result[column].str.split(", ")

    result = result.explode(column)

    result[column] = result[column].str.strip()

    result = result[
        (result[column] != "") &
        (result[column] != "Unknown")
    ]

    return result


def get_top_values(df, column, limit=10):
    values = explode_column(df, column)

    if values.empty:
        return pd.DataFrame(columns=[column, "Titles"])

    counts = (
        values[column]
        .value_counts()
        .head(limit)
        .rename_axis(column)
        .reset_index(name="Titles")
    )

    return counts


# --------------------------------------------------
# CHART HELPERS
# --------------------------------------------------

def make_bar_chart(
    data,
    x,
    y,
    title=None,
    color=RED,
    horizontal=False,
    height=340
):
    if horizontal:
        fig = px.bar(
            data,
            x=y,
            y=x,
            orientation="h",
            title=title,
            color_discrete_sequence=[color]
        )
        fig.update_yaxes(autorange="reversed")
    else:
        fig = px.bar(
            data,
            x=x,
            y=y,
            title=title,
            color_discrete_sequence=[color]
        )

    return apply_chart_style(fig, height)


def make_donut_chart(data, names, values, height=340):
    fig = px.pie(
        data,
        names=names,
        values=values,
        hole=0.62,
        color_discrete_sequence=[
            RED, "#F5A623", "#8B5CF6",
            "#3498DB", "#2ECC71", "#E67E22"
        ]
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent",
        marker=dict(line=dict(color=DARK, width=3))
    )

    return apply_chart_style(fig, height)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

def page_header(title, subtitle):
    st.markdown(
        f"""
        <div style="margin-bottom:20px;">
            <h1 style="
                font-size:29px;
                font-weight:800;
                color:#FFFFFF;
                margin-bottom:5px;
            ">{title}</h1>

            <p style="
                font-size:14px;
                color:#A6A6B0;
                margin-top:0;
            ">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def section_title(title):
    st.markdown(
        f"""
        <div style="
            font-size:19px;
            font-weight:700;
            color:#FFFFFF;
            margin-top:16px;
            margin-bottom:10px;
        ">{title}</div>
        """,
        unsafe_allow_html=True
    )
