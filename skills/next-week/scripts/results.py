#!/usr/bin/env python3
"""Find out which kind of post worked, without fooling yourself.

    python3 results.py list  queue.json                 every post that went out, with no figures shown
    python3 results.py score posts.json groups.json     each group against the rest, one network at a time

queue.json is what PostWharf's list_queue returns and posts.json what its get_analytics returns with by="post", each
saved as it came. Either command also takes a short list you write:
    [{"id": "a", "date": "2026-12-01", "text": "first line", "shape": "video", "views": {"tiktok": 120, "instagram": null}}]
groups.json puts every post in one group: {"Behind the scenes": ["a", "d"], "How-to": ["b", "c"]}

Standard library only. Sort the posts into groups from `list` BEFORE you look at any figure: groups made after seeing
the numbers always seem to prove something. The script refuses a post left out or used twice for the same reason.
"""
import argparse
import json
import statistics as st
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

YOUNG_DAYS = 2   # a post this new is still collecting views
MIN_POSTS = 8    # on one network, before any comparison is worth making
FLOOR = 50       # when a network's middle post is under this, no gap on it is called more than an early sign
REACTIONS = ("likes", "comments", "shares", "saves")


def read_posts(path):
    raw = json.load(open(path, encoding="utf-8"))
    rows = raw.get("posts", raw) if isinstance(raw, dict) else raw
    posts = []
    for r in rows:
        if "deliveries" in r:  # as list_queue returns it: what went out, and no figures at all
            sent = [d for d in r["deliveries"] if d.get("status") in ("live", "published")]
            if sent:
                posts.append({"id": r["id"], "date": (r.get("publish_at") or r.get("created_at") or "")[:10], "text": r.get("text") or "",
                              "shape": "", "views": {d["platform"]: None for d in sent}, "reactions": {}})
        elif "networks" in r:  # as get_analytics returns it
            nets = [n for n in r["networks"] if not n.get("simulated")]
            views = {n["platform"]: (n.get("metrics") or {}).get("views") for n in nets}
            shapes = {n.get("shape") for n in nets if n.get("shape")}
            shape = "video" if shapes & {"video", "reel", "short"} else "pictures" if shapes & {"carousel", "image", "photo"} else next(iter(sorted(shapes)), "")
            acts = {n["platform"]: [(n.get("metrics") or {}).get(k) for k in REACTIONS] for n in nets}
            posts.append({"id": r["post"], "date": (r.get("published_at") or "")[:10], "text": r.get("text") or "", "shape": shape, "views": views,
                          "reactions": {k: sum(x for x in v if x is not None) for k, v in acts.items() if any(x is not None for x in v)}})
        else:
            posts.append({"id": str(r["id"]), "date": str(r.get("date", ""))[:10], "text": r.get("text", ""), "shape": r.get("shape", ""), "views": r.get("views", {}), "reactions": r.get("reactions", {})})
    return sorted(posts, key=lambda p: p["date"])


def age_days(p, today):
    try:
        return (today - datetime.strptime(p["date"], "%Y-%m-%d").replace(tzinfo=timezone.utc)).days
    except ValueError:
        return 999


def first_line(s, n=110):
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


def times(a, b):
    if not b:
        return "the rest got none"
    r = a / b
    return f"{r:.1f} times the rest" if r >= 1.05 else ("about the same as the rest" if r > 0.95 else f"{r:.1f} of the rest")


def strength(inside, outside, small=False):
    """How far to trust the gap: how many posts, and whether the two sides overlap. small: hardly anybody saw them."""
    n = min(len(inside), len(outside))
    if n < 3:
        return "too few to say"
    a, b = (inside, outside) if st.median(inside) >= st.median(outside) else (outside, inside)
    beats = sum(x > y for x in a for y in b) / (len(a) * len(b))  # 1.0: every post on one side beat every post on the other
    if beats < 0.75:
        return "no clear difference"
    return "a pattern" if n >= 5 and beats >= 0.85 and not small else "an early sign"


def same_weeks(rows, inside):
    """The rest, but only posts from the days this group went out: an account grows, so old posts make new ones look good."""
    days = [datetime.strptime(p["date"], "%Y-%m-%d") for p, _ in inside]
    lo, hi = min(days) - timedelta(days=4), max(days) + timedelta(days=4)
    ids = {p["id"] for p, _ in inside}
    return [v for p, v in rows if p["id"] not in ids and lo <= datetime.strptime(p["date"], "%Y-%m-%d") <= hi]


def cmd_list(posts, today):
    print(f"# {len(posts)} posts, oldest first. No figures here on purpose: group them by what each one is about first.\n")
    for p in posts:
        note = " [under 2 days old: left out of the score]" if age_days(p, today) < YOUNG_DAYS else ""
        print(f"- {p['id']} | {p['date']} | {', '.join(sorted(p['views']))}{note}\n  {first_line(p['text'])}")
    print("\nNow write groups.json: three to six groups, every post in exactly one. Name a group by what the viewer gets.")


def cmd_score(posts, groups, today):
    ids = {p["id"] for p in posts}
    used = [i for g in groups.values() for i in g]
    twice = sorted({i for i in used if used.count(i) > 1})
    bad = [f"not in any group: {', '.join(sorted(ids - set(used)))}"] if ids - set(used) else []
    bad += [f"in two groups: {', '.join(twice)}"] if twice else []
    bad += [f"no such post: {', '.join(sorted(set(used) - ids))}"] if set(used) - ids else []
    if bad:
        print("groups.json does not fit the posts. Fix it, do not drop the post:\n- " + "\n- ".join(bad))
        return 1

    group_of = {i: g for g, l in groups.items() for i in l}
    old = [p for p in posts if age_days(p, today) >= YOUNG_DAYS]
    nets = defaultdict(list)
    silent = defaultdict(int)
    for p in old:
        for net, v in p["views"].items():
            if v is None:
                silent[net] += 1
            else:
                nets[net].append((p, v))
    print(f"# What worked\n\n{len(old)} posts old enough to judge, {old[0]['date']} to {old[-1]['date']}." if old else "# Nothing to judge yet")
    if len(posts) > len(old):
        print(f"{len(posts) - len(old)} left out: under {YOUNG_DAYS} days old.")
    usable, order = 0, sorted(nets.items(), key=lambda kv: (len(kv[1]) < MIN_POSTS, -st.median([v for _, v in kv[1]])))
    for net, rows in order:
        mid = st.median([v for _, v in rows])
        head = f"\n## {net}: {len(rows)} posts, middle post {mid:g} views" + (f", {silent[net]} with no figure reported" if silent[net] else "")
        if len(rows) >= 5 and not any(v for _, v in rows):
            print(head + f"\nEvery one of them says exactly 0. That looks like {net} not reporting, not like nobody watching: say nothing about {net}.")
            continue
        if len(rows) >= 5 and max(v for _, v in rows) < FLOOR:
            print(head + f"\nEven the best post got only {max(v for _, v in rows)}: almost nobody sees these yet, so there is nothing to learn here.")
            continue
        small = mid < FLOOR
        usable += len(rows) >= MIN_POSTS
        print(head + ("  <- the main network: plan from this one first" if usable == 1 and len(rows) >= MIN_POSTS else ""))
        if len(rows) < MIN_POSTS:
            print(f"Too few posts to compare groups (it takes {MIN_POSTS}).")
        else:
            if small:
                print("Few people see these posts, so one good day can make a gap. Nothing here is called more than an early sign.")
            sides = [("Subject", lambda p: group_of[p["id"]])]
            if len({p["shape"] for p, _ in rows}) > 1:
                sides.append(("Shape", lambda p: p["shape"] or "text"))
            for title, key in sides:
                by = defaultdict(list)
                for p, v in rows:
                    by[key(p)].append((p, v))
                print(f"\n| {title} | Posts | Middle post | Lowest to highest | Against the rest | Against the rest of the same weeks | Reactions per 1,000 views | How sure |\n|---|---|---|---|---|---|---|---|")
                for g, pv in sorted(by.items(), key=lambda kv: -st.median([v for _, v in kv[1]])):
                    vs = [v for _, v in pv]
                    rest = [v for k, l in by.items() if k != g for _, v in l]
                    near = same_weeks(rows, pv)
                    acts = [(p["reactions"][net], v) for p, v in pv if net in p["reactions"] and v]
                    rate = f"{1000 * sum(x for x, _ in acts) / sum(v for _, v in acts):.0f}" if sum(v for _, v in acts) >= 100 else "-"
                    print(f"| {g} | {len(vs)} | {st.median(vs):g} | {min(vs)} to {max(vs)} | {times(st.median(vs), st.median(rest)) if rest else '-'} | "
                          f"{times(st.median(vs), st.median(near)) + f' ({len(near)} posts)' if len(near) >= 3 else 'too few to say'} | {rate} | {strength(vs, rest, small)} |")
        ranked = sorted(rows, key=lambda r: -r[1])
        say = lambda rs: "; ".join(f"{v} views, \"{first_line(p['text'], 70)}\" ({group_of[p['id']]}, {p['shape'] or 'text'}, {p['date']})" for p, v in rs)
        print("\nBest: " + say(ranked[:3]))
        if len(ranked) >= 6:
            print("Worst: " + say(ranked[-3:]))
    print("\nDates are UTC. Never add views across networks: they are different people." if usable else
          "\nNo network has enough to learn from yet. Plan a week that tries different subjects, so the next run has something to compare.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["list", "score"])
    ap.add_argument("posts")
    ap.add_argument("groups", nargs="?")
    ap.add_argument("--today", help="YYYY-MM-DD, default now")
    a = ap.parse_args()
    today = datetime.strptime(a.today, "%Y-%m-%d").replace(tzinfo=timezone.utc) if a.today else datetime.now(timezone.utc)
    posts = read_posts(a.posts)
    if not posts:
        print("No posts in that file. PostWharf only has figures for posts that went out through PostWharf.")
        return 0
    if a.what == "list":
        return cmd_list(posts, today) or 0
    if not a.groups:
        ap.error("score needs groups.json")
    return cmd_score(posts, json.load(open(a.groups, encoding="utf-8")), today)


if __name__ == "__main__":
    sys.exit(main())
