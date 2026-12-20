// Small demo: build a calendar from two races and print it.
import { calendar, raceEvents, icsStamp } from './ics.mjs';

const races = [
  {
    slug: 'pune-half',
    name: 'Pune Half Marathon',
    city: 'Pune', state: 'Maharashtra',
    official_url: 'https://example.org/pune-half',
    next: { date: '2027-01-17', venue: 'SPPU Main Building', distances: ['21.1K', '10K', '5K'],
            registration_closes: '2027-01-05' },
  },
  {
    slug: 'mumbai-marathon',
    name: 'Mumbai Marathon',
    city: 'Mumbai', state: 'Maharashtra',
    next: { date: '2027-01-31', distances: ['42.2K', '21.1K'] },
  },
];

const stamp = icsStamp(new Date().toISOString());
const events = races.flatMap((r) => raceEvents(r, stamp, 'https://example.org'));
process.stdout.write(calendar('Race calendar', events));
