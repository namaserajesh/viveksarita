"""One drawn mark for each area of life and each text: what a box shows beside its name.

Every mark is drawn here, by hand, on a 48 by 48 grid in one line weight, with no fill: the same line as the
thread that runs down every page. An area's mark carries the site's own sign, a ring on a thread, at the
point the area is about (the calm end of a restless line, the top of the steps, the ring that has left the
circle). A text's mark is one object from its own story. A mark is never the only name of a thing: it sits
beside the written name and is hidden from a screen reader.
"""

NODE = '<circle class="ic-node" cx="{x}" cy="{y}" r="3.2"/>'


def _node(x, y):
    return NODE.format(x=x, y=y)


AREAS = {
    # A restless line that settles, and the ring at its still end.
    'mind': '<path d="M5 24C7.5 9 11.5 9 14 24s6 13 8.5 0 5-8 7 0 3.5 4 5 0h1.5"/>' + _node(40, 24),
    # Two rings and the thread between them.
    'relationships': '<path d="M14.2 27.600C18 13 30 13 33.8 27.6"/>' + _node(13, 31) + _node(35, 31),
    # Steps, and the ring at the top.
    'career': '<path d="M6 39h9v-8h9v-8h9v-8h4.8"/>' + _node(41, 15),
    # A stack of coins; the ring is the top coin's center.
    'money': ('<ellipse cx="24" cy="14" rx="13" ry="5.5"/><path d="M11 14v20c0 3 5.8 5.5 13 5.500s13-2.5 13-5.500V14"/>'
              '<path d="M11 20.700c0 3 5.8 5.5 13 5.500s13-2.5 13-5.500M11 27.400c0 3 5.8 5.5 13 5.500s13-2.5 13-5.5"/>'),
    # One ring ahead, and the threads to those who follow.
    'leadership': ('<path d="M22.3 12.7 10 37M24 13.200V37M25.7 12.7 38 37"/>'
                   '<circle class="ic-dot" cx="10" cy="39" r="1.6"/><circle class="ic-dot" cx="24" cy="39" r="1.6"/><circle class="ic-dot" cx="38" cy="39" r="1.6"/>') + _node(24, 10),
    # What is sent out comes round to the one who sent it.
    'karma': '<path d="M36.7 18.1A14 14 0 1 0 36.7 29.9M32.4 32.4l4.3-2.5.9 4.9"/>' + _node(38.5, 24),
    # A day's arc over the horizon: a start, and the ring where it sets.
    'life-and-death': '<path d="M3 36h2.6M8 36A16 16 0 0 1 39.7 32.8M43.4 36H45"/><circle class="ic-dot" cx="8" cy="36" r="1.6"/>' + _node(40, 36),
    # The circle is open, and the ring has risen out of it.
    'moksha': ('<path d="M30.5 18.5A12 12 0 1 1 17.5 18.5"/>'
               '<circle class="ic-dot" cx="24" cy="29.5" r="1.1"/><circle class="ic-dot" cx="24" cy="24.5" r="1.1"/><circle class="ic-dot" cx="24" cy="19.5" r="1.1"/>') + _node(24, 9),
}

# A text's mark, by name; the registry (docs/texts.json) says which mark each text wears.
TEXT_MARKS = {
    # The chariot wheel: the teaching is given from a chariot.
    'chariot-wheel': ('<circle cx="24" cy="24" r="16"/><circle cx="24" cy="24" r="3.5"/>'
             '<path d="M24 8v12.500M24 27.500V40M8 24h12.500M27.5 24H40M12.7 12.700l8.8 8.800M26.5 26.500l8.8 8.800M35.3 12.700l-8.8 8.800M21.5 26.500l-8.8 8.8"/>'),
    # The flute: Krishna's last teaching to his friend.
    'flute': ('<g transform="rotate(-35 24 24)"><rect x="3" y="20.5" width="42" height="7" rx="3.5"/>'
                '<circle class="ic-dot" cx="12" cy="24" r="1.4"/><circle class="ic-dot" cx="23" cy="24" r="1.4"/><circle class="ic-dot" cx="29" cy="24" r="1.4"/><circle class="ic-dot" cx="35" cy="24" r="1.4"/></g>'),
    # The bow and the arrow.
    'bow': '<path d="M15 6c17 5 17 31 0 36M15 6v36M5 24h36M35 18.500l6 5.5-6 5.5"/>',
    # The fire on the altar.
    'altar-fire': ('<path d="M24 5c0 7 11 11.5 11 21a11 11 0 0 1-22 0c0-4.5 2.7-6.5 4-10 2 2 2.5 4 2.5 6C22 17 24 12 24 5Z"/>'
              '<path d="M9 42h30"/>'),
    # A palm leaf of a manuscript, with its two string holes: a book of maxims.
    'palm-leaf': ('<rect x="4" y="16" width="40" height="16" rx="2.5"/><circle cx="13.5" cy="24" r="1.9"/><circle cx="34.5" cy="24" r="1.9"/>'
                 '<path d="M19 21.500h10M19 26.500h10"/>'),
    # The lamp that burns through the night of counsel.
    'lamp': ('<path d="M7 27h34c0 8-7.5 13-17 13S7 35 7 27Z"/>'
               '<path d="M24 7c0 4.5 5.5 6.5 5.5 11.500a5.5 5.5 0 0 1-11 0C18.5 13.5 24 11.5 24 7Z"/>'),
    # The peacock feather Krishna wears.
    'peacock-feather': ('<path d="M24 4c11 6 13 19 0 28C11 23 13 10 24 4Z"/><ellipse cx="24" cy="18" rx="4.5" ry="6"/>'
                '<circle class="ic-dot" cx="24" cy="19" r="1.6"/><path d="M24 32v12"/>'),
    # The fort and its gate: a treatise on rule.
    'fort': '<path d="M7 41V16h6.500v5H20v-5h8v5h6.500v-5H41v25ZM19.5 41v-8a4.5 4.5 0 0 1 9 0v8"/>',
    # The sage seated in stillness.
    'seated-sage': ('<circle cx="24" cy="11" r="4.5"/><path d="M24 18c-5.5 0-8.5 5.5-9.5 13M24 18c5.5 0 8.5 5.5 9.5 13"/>'
                     '<path d="M6 36c6-6 30-6 36 0-6 6-30 6-36 0Z"/>'),
}

# A box whose area or text has no mark of its own yet wears the site's sign: a ring on a thread.
PLAIN = '<path d="M5 24h15.800M27.2 24H43"/>' + _node(24, 24)


def _svg(inner, cls):
    return f'<svg class="ic {cls}" viewBox="0 0 48 48" width="48" height="48" aria-hidden="true" focusable="false">{inner}</svg>'


def area(area_id, cls='ic-area'):
    return _svg(AREAS.get(area_id, PLAIN), cls)


def text(text_id, cls='ic-text'):
    from . import texts
    name = texts.ICON.get(text_id)
    return _svg(TEXT_MARKS[name] if name else PLAIN, cls)
