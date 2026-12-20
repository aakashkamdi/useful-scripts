# useful-scripts

Small, real scripts pulled out of projects I run, cleaned up so they can be used on their own.
No API keys, no paid services, no accounts. Each folder has its own README with what it needs
and how to run it.

| Script | What it does | Needs |
| --- | --- | --- |
| [apple-charts](apple-charts/) | Pulls Apple Music country charts and writes a tracklist, a CSV and an m3u | Python 3, nothing else |
| [ics-calendar](ics-calendar/) | Turns race dates into a valid iCalendar feed you can subscribe to | Node 18+ |
| [race-calendar-fetch](race-calendar-fetch/) | The fetcher that builds an India-wide race calendar from organiser pages | Node 18+, optional Chromium |

Every one of these runs for free. None of them calls a paid API or needs a token.

## Licence

MIT, except where a file says otherwise. See [LICENSE](LICENSE).

The scripts were extracted from my own projects: [offchart](https://offchart.anypath.link),
[RunCal](https://runcal.link) and [MarathonIndia](https://marathonindia.vercel.app).
