from datetime import datetime
from core.config.db import get_database

def save_videos(videos, keyword: str, region: str):
    if not videos:
        return 0

    db = get_database()
    col = db["youtube_trending"]

    docs = []
    for v in videos:
        docs.append({
            "keyword": keyword,
            "region": region,
            "title": v.title,
            "channel": v.channel,
            "views": v.views,
            "score": v.score,
            "link": v.link,
            "published_at": v.published_at,
            "created_at": datetime.utcnow()
        })

    result = col.insert_many(docs)
    return len(result.inserted_ids)
