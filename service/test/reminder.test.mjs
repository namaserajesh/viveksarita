// The daily reminder file (web/js/ics.js): RFC 5545 line endings and folding, the daily rule, tomorrow at the time
// picked in floating local time, the alarm, and the link to today's verse.
//   node --test "service/test/*.test.mjs"

import { test } from 'node:test';
import assert from 'node:assert/strict';
import { fold, text, parseTime, reminderIcs } from '../../web/js/ics.js';

const URL_TODAY = 'https://viveksarita.com/#read';
const make = (over = {}) => reminderIcs({ time: '07:00', now: new Date(2026, 11, 6, 22, 15, 0), url: URL_TODAY, uid: 'test-uid-1', ...over });
const octets = (s) => new TextEncoder().encode(s).length;

test('every line ends in CRLF and none is longer than 75 octets', () => {
  const ics = make();
  assert.ok(ics.endsWith('\r\n'));
  assert.ok(!/[^\r]\n/.test(ics), 'a bare LF');
  for (const line of ics.split('\r\n').slice(0, -1)) assert.ok(octets(line) <= 75, `too long: ${line}`);
});

test('folding: CRLF and a space, by octets, never inside a character, and unfolds to the original', () => {
  const long = 'DESCRIPTION:' + 'a'.repeat(200);
  const folded = fold(long);
  assert.equal(folded.replace(/\r\n /g, ''), long);
  for (const line of folded.split('\r\n')) assert.ok(octets(line) <= 75);
  assert.equal(folded.split('\r\n')[0].length, 75);
  const deva = 'SUMMARY:' + 'धर्म'.repeat(30);   // three octets a letter
  const f2 = fold(deva);
  assert.equal(f2.replace(/\r\n /g, ''), deva);
  for (const line of f2.split('\r\n')) { assert.ok(octets(line) <= 75); assert.ok(!line.includes('�')); }
  assert.equal(fold('SHORT:x'), 'SHORT:x');
});

test('the event: daily, tomorrow at the time picked, floating, ten minutes, with an alarm at the start', () => {
  const ics = make({ time: '06:45' });
  const lines = ics.replace(/\r\n /g, '').split('\r\n');
  for (const want of ['BEGIN:VCALENDAR', 'VERSION:2.0', 'BEGIN:VEVENT', 'RRULE:FREQ=DAILY', 'DURATION:PT10M', 'DTSTART:20261207T064500',
    'SUMMARY:Read today\'s verse', 'UID:test-uid-1', 'DTSTAMP:' + stampOf(new Date(2026, 11, 6, 22, 15, 0)),
    'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR', `URL:${URL_TODAY}`]) {
    assert.ok(lines.includes(want), `missing ${want}`);
  }
  assert.ok(!/TZID/.test(ics), 'floating time carries no time zone');
  assert.ok(lines.some((l) => l.startsWith('DESCRIPTION:') && l.includes(URL_TODAY)), 'the description links to today');
  assert.ok(lines.find((l) => l.startsWith('DTSTAMP:')).endsWith('Z'), 'DTSTAMP is in UTC');
  assert.ok(!/Rajesh/i.test(ics));
});

test('tomorrow rolls over the end of a month and a year', () => {
  assert.ok(make({ now: new Date(2026, 11, 31, 9, 0, 0) }).includes('DTSTART:20270101T070000'));
  assert.ok(make({ now: new Date(2027, 1, 28, 9, 0, 0) }).includes('DTSTART:20270301T070000'));
});

test('text values escape commas, semicolons, backslashes and line breaks', () => {
  assert.equal(text('a, b; c\\d\ne'), 'a\\, b\\; c\\\\d\\ne');
  const desc = make().replace(/\r\n /g, '').split('\r\n').find((l) => l.startsWith('DESCRIPTION:Today'));
  assert.ok(desc.includes('\\,'), 'the comma in the description is escaped');
});

test('only a time of day is taken', () => {
  assert.deepEqual(parseTime('07:00'), { h: 7, m: 0 });
  assert.deepEqual(parseTime('23:59:30'), { h: 23, m: 59 });
  for (const bad of ['', '24:00', '7:00', 'x', null]) assert.equal(parseTime(bad), null);
  assert.throws(() => make({ time: '' }), RangeError);
  assert.throws(() => make({ url: '' }), TypeError);
});

function stampOf(d) {
  const two = (n) => String(n).padStart(2, '0');
  return `${d.getUTCFullYear()}${two(d.getUTCMonth() + 1)}${two(d.getUTCDate())}T${two(d.getUTCHours())}${two(d.getUTCMinutes())}${two(d.getUTCSeconds())}Z`;
}
