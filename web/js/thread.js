// The home page's conversation: the exchanges on screen, each as it was shown, and where it is kept. Nothing here
// touches the page, so it is tested in Node (service/test/thread.test.mjs); home.js draws.
//
// A thread is { f, id, build, steps }: `f` the format below, `id` this conversation's own id on this device (not the
// service's), `build` the library build its first answer was written against, and `steps` the exchanges in order:
//   { q, title, html, token }   q the question; title and html the heading and body exactly as drawn, every quoted
//                               line already written out (its own text, meaning and reference), so an old thread
//                               shows the same verses after the library changes; token what the service signed for
//                               the answer (ask-service.js tokenOf), or null for an answer worked out on the device.
// It is kept in this tab only (sessionStorage), until the tab is closed or a new conversation is started. A crisis
// or abuse answer is never a step: it ends the thread on screen and is never kept.
// Each history entry of the thread holds { conv, step }: Back and Forward show exactly the first `step` exchanges.

export const FORMAT = 1;
export const KEY = 'ask-thread';

// A fresh id for a conversation on this device. Not a secret: it only tells this tab's history entries apart.
export function newId(rand = (n) => globalThis.crypto.getRandomValues(new Uint8Array(n))) {
  return 't' + [...rand(9)].map((b) => b.toString(36).padStart(2, '0')).join('');
}

export const newThread = (id, build) => ({ f: FORMAT, id, build: String(build || ''), steps: [] });

const isToken = (t) => t === null || (t && typeof t === 'object' && typeof t.q === 'string');
const isStep = (s) => s && typeof s.q === 'string' && typeof s.title === 'string' && typeof s.html === 'string' && isToken(s.token);

// A kept thread, or null when it is missing, from another format or not whole.
export function validThread(t) {
  return t && t.f === FORMAT && typeof t.id === 'string' && t.id && typeof t.build === 'string'
    && Array.isArray(t.steps) && t.steps.length > 0 && t.steps.every(isStep) ? t : null;
}

// The store. `get` returns sessionStorage, or throws (storage off: the thread then lives on the page only).
export function threadStore(get = () => globalThis.sessionStorage) {
  return {
    load() { try { return validThread(JSON.parse(get().getItem(KEY))); } catch (e) { return null; } },
    // false when it could not be kept (storage off or full); the page goes on with the thread it holds.
    save(t) { try { get().setItem(KEY, JSON.stringify(t)); return true; } catch (e) { return false; } },
    clear() { try { get().removeItem(KEY); } catch (e) { /* storage is off */ } },
  };
}

// The thread with `step` as its exchange number `at` (0-based): the exchanges after `at` belong to another branch and
// are dropped, as a new question after Back starts a branch from the exchange on screen.
export function withStep(t, at, step) {
  return { ...t, steps: [...t.steps.slice(0, at), step] };
}

// The tokens a follow-up asked under exchange `n` (1-based: the first n exchanges are on screen) carries, oldest first.
export const branchOf = (t, n) => (t ? t.steps.slice(0, n).map((s) => s.token).filter(Boolean) : []);

// How many exchanges a history entry shows of this thread, or 0 when it is not one of its entries.
export function stepOf(state, t) {
  if (!t || !state || state.conv !== t.id || !Number.isSafeInteger(state.step)) return 0;
  return state.step >= 1 && state.step <= t.steps.length ? state.step : 0;
}
