import os, sys, time, argparse, requests, csv, webbrowser
from tabulate import tabulate
from dotenv import load_dotenv

load_dotenv()

GITHUB_API = "https://api.github.com/search/issues"
TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {"Accept": "application/vnd.github+json"}
if TOKEN:
    HEADERS["Authorization"] = f"token {TOKEN}"

def build_query(args):
    parts = []
    if args.labels:
        labs = [lab.strip() for lab in args.labels.split(",") if lab.strip()]
        for lab in labs:
            parts.append(f'label:"{lab}"')
    if args.query:
        parts.append(args.query)
    parts.append("state:open")
    if args.language:
        parts.append(f"language:{args.language}")
    if args.min_stars:
        parts.append(f"stars:>={args.min_stars}")
    if args.since:
        parts.append(f"created:>={args.since}")
    return " ".join(parts)

def search_issues(query, page=1, per_page=30, sort=None, order="desc"):
    params = {"q": query, "page": page, "per_page": per_page}
    if sort:
        params["sort"] = sort
        params["order"] = order
    r = requests.get(GITHUB_API, headers=HEADERS, params=params, timeout=20)
    if r.status_code == 403:
        reset = r.headers.get("X-RateLimit-Reset")
        if reset:
            wait = int(reset) - int(time.time())
            raise RuntimeError(f"Rate limited. Retry after {wait} seconds.")
        raise RuntimeError("Forbidden (403). Check token or rate limit.")
    r.raise_for_status()
    return r.json()

def simplify(item):
    repo_url = item.get("repository_url", "")
    repo_parts = repo_url.split("/")[-2:]
    repo = "/".join(repo_parts) if repo_parts else repo_url
    labels = ",".join([l["name"] for l in item.get("labels", [])])
    return {
        "repo": repo,
        "title": item.get("title"),
        "labels": labels,
        "comments": item.get("comments"),
        "created_at": item.get("created_at"),
        "url": item.get("html_url"),
    }

def main():
    p = argparse.ArgumentParser(description="GitHub Easy Issues Finder")
    p.add_argument("--labels")
    p.add_argument("--query", default="good first issue")
    p.add_argument("--language")
    p.add_argument("--min-stars", type=int)
    p.add_argument("--since")
    p.add_argument("--per-page", type=int, default=30)
    p.add_argument("--pages", type=int, default=1)
    p.add_argument("--sort", choices=["comments", "created", "updated"])
    p.add_argument("--csv")
    args = p.parse_args()

    query = build_query(args)
    all_items = []
    seen = set()

    try:
        for page in range(1, args.pages + 1):
            payload = search_issues(query, page=page, per_page=args.per_page, sort=args.sort)
            items = payload.get("items", [])
            if not items:
                break
            for it in items:
                key = it.get("html_url")
                if key in seen:
                    continue
                seen.add(key)
                all_items.append(simplify(it))
            time.sleep(0.5)
    except Exception as e:
        print("Error:", e, file=sys.stderr)
        sys.exit(1)

    if not all_items:
        print("No results found.")
        return

    # Add index numbers to table
    table = []
    for idx, it in enumerate(all_items):
        table.append([idx, it["repo"], it["title"][:80], it["labels"], it["comments"], it["created_at"], it["url"]])

    headers = ["#", "repo", "title", "labels", "comments", "created_at", "url"]
    print(tabulate(table, headers=headers, tablefmt="github"))

    # Save to CSV if needed
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["repo","title","labels","comments","created_at","url"])
            writer.writeheader()
            for it in all_items:
                writer.writerow(it)
        print(f"\nSaved {len(all_items)} items to {args.csv}")

    # 🔥 NEW FEATURE → Select issue number to open browser
    while True:
        choice = input("\nEnter issue number to open in browser (or 'q' to quit): ")

        if choice.lower() == "q":
            print("Bye bro 👋")
            break

        if not choice.isdigit():
            print("Invalid number. Try again.")
            continue

        idx = int(choice)
        if idx < 0 or idx >= len(all_items):
            print("Number out of range. Try again.")
            continue

        url = all_items[idx]["url"]
        print(f"\nOpening: {url}")
        webbrowser.open(url)

if __name__ == "__main__":
    main()