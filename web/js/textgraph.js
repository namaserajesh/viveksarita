// A text's own graph on its home page: the topics wheel's script, so pointing at a point or moving to it with the
// arrow keys lights its threads and names it in the hub. Loaded only on a text's home page that has the band. On a
// touch screen the ring is a picture only (its points sit closer than a finger) and the list beside it holds the links.
import { initWheel } from './wheel.js';

const wheel = document.querySelector('.tg');
if (wheel) initWheel(wheel, { label: 'Points', compact: '(max-width: 43.99rem), (pointer: coarse)' });
