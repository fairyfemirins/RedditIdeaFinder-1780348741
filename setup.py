from setuptools import setup, find_packages

setup(
    name="RedditIdeaFinder",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "beautifulsoup4>=4.12.0",
        "requests>=2.31.0",
        "textblob>=0.17.0",
        "rich>=13.0.0",
    ],
    entry_points={
        "console_scripts": [
            "reddit-idea-finder=reddit_idea_finder.cli:main",
        ],
    },
)