# AI-era skills (Track B)

Google is piloting a "human-led, AI-assisted" **code comprehension** round: read, debug and optimise an
existing codebase with Gemini available. Interviewers look at AI fluency — prompting, validating output,
debugging — and mark down candidates who lean on the AI without showing understanding.
The pilot is mainly on select US teams, so ask your recruiter which format you'll get.

## The loop interviewers want to see

1. Read the code yourself first. Say what you think it does.
2. Form a **hypothesis** ("the bug is probably in how X handles empty input").
3. Write a **narrow prompt** ("Explain what `foo()` returns when `items` is empty").
4. **Verify**: read the answer against the code, write a quick test, run it if possible.
5. Accept or reject, **with a reason**, out loud.
6. Own every line you keep: complexity, edge cases, why it's correct.

## Weekly drill (Sundays, Weeks 8–13)

| Week | Repo | Goal |
|---|---|---|
| 8 | [google/leveldb](https://github.com/google/leveldb) | Explain the skiplist memtable (`db/skiplist.h`) |
| 9 | [yhirose/cpp-httplib](https://github.com/yhirose/cpp-httplib) | Trace one GET request end to end |
| 10 | [gabime/spdlog](https://github.com/gabime/spdlog) | Explain async logging; find a possible bottleneck |
| 11 | [google/leveldb](https://github.com/google/leveldb) | Read `util/cache.cc` (LRU) vs your own LRU |
| 12 | [redis/redis](https://github.com/redis/redis) | Read `src/dict.c`: incremental rehashing |
| 13 | [psf/requests](https://github.com/psf/requests) | Trace `Session.request`; suggest one optimisation |

45 minutes each: (1) explain a module, (2) find and fix a bug (plant one if needed), (3) propose one optimisation.

## Prompts that work well while preparing

- "Give me one hint for this problem. No code, no naming the algorithm."
- "Critique my solution like a Google interviewer: correctness, edge cases, complexity, readability."
- "Act as a Google interviewer. Ask me this problem, don't reveal the answer, then change one constraint after I solve it."
- "I'll explain my past project's architecture. Ask me 'why' four levels deep on each decision."
