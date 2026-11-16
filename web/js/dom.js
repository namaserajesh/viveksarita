// What the page scripts share: making an element, and an address inside the site.

const main = document.getElementById('main');
export const root = main.dataset.root || '';                  // the way from this page to the top of the site
export const explicit = main.hasAttribute('data-explicit');   // the preview host needs index.html named in every folder address

// el('a', { href, class, text }, ...children): an attribute that is false or missing is left off, true is written bare.
export const el = (tag, attrs = {}, ...kids) => {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === 'text') node.textContent = v; else if (v !== false && v != null) node.setAttribute(k, v === true ? '' : v);
  }
  node.append(...kids.filter((k) => k != null));
  return node;
};

// An address inside the site, from the folder this page is in. `d` is the data file the address came
// from; it lists the pages the build wrote, so a link to one it did not write is marked, and the site
// script says so instead of opening a missing page.
export function address(d, path) {
  const [folder, frag] = path.split('#');
  return { href: (root + folder + (explicit ? 'index.html' : '') + (frag ? '#' + frag : '')) || './', soon: !d.built.includes(folder) };
}
export const link = (d, path, text, cls) => { const a = address(d, path); return el('a', { href: a.href, class: cls, 'data-soon': a.soon, text }); };
