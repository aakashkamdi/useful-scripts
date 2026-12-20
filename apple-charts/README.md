# apple-charts

Apple publishes its country charts as a public marketing feed. No key, no account, no quota.
This script reads one or more countries and writes three files per country:

- `<cc>.txt`, a plain tracklist, one track per line as `artist - title`
- `<cc>.csv`, with position, title, artist, release date, genre, Apple Music link and artwork
- `<cc>.m3u`, importable by most desktop and mobile players

## Run it

```
python3 charts.py in
python3 charts.py us gb in --limit 25
```

Stdlib only. Nothing to install. Country codes are the usual two letter ones: `in` India,
`us` United States, `gb` United Kingdom, `jp` Japan.

## Notes

- The feed updates through the day, so two runs an hour apart can differ.
- Artwork URLs are rewritten to 300x300. Change the string in `fetch()` for a bigger size.
- There is no ISRC in this feed. If you need ISRC for a clean transfer between services, look
  the track up separately; do not derive it.

## Cost

Free. One HTTP request per country per run.
