"""Rewrite the open-source contributions list in README.md from the GitHub search API.

Lists pull requests by USER in repositories owned by someone else (merged and open; closed
unmerged PRs are left out), newest first. Run by .github/workflows/update-readme.yml.
"""

import json
import os
import re
import sys
import urllib.parse
import urllib.request

USER = os.environ.get("GH_USER", "Yershat")
README = "README.md"
START, END = "<!-- CONTRIBUTIONS:START -->", "<!-- CONTRIBUTIONS:END -->"
MAX_ITEMS = 10


def search(query: str) -> list[dict]:
    url = "https://api.github.com/search/issues?per_page=100&sort=created&order=desc&q=" + urllib.parse.quote(query)
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-readme-updater"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        return json.load(response)["items"]


def render(items: list[dict]) -> str:
    rows = []
    for pr in items:
        repo = pr["repository_url"].split("/repos/", 1)[1]
        if repo.split("/")[0].lower() == USER.lower():
            continue  # own repositories are not contributions
        merged = (pr.get("pull_request") or {}).get("merged_at")
        if pr["state"] == "closed" and not merged:
            continue
        status = "✅ merged" if merged else "🟡 open"
        date = (merged or pr["created_at"])[:10]
        title = pr["title"].replace("|", "\\|").strip()
        rows.append(f"| {status} | [{repo}](https://github.com/{repo}) | [{title}]({pr['html_url']}) | {date} |")
    rows = rows[:MAX_ITEMS]
    if not rows:
        return "_No pull requests yet._"
    return "\n".join(["| status | repository | pull request | date |", "|---|---|---|---|", *rows])


def main() -> int:
    if len(sys.argv) > 1:  # offline test: a saved search response
        items = json.load(open(sys.argv[1]))["items"]
    else:
        items = search(f"author:{USER} type:pr -user:{USER}")
    readme = open(README, encoding="utf-8").read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(readme):
        print("markers not found in README.md", file=sys.stderr)
        return 1
    updated = pattern.sub(lambda _: f"{START}\n{render(items)}\n{END}", readme)
    if updated != readme:
        open(README, "w", encoding="utf-8").write(updated)
        print("README.md updated")
    else:
        print("no change")
    return 0


if __name__ == "__main__":
    sys.exit(main())
