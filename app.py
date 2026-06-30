import os
import subprocess

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = "data/social_media_data.csv"

st.set_page_config(
    page_title="Social Media Reach Analysis",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        subprocess.run(["python", "data/generate_data.py"], check=True)
    df = pd.read_csv(path, parse_dates=["date"])
    return df


df = load_data(DATA_PATH)

# Sidebar filters

st.sidebar.title("Filters")

min_date, max_date = df["date"].min(), df["date"].max()
date_range = st.sidebar.date_input(
    "Date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

platforms = st.sidebar.multiselect(
    "Platform", options=sorted(df["platform"].unique()), default=sorted(df["platform"].unique())
)
campaigns = st.sidebar.multiselect(
    "Campaign", options=sorted(df["campaign"].unique()), default=sorted(df["campaign"].unique())
)
content_types = st.sidebar.multiselect(
    "Content type",
    options=sorted(df["content_type"].unique()),
    default=sorted(df["content_type"].unique()),
)

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

mask = (
    (df["date"] >= pd.Timestamp(start_date))
    & (df["date"] <= pd.Timestamp(end_date))
    & (df["platform"].isin(platforms))
    & (df["campaign"].isin(campaigns))
    & (df["content_type"].isin(content_types))
)
filtered = df.loc[mask]

st.sidebar.markdown("---")
st.sidebar.caption(f"{len(filtered):,} posts match current filters")


# Header & KPIs

st.title("Social Media Reach Analysis")
st.caption("Mock-data dashboard for exploring reach, engagement, and growth across platforms.")

if filtered.empty:
    st.warning("No data matches the selected filters. Try widening your selection.")
    st.stop()

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Reach", f"{filtered['reach'].sum():,.0f}")
col2.metric("Total Impressions", f"{filtered['impressions'].sum():,.0f}")
col3.metric("Total Engagements", f"{filtered['engagements'].sum():,.0f}")
col4.metric("Avg. Engagement Rate", f"{filtered['engagement_rate'].mean():.2f}%")
col5.metric("Follower Growth", f"{filtered['follower_growth'].sum():,.0f}")

st.markdown("---")


# Reach over time

st.subheader("Reach Over Time")
daily = filtered.groupby(["date", "platform"], as_index=False)["reach"].sum()
fig_time = px.line(
    daily, x="date", y="reach", color="platform", markers=False,
    labels={"reach": "Reach", "date": "Date", "platform": "Platform"},
)
st.plotly_chart(fig_time, use_container_width=True)


# Platform comparison

left, right = st.columns(2)

with left:
    st.subheader("Reach by Platform")
    by_platform = filtered.groupby("platform", as_index=False)["reach"].sum().sort_values(
        "reach", ascending=False
    )
    fig_platform = px.bar(
        by_platform, x="platform", y="reach", color="platform",
        labels={"reach": "Total Reach", "platform": "Platform"},
    )
    fig_platform.update_layout(showlegend=False)
    st.plotly_chart(fig_platform, use_container_width=True)

with right:
    st.subheader("Engagement Rate by Platform")
    eng_platform = filtered.groupby("platform", as_index=False)["engagement_rate"].mean().sort_values(
        "engagement_rate", ascending=False
    )
    fig_eng = px.bar(
        eng_platform, x="platform", y="engagement_rate", color="platform",
        labels={"engagement_rate": "Avg. Engagement Rate (%)", "platform": "Platform"},
    )
    fig_eng.update_layout(showlegend=False)
    st.plotly_chart(fig_eng, use_container_width=True)


# Content type & campaign breakdown
left2, right2 = st.columns(2)

with left2:
    st.subheader("Reach by Content Type")
    by_content = filtered.groupby("content_type", as_index=False)["reach"].sum()
    fig_content = px.pie(by_content, names="content_type", values="reach", hole=0.4)
    st.plotly_chart(fig_content, use_container_width=True)

with right2:
    st.subheader("Engagements by Campaign")
    by_campaign = filtered.groupby("campaign", as_index=False)["engagements"].sum().sort_values(
        "engagements", ascending=False
    )
    fig_campaign = px.bar(
        by_campaign, x="engagements", y="campaign", orientation="h",
        labels={"engagements": "Total Engagements", "campaign": "Campaign"},
    )
    st.plotly_chart(fig_campaign, use_container_width=True)

# Top posts table
st.subheader("Top Performing Posts (by Reach)")
top_posts = filtered.sort_values("reach", ascending=False).head(15)[
    ["date", "platform", "content_type", "campaign", "reach", "engagements", "engagement_rate"]
]
st.dataframe(top_posts, use_container_width=True, hide_index=True)

# Raw data (optional expander)
with st.expander("View filtered raw data"):
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.download_button(
        "Download filtered data as CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_social_media_data.csv",
        mime="text/csv",
    )
