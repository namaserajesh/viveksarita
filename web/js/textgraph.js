// A text's own graph on its home page: the topics wheel's script, so pointing at a point or moving to it with the
// arrow keys lights its threads and names it in the hub. Loaded only on a text's home page that has the band.
import { initWheel } from './wheel.js';

const wheel = document.querySelector('.tg');
if (wheel) initWheel(wheel);
