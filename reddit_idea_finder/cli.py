"""
CLI interface for RedditIdeaFinder.
"""
import json
from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.table import Table

from .scraper import fetch_posts
from .analyzer import rank_posts

console = Console()


def display_posts(posts: list, limit: int = 5) -> None:
    """Display top posts in a rich table."""
    table = Table(title="Top r/SomebodyMakeThis Project Ideas")
    table.add_column("Rank", style="cyan")
    table.add_column("Title", style="magenta")
    table.add_column("Feasibility", style="green")
    table.add_column("Engagement", style="blue")
    table.add_column("URL", style="yellow")

    for i, post in enumerate(posts[:limit], 1):
        table.add_row(
            str(i),
            post["title"],
            f"{post['feasibility']:.1f}",
            str(post["engagement"]),
            post["url"],
        )
    console.print(table)


def save_results(posts: list, output_path: Optional[str] = None) -> None:
    """Save results to JSON file."""
    if output_path is None:
        output_path = "reddit_ideas.json"
    with open(output_path, "w") as f:
        json.dump(posts, f, indent=2)
    console.print(f"Results saved to [bold]{output_path}[/bold]")


def main():
    """Main CLI entry point."""
    console.print("[bold cyan]RedditIdeaFinder[/bold cyan] - Find high-potential project ideas from r/SomebodyMakeThis")
    posts = fetch_posts(limit=20)
    ranked_posts = rank_posts(posts)
    display_posts(ranked_posts)
    save_results(ranked_posts)


if __name__ == "__main__":
    main()