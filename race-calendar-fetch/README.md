# race-calendar-fetch

The fetcher that builds an India-wide race calendar by reading organisers' own pages. It is the
real script from MarathonIndia, not an example.

## What it reads

- punerunners.com/races (robots.txt allows all but /admin and /api)
- aims-worldrunning.org India directory (its /events and /members paths are disallowed and are
  not fetched)
- IndiaRunning listings, Geeks on Feet calendar, The Hell Race, Ladakh and Pangong marathon
  sites, Procam event sites, District sports pages, Endorfin, and official multisport event
  sites

Each connector is wrapped so one failing source does not stop the run; failures are collected
and written into `meta.json` under `connectorErrors`.

## Rules it enforces

- Manual fields (fees, GST note, requirements, certification tag) are never overwritten by a
  fetch.
- Unknown stays unknown. A field that was not found is left empty rather than guessed.
- A card never links to an aggregator listing as if it were the race's own site.
- Past editions are filtered out of the upcoming list.

## What it needs to run

This is not a drop-in script, and it is worth saying so plainly. It expects, in the working
directory:

- `races.json`, the stored race records it reads and rewrites
- `index.html`, the page it pre-renders race cards into

Run it from a checkout of the site it belongs to:

```
node scripts/fetch.mjs
```

`fees.mjs` is the optional fee and category reader for JavaScript-rendered registration pages.
It only runs when `PLAYWRIGHT=1` and Chromium is installed:

```
PLAYWRIGHT=1 node scripts/fetch.mjs
```

## Cost

Free. It is plain HTTP fetching plus, if you opt in, a local headless browser. No API keys, no
paid service, no proxy.

## Where it came from

`IndianRunners/marathonindia`, `scripts/fetch.mjs` and `scripts/fees.mjs`, unmodified.
