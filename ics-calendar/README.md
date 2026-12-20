# ics-calendar

Builds a valid iCalendar (`.ics`) feed from race objects, so a race date lands in someone's own
calendar instead of in a screenshot. Handles the parts people get wrong: line folding at 75
octets, escaping commas and semicolons, all-day events ending on the next day, and a separate
event for the day entries close.

## Run it

```
node demo.mjs > races.ics
```

Or import it:

```js
import { calendar, raceEvents, icsStamp } from './ics.mjs';

const stamp = icsStamp(new Date().toISOString());
const events = races.flatMap((r) => raceEvents(r, stamp, 'https://your.site'));
process.stdout.write(calendar('Race calendar', events));
```

## The shape it expects

```js
{
  slug: 'pune-half',
  name: 'Pune Half Marathon',
  city: 'Pune', state: 'Maharashtra',
  official_url: 'https://…',
  next: {
    date: '2027-01-17',            // required
    venue: 'SPPU Main Building',
    distances: ['21.1K', '10K'],
    registration_closes: '2027-01-05'  // optional
  }
}
```

A race with no `next.date` produces no events, which is the correct behaviour for a date that
is not confirmed yet.

## Where it came from

Extracted from RunCal, the race calendar at runcal.link. The only change: the site URL is now
a parameter instead of an import, so the file stands alone.

## Cost

Free. No network calls at all.
