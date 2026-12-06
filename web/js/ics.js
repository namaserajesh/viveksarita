// The daily reminder as a calendar file (RFC 5545): one event that repeats every day at the time the reader picked,
// links to today's verse, and rings at its start. Pure text in and out, so node can test it; the footer's button in
// site.js turns the text into a file on the reader's own device. Nothing is sent anywhere.

const enc = new TextEncoder();

// A content line longer than 75 octets is folded: CRLF and one space, then the rest (RFC 5545 3.1). The count is in
// UTF-8 bytes, and a character is never split across two lines.
export function fold(line) {
  if (enc.encode(line).length <= 75) return line;
  const parts = [];
  let part = '', size = 0, limit = 75;
  for (const ch of line) {
    const n = enc.encode(ch).length;
    if (size + n > limit) { parts.push(part); part = ''; size = 0; limit = 74; }   // a folded line starts with its space
    part += ch;
    size += n;
  }
  parts.push(part);
  return parts.join('\r\n ');
}

// A TEXT value: backslash, semicolon and comma are escaped, a line break becomes \n (RFC 5545 3.3.11).
export const text = (s) => String(s).replace(/[\\;,]/g, (c) => '\\' + c).replace(/\r?\n/g, '\\n');

const two = (n) => String(n).padStart(2, '0');
const stamp = (d) => `${d.getUTCFullYear()}${two(d.getUTCMonth() + 1)}${two(d.getUTCDate())}T${two(d.getUTCHours())}${two(d.getUTCMinutes())}${two(d.getUTCSeconds())}Z`;

// "HH:MM" from a time field, or null when it is not a time of day.
export function parseTime(value) {
  const m = /^([01]\d|2[0-3]):([0-5]\d)/.exec(String(value || ''));
  return m ? { h: Number(m[1]), m: Number(m[2]) } : null;
}

// The whole file. `now` is the moment the reader pressed the button; the first reminder is tomorrow at `time`, in
// floating local time (no time zone), so it rings at that hour wherever the phone is. `url` is today's verse.
export function reminderIcs({ time = '07:00', now = new Date(), url, uid }) {
  const t = parseTime(time);
  if (!t) throw new RangeError(`not a time of day: ${time}`);
  if (!url) throw new TypeError('the reminder needs the address of today\'s verse');
  const start = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);   // tomorrow, by the device's own calendar
  const dtstart = `${start.getFullYear()}${two(start.getMonth() + 1)}${two(start.getDate())}T${two(t.h)}${two(t.m)}00`;
  const lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//Vivek Sarita//Daily reminder//EN',
    'CALSCALE:GREGORIAN',
    'METHOD:PUBLISH',
    'BEGIN:VEVENT',
    `UID:${uid}`,
    `DTSTAMP:${stamp(now)}`,
    `DTSTART:${dtstart}`,
    'DURATION:PT10M',
    'RRULE:FREQ=DAILY',
    `SUMMARY:${text('Read today\'s verse')}`,
    `DESCRIPTION:${text(`Today's verse on Vivek Sarita, with its meaning and a step for the day: ${url}`)}`,
    `URL:${url}`,
    'TRANSP:TRANSPARENT',   // a reminder, not a meeting: the calendar does not mark the time as busy
    'BEGIN:VALARM',
    'ACTION:DISPLAY',
    `DESCRIPTION:${text('Read today\'s verse')}`,
    'TRIGGER:PT0M',
    'END:VALARM',
    'END:VEVENT',
    'END:VCALENDAR',
  ];
  return lines.map(fold).join('\r\n') + '\r\n';
}
