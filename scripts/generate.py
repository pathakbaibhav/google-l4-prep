#!/usr/bin/env python3
"""Generates the Google L4 prep repo: weekly day-by-day checklists, topic resources,
GitHub issue bodies and an .ics calendar.  Edit the data below and re-run:

    python3 scripts/generate.py --start 2026-12-29 --repo-url https://github.com/<you>/google-l4-prep
"""
import argparse, datetime as dt, os, textwrap, urllib.parse, uuid

# ---------------------------------------------------------------- helpers
FIX = {"Lru": "LRU", "Lfu": "LFU", "Bst": "BST", "Ii": "II", "Iii": "III", "Iv": "IV",
       "O1": "O(1)", "2d": "2D", "3sum": "3Sum", "01": "01", "K": "K", "Of": "of", "A": "a",
       "In": "in", "To": "to", "The": "the", "And": "and", "From": "from", "With": "with",
       "Within": "within", "By": "by", "On": "on", "Or": "or", "An": "an"}

def title(slug):
    out = []
    for i, w in enumerate(slug.split("-")):
        c = FIX.get(w.capitalize(), w.capitalize())
        if i == 0:
            c = c[0].upper() + c[1:]
        out.append(c)
    s = " ".join(out)
    return {"Powx N": "Pow(x, n)", "01 Matrix": "01 Matrix", "Number of 1 Bits": "Number of 1 Bits"}.get(s, s)

def lc(slug):
    return f"https://leetcode.com/problems/{slug}/"

def yt(query):
    return "https://www.youtube.com/results?search_query=" + urllib.parse.quote_plus(query)

def prob(slug):
    t = title(slug)
    return f"Solve [{t}]({lc(slug)}) · [video]({yt(t + ' leetcode neetcode')})"

TIH = "https://www.techinterviewhandbook.org/algorithms/"
HI = "https://www.hellointerview.com/learn/system-design/"

# ---------------------------------------------------------------- topic resources
TOPICS = {
    "arrays": ("Arrays & hashing", [("Tech Interview Handbook: Array", TIH + "array/"),
               ("Tech Interview Handbook: Hash table", TIH + "hash-table/"),
               ("NeetCode roadmap", "https://neetcode.io/roadmap")], "neetcode arrays and hashing"),
    "two-pointers": ("Two pointers & sliding window", [("Tech Interview Handbook: String", TIH + "string/")],
                     "sliding window technique leetcode explained"),
    "stack": ("Stacks, queues, monotonic stack", [("TIH: Stack", TIH + "stack/"), ("TIH: Queue", TIH + "queue/")],
              "monotonic stack explained leetcode"),
    "binary-search": ("Binary search (incl. on the answer)", [("TIH: Sorting & searching", TIH + "sorting-searching/"),
                      ("cp-algorithms: Binary search", "https://cp-algorithms.com/num_methods/binary_search.html")],
                      "binary search on answer leetcode"),
    "linked-list": ("Linked lists", [("TIH: Linked list", TIH + "linked-list/")], "neetcode linked list"),
    "trees": ("Trees & BSTs", [("TIH: Tree", TIH + "tree/"), ("TIH: Recursion", TIH + "recursion/")],
              "binary tree traversal recursion explained"),
    "heaps": ("Heaps / priority queues", [("TIH: Heap", TIH + "heap/")], "heap priority queue explained leetcode"),
    "intervals": ("Intervals, sorting, prefix sums", [("TIH: Interval", TIH + "interval/")],
                  "prefix sum technique leetcode"),
    "graphs": ("Graphs: BFS / DFS / grids", [("TIH: Graph", TIH + "graph/"),
               ("cp-algorithms: BFS", "https://cp-algorithms.com/graph/breadth-first-search.html")],
               "graph bfs dfs explained leetcode"),
    "adv-graphs": ("Topo sort, union-find, Dijkstra", [
               ("cp-algorithms: Topological sort", "https://cp-algorithms.com/graph/topological-sort.html"),
               ("cp-algorithms: Disjoint set union", "https://cp-algorithms.com/data_structures/disjoint_set_union.html"),
               ("cp-algorithms: Dijkstra", "https://cp-algorithms.com/graph/dijkstra.html")],
               "union find dijkstra topological sort explained"),
    "dp1": ("Dynamic programming I (1D, knapsack)", [("TIH: Dynamic programming", TIH + "dynamic-programming/")],
            "dynamic programming for beginners leetcode"),
    "dp2": ("Dynamic programming II (2D, intervals)", [("TIH: Dynamic programming", TIH + "dynamic-programming/")],
            "2d dynamic programming explained leetcode"),
    "backtracking": ("Backtracking & tries", [("TIH: Recursion", TIH + "recursion/"), ("TIH: Trie", TIH + "trie/")],
                     "backtracking explained leetcode"),
    "design-class": ("Design-a-class / Google-style follow-ups", [("TIH: Hash table", TIH + "hash-table/")],
                     "design data structure leetcode google interview"),
    "math-bits": ("Matrix, math & bit manipulation", [("TIH: Matrix", TIH + "matrix/"), ("TIH: Binary", TIH + "binary/"),
                  ("TIH: Math", TIH + "math/")], "bit manipulation leetcode explained"),
    "greedy": ("Greedy + hard problems", [("TIH: Study cheatsheet", TIH + "study-cheatsheet/")],
               "greedy algorithms leetcode explained"),
    "advanced": ("Segment trees & advanced", [("cp-algorithms: Segment tree", "https://cp-algorithms.com/data_structures/segment_tree.html")],
                 "segment tree explained"),
}

# ---------------------------------------------------------------- system design (Saturdays)
SD = {
    6: ("Building blocks: scaling, load balancing, caching, numbers to know",
        [("Hello Interview: System Design in a Hurry", HI + "in-a-hurry/introduction"),
         ("Hello Interview: Caching", HI + "core-concepts/caching"),
         ("Hello Interview: Numbers to know", HI + "core-concepts/numbers-to-know"),
         ("System Design Primer (GitHub)", "https://github.com/donnemartin/system-design-primer")]),
    7: ("Databases: SQL vs NoSQL, indexing, replication, sharding, CAP",
        [("Hello Interview: Data modeling", HI + "core-concepts/data-modeling"),
         ("Hello Interview: DB indexing", HI + "core-concepts/db-indexing"),
         ("Hello Interview: Sharding", HI + "core-concepts/sharding"),
         ("Hello Interview: Consistent hashing", HI + "core-concepts/consistent-hashing"),
         ("Hello Interview: CAP theorem", HI + "core-concepts/cap-theorem")]),
    8: ("Design #1: URL shortener", [("Hello Interview: Bitly", HI + "problem-breakdowns/bitly")]),
    9: ("Design #2: Distributed rate limiter", [("Hello Interview: Rate limiter", HI + "problem-breakdowns/distributed-rate-limiter")]),
    10: ("Design #3: Metrics / log pipeline + notification system",
         [("Hello Interview: Metrics monitoring", HI + "problem-breakdowns/metrics-monitoring"),
          ("Hello Interview: Notification system", HI + "problem-breakdowns/notification-system")]),
    11: ("Design #4: News feed + distributed cache",
         [("Hello Interview: FB news feed", HI + "problem-breakdowns/fb-news-feed"),
          ("Hello Interview: Distributed cache", HI + "problem-breakdowns/distributed-cache")]),
    12: ("NALSD: put real numbers on a design (machines, bandwidth, failures)",
         [("Google SRE workbook: Non-abstract large system design", "https://sre.google/workbook/non-abstract-design/"),
          ("Hello Interview: Numbers to know", HI + "core-concepts/numbers-to-know")]),
    13: ("Design #5 with NALSD numbers: web crawler + top-K",
         [("Hello Interview: Web crawler", HI + "problem-breakdowns/web-crawler"),
          ("Hello Interview: Top K", HI + "problem-breakdowns/top-k")]),
}

# ---------------------------------------------------------------- AI-era drills (Sundays)
TRACKB = {
    8: ("google/leveldb", "https://github.com/google/leveldb", "explain how the skiplist memtable works (db/skiplist.h)"),
    9: ("yhirose/cpp-httplib", "https://github.com/yhirose/cpp-httplib", "trace one GET request end to end"),
    10: ("gabime/spdlog", "https://github.com/gabime/spdlog", "explain async logging; find one possible bottleneck"),
    11: ("google/leveldb", "https://github.com/google/leveldb", "read util/cache.cc (LRU cache) and compare with your own LRU"),
    12: ("redis/redis", "https://github.com/redis/redis", "read src/dict.c: how incremental rehashing works"),
    13: ("psf/requests", "https://github.com/psf/requests", "trace Session.request and suggest one optimisation"),
}
TRACKB_STEPS = ("45-min code comprehension drill on [{name}]({url}): {goal}. "
                "Then use an AI assistant openly: hypothesis → narrow prompt → verify by reading/testing → accept or reject with a reason. Narrate out loud.")

# ---------------------------------------------------------------- weeks
W = {
 1: ("Arrays, strings, hashing, two pointers, sliding window", ["arrays", "two-pointers"],
     "two-sum contains-duplicate valid-anagram group-anagrams top-k-frequent-elements product-of-array-except-self "
     "valid-sudoku longest-consecutive-sequence valid-palindrome two-sum-ii-input-array-is-sorted 3sum "
     "container-with-most-water best-time-to-buy-and-sell-stock longest-substring-without-repeating-characters "
     "longest-repeating-character-replacement permutation-in-string majority-element move-zeroes subarray-sum-equals-k "
     "minimum-window-substring"),
 2: ("Stacks, queues, monotonic stack, binary search", ["stack", "binary-search"],
     "valid-parentheses min-stack evaluate-reverse-polish-notation implement-queue-using-stacks generate-parentheses "
     "daily-temperatures next-greater-element-i car-fleet binary-search search-a-2d-matrix koko-eating-bananas "
     "find-minimum-in-rotated-sorted-array search-in-rotated-sorted-array time-based-key-value-store "
     "capacity-to-ship-packages-within-d-days largest-rectangle-in-histogram split-array-largest-sum median-of-two-sorted-arrays"),
 3: ("Linked lists, trees, recursion", ["linked-list", "trees"],
     "reverse-linked-list merge-two-sorted-lists linked-list-cycle remove-nth-node-from-end-of-list reorder-list "
     "copy-list-with-random-pointer add-two-numbers invert-binary-tree maximum-depth-of-binary-tree same-tree "
     "diameter-of-binary-tree balanced-binary-tree binary-tree-level-order-traversal binary-tree-right-side-view "
     "validate-binary-search-tree kth-smallest-element-in-a-bst lowest-common-ancestor-of-a-binary-tree "
     "construct-binary-tree-from-preorder-and-inorder-traversal binary-tree-maximum-path-sum serialize-and-deserialize-binary-tree"),
 4: ("Heaps, intervals, sorting tricks, prefix sums", ["heaps", "intervals"],
     "kth-largest-element-in-a-stream last-stone-weight k-closest-points-to-origin kth-largest-element-in-an-array "
     "task-scheduler find-median-from-data-stream merge-intervals insert-interval non-overlapping-intervals "
     "minimum-number-of-arrows-to-burst-balloons car-pooling my-calendar-i range-sum-query-immutable "
     "range-sum-query-2d-immutable continuous-subarray-sum sort-colors design-twitter merge-k-sorted-lists"),
 5: ("Graphs: BFS, DFS, connected components, grids", ["graphs"],
     "flood-fill number-of-islands max-area-of-island clone-graph number-of-provinces keys-and-rooms rotting-oranges "
     "01-matrix pacific-atlantic-water-flow surrounded-regions shortest-path-in-binary-matrix open-the-lock "
     "as-far-from-land-as-possible snakes-and-ladders word-ladder"),
 6: ("Topological sort, union-find, Dijkstra, shortest paths", ["adv-graphs"],
     "course-schedule course-schedule-ii find-eventual-safe-states minimum-height-trees redundant-connection "
     "accounts-merge most-stones-removed-with-same-row-or-column evaluate-division network-delay-time "
     "path-with-minimum-effort cheapest-flights-within-k-stops min-cost-to-connect-all-points swim-in-rising-water "
     "parallel-courses-iii reconstruct-itinerary"),
 7: ("Dynamic programming I: 1D, knapsack, subsequences", ["dp1"],
     "climbing-stairs min-cost-climbing-stairs house-robber house-robber-ii longest-palindromic-substring "
     "palindromic-substrings decode-ways coin-change maximum-product-subarray word-break longest-increasing-subsequence "
     "partition-equal-subset-sum coin-change-ii target-sum combination-sum-iv"),
 8: ("Dynamic programming II + backtracking + tries", ["dp2", "backtracking"],
     "unique-paths longest-common-subsequence best-time-to-buy-and-sell-stock-with-cooldown edit-distance interleaving-string "
     "subsets combination-sum permutations word-search palindrome-partitioning n-queens implement-trie-prefix-tree "
     "design-add-and-search-words-data-structure word-search-ii burst-balloons"),
 9: ("Google-flavoured: design-a-class, streams, follow-up chains", ["design-class"],
     "lru-cache insert-delete-getrandom-o1 snapshot-array design-underground-system flatten-nested-list-iterator "
     "peeking-iterator stock-price-fluctuation my-calendar-ii maximum-frequency-stack lfu-cache all-oone-data-structure range-module"),
 10: ("Matrix, math & bit manipulation (+ spaced review)", ["math-bits"],
      "rotate-image spiral-matrix set-matrix-zeroes number-of-1-bits counting-bits missing-number reverse-bits "
      "happy-number plus-one powx-n multiply-strings sum-of-two-integers"),
 11: ("Greedy + hard problems", ["greedy"],
      "maximum-subarray jump-game jump-game-ii gas-station hand-of-straights partition-labels valid-parenthesis-string "
      "merge-triplets-to-form-target-triplet longest-valid-parentheses maximum-profit-in-job-scheduling "
      "count-of-smaller-numbers-after-self the-skyline-problem"),
 12: ("Advanced + mixed Google-style practice", ["advanced"],
      "range-sum-query-mutable my-calendar-iii longest-increasing-path-in-a-matrix bus-routes "
      "minimum-number-of-refueling-stops sliding-puzzle trapping-rain-water sliding-window-maximum"),
 13: ("Mixed timed practice (mock season starts)", ["greedy"],
      "next-permutation decode-string asteroid-collision find-all-anagrams-in-a-string longest-palindromic-subsequence "
      "minimum-path-sum regular-expression-matching word-ladder-ii"),
}
PHASE = {0: "Phase 0 · Setup", **{i: "Phase 1 · Foundation" for i in range(1, 5)},
         **{i: "Phase 2 · Depth" for i in range(5, 10)}, **{i: "Phase 3/4 · Design, AI-era, G&L" for i in range(10, 12)},
         **{i: "Phase 5 · Mocks" for i in range(12, 16)}, 16: "Phase 6 · Taper"}

GL = {
    9: "G&L: list 10 story candidates (ownership, conflict, ambiguity, failure, helping others, pushback with data, fast learning, changing course). Write 4 in STAR with a measurable result. [Guide](https://www.techinterviewhandbook.org/behavioral-interview/)",
    10: "G&L: write 4–6 more STAR stories. Read each aloud in under 2 minutes.",
    11: "G&L technical deep-dive: 5-minute architecture walkthrough of project #1 (components, why, bottlenecks, what you'd change). Have an AI ask you 'why?' 4 levels deep. Strip anything confidential.",
    12: "G&L technical deep-dive: walkthroughs for projects #2 and #3, same drill.",
    13: "Behavioural mock with a friend or an AI interviewer; refine weak stories.",
}

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

def split(problems):
    n = len(problems)
    sat = max(2, n // 5)
    rest = problems[:n - sat]
    per = [len(rest) // 4 + (1 if i < len(rest) % 4 else 0) for i in range(4)]
    out, k = [], 0
    for c in per:
        out.append(rest[k:k + c]); k += c
    return out, problems[n - sat:]

def build_weeks():
    weeks = {}
    weeks[0] = ("Setup", [
        ("Tue", ["Email/ask your recruiter: classic vs AI-assisted format? which rounds in person? design or 4th coding round?",
                 "Read the roadmap doc end to end; set up this repo and import the calendar"]),
        ("Wed", ["C++ refresh: write the STL cheat sheet by hand ([resources/cpp-cheatsheet.md](../resources/cpp-cheatsheet.md))",
                 "Set up a plain editor / Google Doc for no-autocomplete practice"]),
        ("Thu", ["Baseline test (timed, no AI): " + prob("two-sum"), prob("valid-parentheses"), prob("merge-two-sorted-lists"),
                 prob("group-anagrams"), prob("number-of-islands"),
                 "Write down where you got stuck → start [mistakes-log.md](../mistakes-log.md)"]),
        ("Fri", ["Refresh resume; pick the 2–3 projects you'll defend in G&L"]),
        ("Sat", ["Skim [resources/dsa.md](../resources/dsa.md) and bookmark the NeetCode roadmap"]),
        ("Sun", ["Rest / buffer"]),
    ])
    prev = None
    for n in range(1, 17):
        days = []
        if n in W:
            theme, topics, plist = W[n]
            probs = plist.split()
            wk, sat = split(probs)
            t0 = TOPICS[topics[0]]
            study0 = f"Study: {t0[0]} — " + ", ".join(f"[{a}]({b})" for a, b in t0[1]) + f" · [videos]({yt(t0[2])})"
            for i in range(4):
                tasks = []
                if i == 0:
                    tasks.append(study0)
                tasks += [prob(s) for s in wk[i]]
                if i == 2 and n in (13, 15):
                    tasks.append("Human mock interview (coding) — friend, colleague or [interviewing.io](https://interviewing.io)")
                if i == 2 and n == 9:
                    tasks.append("Custom Google-style drill (reported in a 2026 Bangalore L4 loop): an infinite stream of (timestamp, message) logs; "
                                 "forward a message only if the same message wasn't sent in the last 10 s. Solve it, then add follow-ups yourself: "
                                 "memory-bounded? out-of-order timestamps? multiple threads? Ask an AI to play interviewer.")
                if i == 3:
                    tasks.append("Do one problem today in a plain editor with no compiler, narrating out loud")
                days.append((DAYS[i], tasks))
            fri = ["Review mistakes log; add today's lessons"]
            if prev:
                fri.append("Unaided re-solve (blank page, no AI): " + ", ".join(f"[{title(s)}]({lc(s)})" for s in prev[:2]))
            if n % 2 == 0:
                fri.append("Spaced review: re-solve 4 random problems from earlier weeks, no AI")
            days.append(("Fri", fri))
            sat_tasks = []
            if len(topics) > 1:
                t1 = TOPICS[topics[1]]
                sat_tasks.append(f"Study: {t1[0]} — " + ", ".join(f"[{a}]({b})" for a, b in t1[1]) + f" · [videos]({yt(t1[2])})")
            sat_tasks += [prob(s) for s in sat]
            if n in SD:
                st, links = SD[n]
                sat_tasks.append(f"System design: {st} — " + ", ".join(f"[{a}]({b})" for a, b in links)
                                 + f" · [videos]({yt('system design ' + st.split(':')[-1].strip())})")
                if n >= 8:
                    sat_tasks.append("Do the design yourself in 45 min on paper first, THEN read the breakdown and diff")
            days.append(("Sat", sat_tasks))
            sun = []
            if n in TRACKB:
                name, url, goal = TRACKB[n]
                sun.append(TRACKB_STEPS.format(name=name, url=url, goal=goal))
            if n in GL:
                sun.append(GL[n])
            if n == 12:
                sun.append("Human mock interview #1 (coding)")
            if n == 13:
                sun.append("Human mock interview (system design)")
            if not sun:
                sun.append("Catch-up / rest. Sleep matters.")
            days.append(("Sun", sun))
            weeks[n] = (theme, days)
            prev = probs
        elif n == 14:
            weeks[n] = ("Simulation & stamina", [
                ("Mon", ["Re-solve 3 problems from your two weakest topics (mistakes log)"]),
                ("Tue", ["Timed set: 2 unseen mediums in 50 min, narrated", prob("minimum-window-substring")]),
                ("Wed", ["System design rehearsal: redo your weakest design in 45 min with NALSD numbers"]),
                ("Thu", ["Whiteboard/paper session: 2 problems handwritten in C++, explaining to a friend"]),
                ("Fri", ["Mistakes log review; rest early"]),
                ("Sat", ["FULL LOOP DAY: 4 × 45-min rounds back to back (2 coding, 1 design, 1 G&L) — get at least 1–2 run by humans"]),
                ("Sun", ["Behavioural mock with a human", "Write down feedback from the loop day; pick next week's weak spots"]),
            ])
        elif n == 15:
            weeks[n] = ("Weak-spot sprint", [
                ("Mon", ["Weak topic #1: study notes + 3 problems"]),
                ("Tue", ["Weak topic #1: 3 more problems, timed"]),
                ("Wed", ["Human mock interview #3 (coding)"]),
                ("Thu", ["Weak topic #2: study notes + 3 problems"]),
                ("Fri", ["Weak topic #2: 3 problems, timed"]),
                ("Sat", ["Human mock interview #4 (coding) + one whiteboard session",
                         "AI-assisted drill: debug an unfamiliar repo with an assistant, narrating validation"]),
                ("Sun", ["Final pass on G&L stories and project walkthroughs", "Go through the readiness checklist in the README"]),
            ])
        else:
            weeks[n] = ("Taper & interview", [
                ("Mon", ["Light: re-solve 2 favourite problems"]),
                ("Tue", ["Light: 1 medium, timed, narrated"]),
                ("Wed", ["Re-read STAR stories and walkthroughs aloud"]),
                ("Thu", ["Light: 1 problem; review the interview-day tactics"]),
                ("Fri", ["Rest. Check logistics for in-person rounds"]),
                ("Sat", ["Rest"]), ("Sun", ["Rest — you're ready"]),
            ])
    return weeks

def week_start(start, n):
    # week 0 begins on `start`; week 1 begins on the next Monday
    mon1 = start + dt.timedelta(days=(7 - start.weekday()) % 7 or 7)
    return start if n == 0 else mon1 + dt.timedelta(weeks=n - 1)

def date_for(start, n, day):
    ws = week_start(start, n)
    if n == 0:
        d = ws
        while DAYS[d.weekday()] != day:
            d += dt.timedelta(days=1)
        return d
    return ws + dt.timedelta(days=DAYS.index(day))

# ---------------------------------------------------------------- writers
def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def week_md(n, theme, days, start, for_issue=False):
    ws = week_start(start, n)
    lines = [] if for_issue else [f"# Week {n:02d} — {theme}", ""]
    lines += [f"**{PHASE[n]}** · starts {ws:%a %d %b %Y}", ""]
    if not for_issue:
        lines += ["> Tick boxes on GitHub in this week's **issue** (clickable), or edit this file and change `[ ]` → `[x]`.", ""]
    for day, tasks in days:
        d = date_for(start, n, day)
        lines.append(f"### {day} {d:%d %b}")
        lines += [f"- [ ] {t}" for t in tasks]
        lines.append("")
    if for_issue:
        lines = [l.replace("](../", "](../blob/main/") for l in lines]
    return "\n".join(lines)

TIMES = {"weekday": ("21:00", 90), "Sat": ("10:00", 240), "Sun": ("10:00", 180)}

def ics(weeks, start, repo_url):
    def esc(s):
        return s.replace("\\", "\\\\").replace(";", r"\;").replace(",", r"\,").replace("\n", r"\n")
    def fold(line):
        out, b = [], line.encode()
        while len(b) > 74:
            cut = 74
            while (b[cut] & 0xC0) == 0x80:
                cut -= 1
            out.append(b[:cut].decode()); b = b[cut:]
        out.append(b.decode())
        return "\r\n ".join(out)
    import re
    strip = lambda t: re.sub(r" · \[videos?\]\([^)]+\)", "", re.sub(r"^(Solve )", "", t)).replace("](", "](") and re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", re.sub(r" · \[videos?\]\([^)]+\)", "", t))
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//google-l4-prep//EN", "CALSCALE:GREGORIAN",
         "X-WR-CALNAME:Google L4 prep", "X-WR-TIMEZONE:Asia/Kolkata",
         "BEGIN:VTIMEZONE", "TZID:Asia/Kolkata", "BEGIN:STANDARD", "DTSTART:19700101T000000",
         "TZOFFSETFROM:+0530", "TZOFFSETTO:+0530", "TZNAME:IST", "END:STANDARD", "END:VTIMEZONE"]
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for n, (theme, days) in weeks.items():
        link = f"{repo_url}/blob/main/roadmap/week-{n:02d}.md" if repo_url else f"roadmap/week-{n:02d}.md"
        for day, tasks in days:
            d = date_for(start, n, day)
            hhmm, mins = TIMES.get(day, TIMES["weekday"])
            s = dt.datetime.combine(d, dt.time(*map(int, hhmm.split(":"))))
            e = s + dt.timedelta(minutes=mins)
            desc = "\n".join("☐ " + strip(t) for t in tasks) + f"\n\nChecklist: {link}"
            L += ["BEGIN:VEVENT", f"UID:{uuid.uuid5(uuid.NAMESPACE_URL, f'l4prep-{n}-{day}-{d}')}@google-l4-prep",
                  f"DTSTAMP:{stamp}", f"DTSTART;TZID=Asia/Kolkata:{s:%Y%m%dT%H%M%S}",
                  f"DTEND;TZID=Asia/Kolkata:{e:%Y%m%dT%H%M%S}",
                  fold("SUMMARY:" + esc(f"L4 prep · W{n} {day}: {theme}")),
                  fold("DESCRIPTION:" + esc(desc)), *([fold("URL:" + link)] if link.startswith("http") else []),
                  "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:L4 prep", "TRIGGER:-PT10M", "END:VALARM", "END:VEVENT"]
    L.append("END:VCALENDAR")
    return "\r\n".join(L) + "\r\n"

def write_site(out, weeks, start, repo):
    import json, re
    tpl = f"{out}/scripts/site.template.html"
    if not os.path.exists(tpl):
        return
    W_ = []
    for n, (theme, days) in weeks.items():
        ds = []
        for day, tasks in days:
            hhmm, mins = TIMES.get(day, TIMES["weekday"])
            h, m = map(int, hhmm.split(":"))
            e = dt.datetime(2000, 1, 1, h, m) + dt.timedelta(minutes=mins)
            ds.append({"day": day, "date": date_for(start, n, day).isoformat(),
                       "time": f"{hhmm}–{e:%H:%M}", "tasks": tasks})
        W_.append({"n": n, "theme": theme, "phase": PHASE[n], "start": week_start(start, n).isoformat(),
                   "end": date_for(start, n, "Sun").isoformat(), "days": ds})
    R = []
    for key, (nm, links, q) in TOPICS.items():
        R.append({"cat": "DSA", "title": nm, "links": [list(l) for l in links] + [["Videos", yt(q)]]})
    R.append({"cat": "System design", "title": "System design (L4 / NALSD)", "links": [
        ["Hello Interview: System Design in a Hurry", HI + "in-a-hurry/introduction"],
        ["Google SRE: Non-abstract large system design", "https://sre.google/workbook/non-abstract-design/"],
        ["System Design Primer", "https://github.com/donnemartin/system-design-primer"],
        ["Latency numbers every programmer should know", "https://gist.github.com/jboner/2841832"],
        ["ByteByteGo videos", "https://www.youtube.com/@ByteByteGo"]]})
    R.append({"cat": "Behavioural", "title": "Googleyness & Leadership", "links": [
        ["Tech Interview Handbook: Behavioral", "https://www.techinterviewhandbook.org/behavioral-interview/"],
        ["Google: How we hire", "https://www.google.com/about/careers/applications/how-we-hire/"],
        ["Videos", yt("google googleyness leadership interview")]]})
    R.append({"cat": "AI-era", "title": "AI-era code comprehension drills", "links": [[nm, url] for _, (nm, url, g) in sorted(TRACKB.items())]})
    R.append({"cat": "Practice", "title": "Practice & channels", "links": [
        ["NeetCode roadmap", "https://neetcode.io/roadmap"], ["NeetCode (YouTube)", "https://www.youtube.com/@NeetCode"],
        ["take U forward (YouTube)", "https://www.youtube.com/@takeUforward"], ["interviewing.io mocks", "https://interviewing.io"]]})
    seen, R2 = set(), []
    for r in R:
        if r["title"] not in seen:
            seen.add(r["title"]); R2.append(r)
    cpp = ""
    cf = f"{out}/resources/cpp-cheatsheet.md"
    if os.path.exists(cf):
        m = re.search(r"```cpp\n(.*?)```", open(cf, encoding="utf-8").read(), re.S)
        cpp = m.group(1) if m else ""
    data = json.dumps({"repo": repo, "weeks": W_, "resources": R2, "cpp": cpp}, ensure_ascii=False).replace("</", "<\\/")
    with open(tpl, encoding="utf-8") as f:
        write(f"{out}/index.html", f.read().replace("{{DATA}}", data))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2026-12-29", help="first day of Week 0 (YYYY-MM-DD)")
    ap.add_argument("--repo-url", default="", help="e.g. https://github.com/you/google-l4-prep")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    a = ap.parse_args()
    start = dt.date.fromisoformat(a.start)
    weeks = build_weeks()
    out = os.path.abspath(a.out)
    for n, (theme, days) in weeks.items():
        write(f"{out}/roadmap/week-{n:02d}.md", week_md(n, theme, days, start))
        write(f"{out}/.github/issue-bodies/week-{n:02d}.md", week_md(n, theme, days, start, for_issue=True))
    write(f"{out}/calendar/google-l4-prep.ics", ics(weeks, start, a.repo_url.rstrip("/")))
    # schedule table for README
    rows = ["| Week | Dates | Phase | Focus | Checklist |", "|---|---|---|---|---|"]
    for n, (theme, _) in weeks.items():
        ws = week_start(start, n); we = date_for(start, n, "Sun")
        rows.append(f"| {n} | {ws:%d %b} – {we:%d %b %Y} | {PHASE[n]} | {theme} | [week-{n:02d}](roadmap/week-{n:02d}.md) |")
    write(f"{out}/.github/schedule-table.md", "\n".join(rows) + "\n")
    # topic resources with every problem
    R = ["# DSA resources by topic", "", "Each topic: reading → videos → the problems used in this plan.",
         "Video links open a YouTube search (NeetCode, take U forward and others usually top the results).", "",
         "**Channels:** [NeetCode](https://www.youtube.com/@NeetCode) · [take U forward](https://www.youtube.com/@takeUforward) · "
         "[Abdul Bari (algorithms)](https://www.youtube.com/@abdul_bari)", ""]
    for n in sorted(W):
        theme, topics, plist = W[n]
        R.append(f"## Week {n}: {theme}")
        for t in topics:
            nm, links, q = TOPICS[t]
            R.append(f"**{nm}** — " + " · ".join(f"[{a}]({b})" for a, b in links) + f" · [videos]({yt(q)})")
        R.append("")
        R += [f"- [{title(s)}]({lc(s)}) · [video]({yt(title(s) + ' leetcode neetcode')})" for s in plist.split()]
        R.append("")
    write(f"{out}/resources/dsa.md", "\n".join(R))
    S = ["# System design resources (L4 / NALSD)", "",
         "At L4 the interviewer sets the scope; going two layers deep on one component is enough. In India, expect NALSD (put numbers on it).", "",
         "**Channels:** [ByteByteGo](https://www.youtube.com/@ByteByteGo) · [Hello Interview videos](" + yt("hello interview system design") + ")", "",
         "- [Google SRE workbook: Non-abstract large system design](https://sre.google/workbook/non-abstract-design/)",
         "- [System Design Primer](https://github.com/donnemartin/system-design-primer)",
         "- [Latency numbers every programmer should know](https://gist.github.com/jboner/2841832)", ""]
    for n in sorted(SD):
        st, links = SD[n]
        S.append(f"## Week {n}: {st}")
        S += [f"- [{a}]({b})" for a, b in links]
        S.append(f"- [Videos]({yt('system design ' + st.split(':')[-1].strip())})")
        S.append("")
    S += ["## Template for every design (45 min)", "",
          "1. Requirements: functional + non-functional (5 min)", "2. Capacity estimates: QPS, storage, bandwidth (5 min)",
          "3. API + data model (5 min)", "4. High-level diagram (10 min)", "5. Deep dive on 1–2 components (15 min)",
          "6. Failure modes, monitoring, trade-offs (5 min)", ""]
    write(f"{out}/resources/system-design.md", "\n".join(S))
    write_site(out, weeks, start, a.repo_url.rstrip("/"))
    tpl = f"{out}/scripts/README.template.md"
    if os.path.exists(tpl):
        with open(tpl, encoding="utf-8") as f:
            write(f"{out}/README.md", f.read().replace("{{SCHEDULE}}", "\n".join(rows)))
    print("generated into", out)

if __name__ == "__main__":
    main()
