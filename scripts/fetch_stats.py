"""Collects public profile numbers from the GitHub API into scripts/stats.json."""
import json
import os
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

LOGIN = "Aestheticsuraj234"
IST = timezone(timedelta(hours=5, minutes=30))


def query(q, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": q, "variables": variables}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": LOGIN})
    with urllib.request.urlopen(req, timeout=60) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]


CALENDAR = "contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}"


def days_of(calendar):
    return {d["date"]: d["contributionCount"] for w in calendar["weeks"] for d in w["contributionDays"]}


def streaks(days, today):
    """Current and longest runs. A day with nothing yet today does not break the streak."""
    best, run, start = (0, None, None), 0, None
    for d in sorted(x for x in days if x <= today):
        if days[d]:
            start = start or d
            run += 1
            if run > best[0]:
                best = (run, start, d)
        elif d != today:
            run, start = 0, None
    return dict(days=run, start=start), dict(days=best[0], start=best[1], end=best[2])


def main():
    u = query("query($l:String!){user(login:$l){createdAt followers{totalCount} contributionsCollection{%s}}}" % CALENDAR, l=LOGIN)
    last_year = u["contributionsCollection"]["contributionCalendar"]
    today = datetime.now(IST).date().isoformat()
    days = {}
    for year in range(int(u["createdAt"][:4]), date.fromisoformat(today).year + 1):
        c = query("query($l:String!,$a:DateTime!,$b:DateTime!){user(login:$l){contributionsCollection(from:$a,to:$b){%s}}}" % CALENDAR,
                  l=LOGIN, a=f"{year}-01-01T00:00:00Z", b=f"{year}-12-31T23:59:59Z")
        days.update(days_of(c["contributionsCollection"]["contributionCalendar"]))
    stars, langs, repos, cursor = 0, Counter(), 0, None
    while True:
        page = query("""query($l:String!,$c:String){user(login:$l){repositories(first:100,after:$c,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){
            totalCount pageInfo{hasNextPage endCursor} nodes{stargazerCount primaryLanguage{name}}}}}""", l=LOGIN, c=cursor)["repositories"]
        repos = page["totalCount"]
        for n in page["nodes"]:
            stars += n["stargazerCount"]
            if n["primaryLanguage"]:
                langs[n["primaryLanguage"]["name"]] += 1
        cursor = page["pageInfo"]["endCursor"]
        if not page["pageInfo"]["hasNextPage"]:
            break
    current, longest = streaks(days, today)
    out = dict(current=current, longest=longest, stars=stars, repos=repos, followers=u["followers"]["totalCount"],
               year=last_year["totalContributions"],
               weeks=[[w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"])] for w in last_year["weeks"]],
               languages=langs.most_common())
    (Path(__file__).parent / "stats.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
