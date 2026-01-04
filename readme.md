> [!NOTE]
> This was a project stored and developed locally on my computer that I only recently uploaded to Github.

# Reasonably Simple Syndication
This is a lightweight RSS feed parser written in Python. Two files are included.
- `rssGenerator.py` allows one to enter a set of links to RSS feeds, and will automatically generate a `sites.json` file for use with `rssServer.py`
- `rssServer.py` handles retreving updates from RSS feeds specified in the `sites.json` file on click, and displays them as Windows toasts.