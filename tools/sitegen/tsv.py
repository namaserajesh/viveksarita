"""Reads our tab-separated data files for the site builder (sitegen.model), the graph builder (build_graph.py) and
the layout builder (build_layout.py), so all of them refuse a malformed row the same way. Standard library only."""
import os


class BuildError(Exception):
    """A problem in the inputs that must stop the build."""


def tsv_rows(path, header):
    """The header-checked data rows of one of our tab-separated files, as (the row's 1-based line number in the file,
    its cells). Comment lines (#) and blank lines are skipped. Every row must have exactly as many columns as the
    header, an empty last column included (its trailing tab stays): a stray tab inside a text would otherwise cut the
    text short, or move the next words into a column the loader never reads, and the cut text could still pass the
    loader's later checks; and a tab turned into a space would merge two columns into one without a word."""
    name = os.path.basename(path)
    rows = [(n, line.rstrip('\n').split('\t')) for n, line in enumerate(open(path, encoding='utf-8'), 1)
            if line.strip() and not line.startswith('#')]
    if not rows:
        raise BuildError(f'{name}: no header row (the file holds only comments)')
    if rows[0][1] != header:
        raise BuildError(f'{name}: unexpected header {rows[0][1]}')
    for n, cells in rows[1:]:
        if len(cells) != len(header):
            raise BuildError(f'{name} line {n}: {len(cells)} columns; a row needs exactly {len(header)}, tab-separated')
    return rows[1:]
