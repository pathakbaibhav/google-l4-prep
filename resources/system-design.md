# System design resources (L4 / NALSD)

At L4 the interviewer sets the scope; going two layers deep on one component is enough. In India, expect NALSD (put numbers on it).

**Channels:** [ByteByteGo](https://www.youtube.com/@ByteByteGo) · [Hello Interview videos](https://www.youtube.com/results?search_query=hello+interview+system+design)

- [Google SRE workbook: Non-abstract large system design](https://sre.google/workbook/non-abstract-design/)
- [System Design Primer](https://github.com/donnemartin/system-design-primer)
- [Latency numbers every programmer should know](https://gist.github.com/jboner/2841832)

## Week 6: Building blocks: scaling, load balancing, caching, numbers to know
- [Hello Interview: System Design in a Hurry](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction)
- [Hello Interview: Caching](https://www.hellointerview.com/learn/system-design/core-concepts/caching)
- [Hello Interview: Numbers to know](https://www.hellointerview.com/learn/system-design/core-concepts/numbers-to-know)
- [System Design Primer (GitHub)](https://github.com/donnemartin/system-design-primer)
- [Videos](https://www.youtube.com/results?search_query=system+design+scaling%2C+load+balancing%2C+caching%2C+numbers+to+know)

## Week 7: Databases: SQL vs NoSQL, indexing, replication, sharding, CAP
- [Hello Interview: Data modeling](https://www.hellointerview.com/learn/system-design/core-concepts/data-modeling)
- [Hello Interview: DB indexing](https://www.hellointerview.com/learn/system-design/core-concepts/db-indexing)
- [Hello Interview: Sharding](https://www.hellointerview.com/learn/system-design/core-concepts/sharding)
- [Hello Interview: Consistent hashing](https://www.hellointerview.com/learn/system-design/core-concepts/consistent-hashing)
- [Hello Interview: CAP theorem](https://www.hellointerview.com/learn/system-design/core-concepts/cap-theorem)
- [Videos](https://www.youtube.com/results?search_query=system+design+SQL+vs+NoSQL%2C+indexing%2C+replication%2C+sharding%2C+CAP)

## Week 8: Design #1: URL shortener
- [Hello Interview: Bitly](https://www.hellointerview.com/learn/system-design/problem-breakdowns/bitly)
- [Videos](https://www.youtube.com/results?search_query=system+design+URL+shortener)

## Week 9: Design #2: Distributed rate limiter
- [Hello Interview: Rate limiter](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter)
- [Videos](https://www.youtube.com/results?search_query=system+design+Distributed+rate+limiter)

## Week 10: Design #3: Metrics / log pipeline + notification system
- [Hello Interview: Metrics monitoring](https://www.hellointerview.com/learn/system-design/problem-breakdowns/metrics-monitoring)
- [Hello Interview: Notification system](https://www.hellointerview.com/learn/system-design/problem-breakdowns/notification-system)
- [Videos](https://www.youtube.com/results?search_query=system+design+Metrics+%2F+log+pipeline+%2B+notification+system)

## Week 11: Design #4: News feed + distributed cache
- [Hello Interview: FB news feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed)
- [Hello Interview: Distributed cache](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-cache)
- [Videos](https://www.youtube.com/results?search_query=system+design+News+feed+%2B+distributed+cache)

## Week 12: NALSD: put real numbers on a design (machines, bandwidth, failures)
- [Google SRE workbook: Non-abstract large system design](https://sre.google/workbook/non-abstract-design/)
- [Hello Interview: Numbers to know](https://www.hellointerview.com/learn/system-design/core-concepts/numbers-to-know)
- [Videos](https://www.youtube.com/results?search_query=system+design+put+real+numbers+on+a+design+%28machines%2C+bandwidth%2C+failures%29)

## Week 13: Design #5 with NALSD numbers: web crawler + top-K
- [Hello Interview: Web crawler](https://www.hellointerview.com/learn/system-design/problem-breakdowns/web-crawler)
- [Hello Interview: Top K](https://www.hellointerview.com/learn/system-design/problem-breakdowns/top-k)
- [Videos](https://www.youtube.com/results?search_query=system+design+web+crawler+%2B+top-K)

## Template for every design (45 min)

1. Requirements: functional + non-functional (5 min)
2. Capacity estimates: QPS, storage, bandwidth (5 min)
3. API + data model (5 min)
4. High-level diagram (10 min)
5. Deep dive on 1–2 components (15 min)
6. Failure modes, monitoring, trade-offs (5 min)
