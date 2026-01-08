from __future__ import annotations

from datetime import datetime, timezone, timedelta
from typing import List, Dict, Any, Optional
import requests

from core.models import Video

SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
VIDEOS_URL = "https://www.googleapis.com/youtube/v3/videos"

def _parse_rfc3339(dt_str: str) -> datetime:
    return datetime.fromisoformat(dt_str.replace("Z", "+00:00"))


def _safe_int(x: Any, default: int = 0) -> int:
    try:
        return int(x)
    except Exception:
        return default
    
def search_trending_by_keyword(
    api_key: str,
    keyword: str,
    region_code: str = "VN",
    limit: int = 10,
    days: int = 7,
    timeout_sec: int = 15,
) -> List[Video]:
    if not api_key:
        raise ValueError("Thiếu API key (api_key).")
    
    kw = (keyword or "").strip()
    if not kw:
        return []
    
    limit = max(1, min(int(limit), 500))
    region = (region_code or "VN").strip().upper()

    published_after = (datetime.now(timezone.utc) - timedelta(days=int(days))).isoformat()

    videos: List[Video] = []
    page_token: Optional[str] = None

    seen_ids = set()

    while len(videos) < limit:
        batch_size = min(50, limit - len(videos))


        params_a = {
            "part": "snippet",
            "q": kw,
            "type": "video",
            "order": "date",               # ưu tiên mới đăng trước
            "regionCode": region,
            "maxResults": batch_size,
            "publishedAfter": published_after,
            "pageToken": page_token,
            "key": api_key,
        }   

        ra = requests.get(SEARCH_URL, params=params_a, timeout=timeout_sec)
        if ra.status_code != 200:
            raise RuntimeError(f"search.list lỗi {ra.status_code}: {ra.text}")
    
        data = ra.json()
        items = data.get("items", [])
        page_token = data.get("nextPageToken")

        if not items:
            break

        video_ids = [
            it["id"]["videoId"]
            for it in items
            if it.get("id", {}).get("videoId")
        ]

        if not video_ids:
            break
    
        params_b = {
            "part": "snippet,statistics",
            "id": ",".join(video_ids),
            "key": api_key,
        }

        rb = requests.get(VIDEOS_URL, params=params_b, timeout=timeout_sec)
        if rb.status_code != 200:
            raise RuntimeError(f"videos.list lỗi {rb.status_code}: {rb.text}")
        
        now = datetime.now(timezone.utc)

        for it in rb.json().get("items", []):
            video_id = it.get("id")
            if not video_id or video_id in seen_ids:
                continue
            seen_ids.add(video_id)

            snippet = it.get("snippet", {})
            stats = it.get("statistics", {})

            published_at_str = snippet.get("publishedAt", "")
            try:
                published_at = _parse_rfc3339(published_at_str)
            except Exception:
                published_at = datetime(1970, 1, 1, tzinfo=timezone.utc)

            views = _safe_int(stats.get("viewCount"))
            age_hours = max(1, (now - published_at).total_seconds() / 3600)
            score = views / age_hours

            videos.append(
                Video(
                    title=snippet.get("title", ""),
                    channel=snippet.get("channelTitle", ""),
                    views=views,
                    published_at=published_at_str,
                    score=score,
                    link = f"https://www.youtube.com/watch?v={video_id}",
                )
            )

        if not page_token:
            break

    videos.sort(key=lambda v: (v.views, v.score), reverse=True)
    return videos[:limit]

def search_with_fallback_days(
    api_key: str,
    keyword: str,
    region_code: str,
    limit: int,
    days_list=(7, 14, 30, 60),
    min_ratio: float = 0.8,
) -> List[Video]:

    last_result: List[Video] = []

    for days in days_list:
        videos = search_trending_by_keyword(
            api_key=api_key,
            keyword=keyword,
            region_code=region_code,
            limit=limit,
            days=days,
        )

        last_result = videos

        if len(videos) >= int(limit * min_ratio):
            break

    return last_result
