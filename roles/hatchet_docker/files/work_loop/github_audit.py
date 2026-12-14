"""GitHub API helpers for the Hatchet work-loop audit workflow."""

import json
import urllib.request

from hatchet_sdk import Context

GITHUB_API = "https://api.github.com/repos/"


def github_json(path: str) -> dict:
    """GET one public GitHub API path without credentials and return its parsed JSON."""
    request = urllib.request.Request(
        GITHUB_API + path,
        headers={"Accept": "application/vnd.github+json", "User-Agent": "hatchet-work-loop"},
    )
    with urllib.request.urlopen(request, timeout=30) as reply:
        return json.load(reply)


def review_outcome(owner: str, repo: str, number: str) -> str | None:
    """Return pass, fail, or None when the pull request has no PR Agent review check yet."""
    pull = github_json(f"{owner}/{repo}/pulls/{number}")
    runs = github_json(
        f"{owner}/{repo}/commits/{pull['head']['sha']}/check-runs?check_name=PR%20Agent%20-%20Review"
    ).get("check_runs", [])
    if not runs:
        return None
    latest = max(runs, key=lambda check: check.get("id", 0))
    conclusion = latest.get("conclusion")
    if conclusion in ("success", "neutral"):
        return "pass"
    if conclusion == "failure":
        return "fail"
    return None


def count_outcomes(pulls: list[tuple[str, str, str]], ctx: Context) -> tuple[int, int]:
    passed = reviewed = 0
    for owner, repo, number in pulls:
        try:
            outcome = review_outcome(owner, repo, number)
        except Exception as error:  # a GitHub error for one pull request counts as not reviewed
            ctx.log(f"warning: review check for {owner}/{repo} pull {number} failed: {type(error).__name__}")
            continue
        if outcome is None:
            continue
        reviewed += 1
        if outcome == "pass":
            passed += 1
    return passed, reviewed
