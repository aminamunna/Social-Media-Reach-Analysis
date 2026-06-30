# INTERN ID - CITS4494
# 📊 Social Media Reach Analysis

An interactive **Streamlit dashboard** for analyzing social media reach, engagement, and growth metrics across multiple platforms (Instagram, Twitter/X, Facebook, LinkedIn, TikTok, YouTube).

This project uses realistic **mock/sample data** (no API keys or accounts required) so it runs fully offline — making it easy to demo, extend, or swap in your own real data later.

## Features

- KPI summary cards: total reach, impressions, engagements, average engagement rate, follower growth
- Reach trend over time, broken down by platform
- Platform comparison: reach and engagement rate
- Content type and campaign performance breakdowns
- Top performing posts table
- Sidebar filters: date range, platform, campaign, content type
- Download filtered data as CSV

## Project Structure

```
social-media-reach-analysis/
├── app.py                   # Streamlit dashboard app
├── data/
│   ├── generate_data.py     # Mock data generator
│   └── social_media_data.csv  # Generated dataset
├── .streamlit/
│   └── config.toml          # Dashboard theme
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/social-media-reach-analysis.git
cd social-media-reach-analysis
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. (Optional) Regenerate the mock dataset

A dataset is already included, but you can regenerate it with a different random sample:

```bash
python data/generate_data.py
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Using Your Own Data

To plug in real data, replace `data/social_media_data.csv` with your own file using the same columns:

| Column | Description |
|---|---|
| post_id | Unique post identifier |
| date | Post date (YYYY-MM-DD) |
| platform | Social platform name |
| content_type | Image, Video, Carousel, etc. |
| campaign | Campaign name |
| reach | Unique accounts reached |
| impressions | Total views |
| likes, comments, shares | Engagement breakdown |
| engagements | Total engagement count |
| engagement_rate | Engagement rate (%) |
| click_throughs | Link clicks |
| follower_growth | Net follower change attributed to the post |

## Tech Stack

- [Streamlit](https://streamlit.io/) – dashboard framework
- [Plotly](https://plotly.com/python/) – interactive charts
- [Pandas](https://pandas.pydata.org/) / [NumPy](https://numpy.org/) – data handling and mock data generation

## License

MIT
