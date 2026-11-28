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
            width="stretch",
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
                width="stretch",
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
