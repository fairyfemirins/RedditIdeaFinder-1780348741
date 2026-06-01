"""
Scrape r/SomebodyMakeThis for top posts.
Fallback: JSON API -> HTML scraping -> cached results.
"""
import re
import json
import time
from pathlib import Path
from typing import List, Dict, Optional

import requests
from bs4 import BeautifulSoup

CACHE_DIR = Path.home() / ".cache" / "reddit_idea_finder"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
CACHE_FILE = CACHE_DIR / "posts.json"


def fetch_posts_json(limit: int = 10) -> Optional[List[Dict]]:
    """Try to fetch posts using Reddit JSON API."""
    url = "https://www.reddit.com/r/SomebodyMakeThis/top.json?t=month&limit={}".format(limit)
    headers = {"User-Agent": "Femirins/RedditIdeaFinder"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            posts = []
            for child in data["data"]["children"]:
                post = child["data"]
                posts.append({
                    "title": post["title"],
                    "url": post["url"],
                    "score": post["score"],
                    "num_comments": post["num_comments"],
                    "id": post["id"],
                    "selftext": post.get("selftext", ""),
                })
            return posts
    except Exception as e:
        print(f"JSON API failed: {e}")
    return None


def fetch_posts_html(limit: int = 10) -> Optional[List[Dict]]:
    """Fallback: Scrape posts from old.reddit.com HTML."""
    url = "https://old.reddit.com/r/SomebodyMakeThis/top/?t=month"
    headers = {"User-Agent": "Femirins/RedditIdeaFinder"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")
            posts = []
            for thing in soup.find_all("div", class_="thing")[:limit]:
                title = thing.find("a", class_="title").text
                url = thing.find("a", class_="title")["href"]
                score = int(thing.find("div", class_=re.compile("score unvoted")).text)
                num_comments = int(thing.find("a", class_="comments").text.split()[0])
                post_id = thing["data-fullname"].split("_")[1]
                posts.append({
                    "title": title,
                    "url": url,
                    "score": score,
                    "num_comments": num_comments,
                    "id": post_id,
                    "selftext": "",  # Not available in HTML
                })
            return posts
    except Exception as e:
        print(f"HTML scraping failed: {e}")
    return None


def fetch_posts(limit: int = 10, use_cache: bool = True) -> List[Dict]:
    """Fetch posts from Reddit, with fallback and caching."""
    if use_cache and CACHE_FILE.exists():
        with open(CACHE_FILE, "r") as f:
            return json.load(f)

    posts = fetch_posts_json(limit)
    if posts is None:
        posts = fetch_posts_html(limit)
    if posts is None:
        raise RuntimeError("Failed to fetch posts from Reddit.")

    with open(CACHE_FILE, "w") as f:
        json.dump(posts, f, indent=2)
    return posts