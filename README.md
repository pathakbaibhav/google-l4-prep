# Google L4 interview prep — 16-week roadmap

A day-by-day plan from zero prep to a Google L4 (SWE III) loop, built for the late-2026 process:
classic DSA + system design rounds, at least one **in-person** round (no AI), and a piloted
**AI-assisted code comprehension** round on some teams.

## Website

`index.html` is an interactive version of the whole plan: today's tasks, a week picker, progress bars and clickable checkboxes (saved in your browser). `scripts/setup_github.sh` turns on GitHub Pages so it's served at `https://<you>.github.io/google-l4-prep/` (free plan: repo must be public).

## How to use this repo

1. **Each week = one GitHub issue** with clickable checkboxes (created by `scripts/setup_github.sh`).
   Tick tasks there as you finish them; the issue's progress bar shows how far you've got.
   The same checklist lives in [`roadmap/`](roadmap/) as Markdown.
2. **Calendar:** import [`calendar/google-l4-prep.ics`](calendar/google-l4-prep.ics) into Google Calendar.
   Each study block lists that day's tasks and links back to the week's checklist.
3. **Every problem** links to LeetCode and to a YouTube search for solution videos.
   Struggle 20–25 min *before* watching.
4. Log every miss in [`mistakes-log.md`](mistakes-log.md). Re-read it every Friday.

Default time blocks (IST): weekdays 21:00–22:30, Saturday 10:00–14:00, Sunday 10:00–13:00.
To change dates or times, edit `TIMES` in `scripts/generate.py` and run:

```bash
python3 scripts/generate.py --start 2026-12-29 --repo-url https://github.com/<you>/google-l4-prep
```

## Schedule

| Week | Dates | Phase | Focus | Checklist |
|---|---|---|---|---|
| 0 | 29 Dec – 03 Jan 2027 | Phase 0 · Setup | Setup | [week-00](roadmap/week-00.md) |
| 1 | 04 Jan – 10 Jan 2027 | Phase 1 · Foundation | Arrays, strings, hashing, two pointers, sliding window | [week-01](roadmap/week-01.md) |
| 2 | 11 Jan – 17 Jan 2027 | Phase 1 · Foundation | Stacks, queues, monotonic stack, binary search | [week-02](roadmap/week-02.md) |
| 3 | 18 Jan – 24 Jan 2027 | Phase 1 · Foundation | Linked lists, trees, recursion | [week-03](roadmap/week-03.md) |
| 4 | 25 Jan – 31 Jan 2027 | Phase 1 · Foundation | Heaps, intervals, sorting tricks, prefix sums | [week-04](roadmap/week-04.md) |
| 5 | 01 Feb – 07 Feb 2027 | Phase 2 · Depth | Graphs: BFS, DFS, connected components, grids | [week-05](roadmap/week-05.md) |
| 6 | 08 Feb – 14 Feb 2027 | Phase 2 · Depth | Topological sort, union-find, Dijkstra, shortest paths | [week-06](roadmap/week-06.md) |
| 7 | 15 Feb – 21 Feb 2027 | Phase 2 · Depth | Dynamic programming I: 1D, knapsack, subsequences | [week-07](roadmap/week-07.md) |
| 8 | 22 Feb – 28 Feb 2027 | Phase 2 · Depth | Dynamic programming II + backtracking + tries | [week-08](roadmap/week-08.md) |
| 9 | 01 Mar – 07 Mar 2027 | Phase 2 · Depth | Google-flavoured: design-a-class, streams, follow-up chains | [week-09](roadmap/week-09.md) |
| 10 | 08 Mar – 14 Mar 2027 | Phase 3/4 · Design, AI-era, G&L | Matrix, math & bit manipulation (+ spaced review) | [week-10](roadmap/week-10.md) |
| 11 | 15 Mar – 21 Mar 2027 | Phase 3/4 · Design, AI-era, G&L | Greedy + hard problems | [week-11](roadmap/week-11.md) |
| 12 | 22 Mar – 28 Mar 2027 | Phase 5 · Mocks | Advanced + mixed Google-style practice | [week-12](roadmap/week-12.md) |
| 13 | 29 Mar – 04 Apr 2027 | Phase 5 · Mocks | Mixed timed practice (mock season starts) | [week-13](roadmap/week-13.md) |
| 14 | 05 Apr – 11 Apr 2027 | Phase 5 · Mocks | Simulation & stamina | [week-14](roadmap/week-14.md) |
| 15 | 12 Apr – 18 Apr 2027 | Phase 5 · Mocks | Weak-spot sprint | [week-15](roadmap/week-15.md) |
| 16 | 19 Apr – 25 Apr 2027 | Phase 6 · Taper | Taper & interview | [week-16](roadmap/week-16.md) |

## Resources

- [DSA topics, reading, videos and every problem](resources/dsa.md)
- [System design (L4 / NALSD)](resources/system-design.md)
- [Googleyness & Leadership](resources/behavioral.md)
- [AI-era skills: code comprehension & AI-assisted debugging](resources/ai-era.md)
- [C++ STL cheat sheet](resources/cpp-cheatsheet.md)

## Rules for using AI while preparing

- Struggle first (20–25 min). Then ask for **one hint, no code**.
- Use AI as a **reviewer** ("critique this like a Google interviewer") and **mock interviewer**, not as the author.
- Every Friday re-solve old problems from a blank page, **no AI, no autocomplete** — that's what the in-person round checks.
- Never use AI covertly in a real interview. In an approved AI round, use it openly and narrate how you verify its output.

## Readiness checklist (book the onsite when most are ticked)

- [ ] Unseen medium in 25 min, clean code, talking throughout
- [ ] Meaningful progress on hards; about half solved with a hint
- [ ] Handle 2 follow-up constraint changes on a design-a-class problem
- [ ] Correct C++ handwritten on a whiteboard
- [ ] 45-min L4 design with capacity estimates and one deep dive
- [ ] Explain past project architecture four "whys" deep
- [ ] Debug unfamiliar code with an AI assistant, narrating validation
- [ ] At least 4 human mocks rated "hire" or better

## Interview-day flow

Clarify → examples → brute force → optimise → code → test with your own cases → state complexity.
Take hints visibly and build on them; that's a Googleyness signal.
