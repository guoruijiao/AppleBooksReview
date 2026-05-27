from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
TABLES_DIR = ROOT / "reports" / "tables"
FIGURES_DIR = ROOT / "reports" / "figures"


st.set_page_config(page_title="Apple Books Review Analysis", layout="wide")


def read_table(filename: str) -> pd.DataFrame:
    path = TABLES_DIR / filename
    return pd.read_csv(path) if path.exists() else pd.DataFrame()


def show_table_or_placeholder(title: str, df: pd.DataFrame, message: str) -> None:
    st.subheader(title)
    if df.empty:
        st.info(message)
    else:
        st.dataframe(df, use_container_width=True)


st.title("Apple Books Review Analysis")
st.caption("Public-data portfolio dashboard for App Store reviews and Reddit discussion.")

snapshot = read_table("eda_dataset_snapshot.csv")
rating_distribution = read_table("app_store_rating_distribution.csv")
topic_summary = read_table("nlp_topic_summary.csv")
recommendations = read_table("product_recommendations_prioritized.csv")
model_metrics = read_table("modeling_low_rating_metrics.csv")

if snapshot.empty:
    st.info("Run notebooks 01 through 06 to populate dashboard tables and figures.")
else:
    cols = st.columns(len(snapshot))
    for col, (_, row) in zip(cols, snapshot.iterrows()):
        col.metric(row["dataset"], f"{int(row['rows']):,}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Rating Distribution")
    figure_path = FIGURES_DIR / "app_store_rating_distribution.png"
    if figure_path.exists():
        st.image(str(figure_path), use_container_width=True)
    elif not rating_distribution.empty:
        st.bar_chart(rating_distribution.set_index("rating")["reviews"])
    else:
        st.info("Rating outputs are not available yet.")

with right:
    st.subheader("Review Volume")
    figure_path = FIGURES_DIR / "app_store_review_volume_over_time.png"
    if figure_path.exists():
        st.image(str(figure_path), use_container_width=True)
    else:
        st.info("Review volume chart is not available yet.")

st.divider()

show_table_or_placeholder(
    "Top Topic Summary",
    topic_summary.head(10),
    "Topic outputs are not available yet. Run notebook 04.",
)

show_table_or_placeholder(
    "Model Metrics",
    model_metrics,
    "Modeling outputs are not available yet. Run notebook 05.",
)

show_table_or_placeholder(
    "Prioritized Recommendations",
    recommendations,
    "Recommendation outputs are not available yet. Run notebook 06.",
)

st.divider()
st.caption(
    "This dashboard uses public data only and should not be interpreted as Apple-internal analysis."
)
