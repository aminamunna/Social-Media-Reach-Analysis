import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

PLATFORMS = ["Instagram", "Twitter/X", "Facebook", "LinkedIn", "TikTok", "YouTube"]
CONTENT_TYPES = ["Image", "Video", "Carousel", "Text", "Reel/Short", "Story"]
CAMPAIGNS = [
    "Brand Awareness Q1",
    "Product Launch",
    "Holiday Campaign",
    "Influencer Collab",
    "User Generated Content",
    "Always On",
]

PLATFORM_REACH_SCALE = {
    "Instagram": (3000, 45000),
    "Twitter/X": (1500, 25000),
    "Facebook": (2000, 30000),
    "LinkedIn": (800, 12000),
    "TikTok": (5000, 120000),
    "YouTube": (4000, 80000),
}

PLATFORM_ENGAGEMENT_RATE = {
    "Instagram": (0.02, 0.08),
    "Twitter/X": (0.01, 0.05),
    "Facebook": (0.01, 0.04),
    "LinkedIn": (0.02, 0.06),
    "TikTok": (0.04, 0.15),
    "YouTube": (0.02, 0.07),
}


def generate_rows(n_days: int = 180, posts_per_day_range=(2, 6)) -> pd.DataFrame:
    start_date = datetime.today() - timedelta(days=n_days)
    rows = []
    post_id = 1

    for day_offset in range(n_days):
        date = start_date + timedelta(days=day_offset)
        n_posts = random.randint(*posts_per_day_range)

        for _ in range(n_posts):
            platform = random.choice(PLATFORMS)
            content_type = random.choice(CONTENT_TYPES)
            campaign = random.choice(CAMPAIGNS)

            low, high = PLATFORM_REACH_SCALE[platform]
            reach = int(np.random.uniform(low, high))
            impressions = int(reach * np.random.uniform(1.1, 1.8))

            eng_low, eng_high = PLATFORM_ENGAGEMENT_RATE[platform]
            engagement_rate = np.random.uniform(eng_low, eng_high)
            engagements = int(reach * engagement_rate)

            likes = int(engagements * np.random.uniform(0.55, 0.75))
            comments = int(engagements * np.random.uniform(0.05, 0.15))
            shares = max(engagements - likes - comments, 0)

            follower_growth = int(np.random.normal(loc=reach * 0.002, scale=5))
            click_throughs = int(impressions * np.random.uniform(0.005, 0.03))

            rows.append(
                {
                    "post_id": post_id,
                    "date": date.strftime("%Y-%m-%d"),
                    "platform": platform,
                    "content_type": content_type,
                    "campaign": campaign,
                    "reach": reach,
                    "impressions": impressions,
                    "likes": likes,
                    "comments": comments,
                    "shares": shares,
                    "engagements": engagements,
                    "engagement_rate": round(engagement_rate * 100, 2),
                    "click_throughs": click_throughs,
                    "follower_growth": follower_growth,
                }
            )
            post_id += 1

    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = generate_rows()
    out_path = "data/social_media_data.csv"
    df.to_csv(out_path, index=False)
    print(f"Generated {len(df)} rows -> {out_path}")
