# ai-papers — agent notes

## Layout

- `README.md` — topic index with per-section links and counts.
- `topics/<slug>.md` — one file per topic. Small topics hold their table
  directly; large topics are sliced (see below) and this file is their index.
- `topics/<slug>/part-NNN.md` — slices of a large topic, in reading order,
  each with prev/next/index navigation.
- `papers/` — PDFs, kebab-case filename with arXiv ID.
- `tools/slice_topics.py` — the slicer (see below).

## Slicing (GitHub rendering)

GitHub renders markdown poorly above ~500 KB, so every rendered file stays
under 400 KB. `foundational`, `harnesses`, `post-training`, `pre-training`,
`model-compression`, and `quantization` are sliced into
`topics/<slug>/part-NNN.md` parts (~340 KB each) with `topics/<slug>.md` as
the contents index.

Adding papers to a sliced topic: insert the row in the part holding the
target section (reading order: Importance first, then foundational-before-
recent), update the counts in `README.md`, then run:

```
python3 tools/slice_topics.py          # re-balance / roll new parts, fix links
python3 tools/slice_topics.py --check  # total count + no oversize files
```

The script is idempotent, preserves every row verbatim and in order
(row-hash verified before/after), regenerates indexes, and repoints README
section-anchor links at the part containing each heading. Never hand-edit
the generated index contents table or the `<!-- slice:... -->` navigation
blocks in parts; edit rows/sections and re-run the script. If a flat topic
grows past 400 KB, the same script slices it automatically.
