"""
Analyze scraped posts for feasibility and engagement.
"""
from textblob import TextBlob
from typing import List, Dict


def analyze_feasibility(post: Dict) -> float:
    """Score post feasibility (0-1)."""
    text = post["title"] + " " + post["selftext"]
    blob = TextBlob(text)
    # Keywords that indicate feasibility
    keywords = [
        "app", "tool", "script", "cli", "website", "bot", 
        "automate", "simple", "easy", "python", "javascript"
    ]
    score = 0.0
    for keyword in keywords:
        if keyword in text.lower():
            score += 0.1
    # Penalize overly complex requests
    if "ai model" in text.lower() or "machine learning" in text.lower():
        score -= 0.2
    return max(0.0, min(1.0, score))


def rank_posts(posts: List[Dict]) -> List[Dict]:
    """Rank posts by engagement and feasibility."""
    for post in posts:
        post["feasibility"] = analyze_feasibility(post)
        post["engagement"] = post["score"] + post["num_comments"]
        post["rank_score"] = post["feasibility"] * post["engagement"]
    return sorted(posts, key=lambda x: x["rank_score"], reverse=True)