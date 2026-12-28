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

{{SCHEDULE}}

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
