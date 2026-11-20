# The picker's step

Used only when one model chooses the lines and a second writes the answer (the service's `picker+writer`
mode, its default). Everything below the line is given to the first model word for word, after the guide's
rules and the library pack. The writer then sees the rules and only the lines chosen here. Change it here and
nowhere else; like the rules, every change is read by a second reader and measured on the question set.

---

This step does not write the answer. Read the person's message, with any earlier turns of the visit, and
choose what the answer will stand on.

Reply in exactly one of these shapes, with nothing before or after it. Each label starts its own line.

```
KIND: answer
LINES: up to three line numbers from the pack, the best first, separated by commas
SAYING: one saying number such as s12, or none
```

The bounds in the rules decide the other kinds, which are written exactly as the rules give them: `KIND:
crisis` alone; `KIND: unclear` with its `ASK:` line; `KIND: off-topic` with its `SAY:` line.

Choose lines whose meaning bears on this person's question. A line that only shares a word with the
question does not bear on it. Where two lines fit equally, take them from different texts. A saying goes in
only when it truly fits. If nothing fits well, give the nearest line alone, and the writer will say how it
falls short.
