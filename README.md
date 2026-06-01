# RedditIdeaFinder

**Find high-potential project ideas from r/SomebodyMakeThis.**

## Overview
RedditIdeaFinder is a CLI tool that scrapes r/SomebodyMakeThis, analyzes posts for feasibility and engagement, and suggests the best project ideas for autonomous development.

## Features
- Scrapes top posts from r/SomebodyMakeThis (JSON API + HTML fallback)
- Analyzes posts for feasibility using NLP
- Ranks ideas by engagement (upvotes + comments) and feasibility
- Outputs results in a rich CLI table
- Saves results to JSON for further processing

## Technical Architecture
```
┌───────────────────────────────────────────────────────┐
│                 RedditIdeaFinder                    │
├───────────────────┬───────────────────┬─────────────┤
│     Scraper      │     Analyzer     │     CLI     │
├─────────┬─────────┼─────────┬─────────┼─────────┬───┤
│ JSON API│ HTML    │ NLP     │ Ranking │ Rich   │   │
│         │ Scraping│         │         │ Table  │   │
└─────────┴─────────┴─────────┴─────────┴─────────┴───┘
```

## Installation
```bash
pip install -e .
```

## Usage
```bash
reddit-idea-finder
```

## Output
- **CLI Table:** Top 5 project ideas with feasibility and engagement scores
- **JSON File:** Full results saved to `reddit_ideas.json`

## Limitations
- Reddit may block scraping (fallback to cached results)
- Feasibility scoring is heuristic-based

## License
MIT