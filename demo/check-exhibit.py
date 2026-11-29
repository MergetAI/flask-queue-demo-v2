"""Verify the live public exhibit and optionally compare an earlier observation."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
from urllib.request import Request, urlopen

ORIGINAL = "MergetAI/flask-queue-demo"
EXHIBITS = {ORIGINAL, "MergetAI/flask-queue-demo-v2"}


def github(repo, path):
    req = Request("https://api.github.com/repos/" + repo + path, headers={"Accept": "application/vnd.github+json",
                                       "User-Agent": "merget-public-demo-integrity"})
    with urlopen(req, timeout=20) as resp:
        return json.load(resp)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workload", type=Path)
    parser.add_argument("new_receipt", type=Path)
    parser.add_argument("--after-day", type=Path)
    args = parser.parse_args()
    workload = json.loads(args.workload.read_text())
    repo = workload.get("public_repo", ORIGINAL)
    if repo not in EXHIBITS:
        raise SystemExit("Unknown public exhibit.")
    prs = github(repo, "/pulls?state=open&per_page=100&sort=created&direction=asc")
    expected = [(p.get("public_number", p["id"]), p["branch"], p["head"]) for p in workload["pull_requests"]]
    observed = [(p["number"], p["head"]["ref"], p["head"]["sha"]) for p in prs]
    if len(observed) != 20 or expected != observed or any(p["base"]["ref"] != "main" for p in prs):
        raise SystemExit("Public PRs differ from the frozen workload.")
    target = github(repo, "/git/ref/heads/main")["object"]["sha"]
    if target != workload["target"]:
        raise SystemExit("Public target differs from frozen target.")
    now = datetime.now(timezone.utc)
    receipt = {"repository": repo, "observed_at": now.isoformat(), "target": target, "heads": dict((str(n), h) for n, _, h in observed)}
    if args.after_day:
        first = json.loads(args.after_day.read_text())
        if (now - datetime.fromisoformat(first["observed_at"])).total_seconds() < 86400:
            raise SystemExit("The 24-hour observation window has not elapsed.")
        if first.get("repository", ORIGINAL) != repo or first["heads"] != receipt["heads"] or first["target"] != target:
            raise SystemExit("Exhibit changed during the observation window.")
    with args.new_receipt.open("x") as out:
        json.dump(receipt, out, indent=2)
        out.write("\n")
    print(f"Verified exactly 20 open public PRs and main at {target}, {receipt['observed_at']}.")
