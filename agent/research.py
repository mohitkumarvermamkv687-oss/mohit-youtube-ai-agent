
import os
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from googleapiclient.discovery import build

API_KEY = os.getenv("YOUTUBE_API_KEY")

KEYWORDS = [
    "Hindi devotional",
    "Hindi bhajan",
    "spiritual videos"
]

def research_youtube():
    if not API_KEY:
        raise ValueError("YOUTUBE_API_KEY is not configured")

    youtube = build(
        "youtube",
        "v3",
        developerKey=API_KEY
    )

    published_after = (
        datetime.now(timezone.utc) - timedelta(days=7)
    ).isoformat()

    results = []

    for keyword in KEYWORDS:
        response = youtube.search().list(
            part="snippet",
            q=keyword,
            type="video",
            order="viewCount",
            publishedAfter=published_after,
            maxResults=10,
            regionCode="IN",
            relevanceLanguage="hi"
        ).execute()

        video_ids = [
            item["id"]["videoId"]
            for item in response.get("items", [])
        ]

        if not video_ids:
            continue

        details = youtube.videos().list(
            part="snippet,statistics,contentDetails",
            id=",".join(video_ids)
        ).execute()

        for video in details.get("items", []):
            results.append({
                "title": video["snippet"]["title"],
                "channel": video["snippet"]["channelTitle"],
                "video_id": video["id"],
                "views": int(
                    video["statistics"].get("viewCount", 0)
                ),
                "duration": video["contentDetails"]["duration"],
                "published": video["snippet"]["publishedAt"],
                "url": "https://youtube.com/watch?v=" + video["id"]
            })

    results.sort(
        key=lambda item: item["views"],
        reverse=True
    )

    Path("output").mkdir(exist_ok=True)

    with open(
        "output/trending_videos.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("Research completed!")
    print("Videos found:", len(results))

    for video in results[:10]:
        print(video["views"], video["title"])

if __name__ == "__main__":
    research_youtube()
