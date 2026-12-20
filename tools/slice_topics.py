#!/usr/bin/env python3
"""Slice large topic markdown files into GitHub-renderable parts.

GitHub renders markdown poorly above ~500 KB, so any topics/<slug>.md over
MAX_BYTES is split into topics/<slug>/part-001.md, part-002.md, ... (each
well under MAX_BYTES) and topics/<slug>.md becomes a small index linking to
every part. Content lines are preserved verbatim and in order; the only
additions are generated navigation headers/footers (wrapped in
<!-- slice:header --> markers) and a repeated table header when a part
starts mid-table (marked <!-- slice:table-header -->). Relative links one
level deep (](../papers/...) are deepened to ](../../papers/...).

Idempotent / auto-roll: re-running reassembles existing parts (stripping the
generated blocks), re-slices, regenerates the index, and repoints README
section-anchor links at the part containing each heading. So the append
workflow is: add rows to the part holding the target section (or the last
part), then run this script; it re-balances and rolls new parts as needed.

Usage: python3 tools/slice_topics.py [--check]
"""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOPICS = ROOT / "topics"
MAX_BYTES = 400_000      # hard ceiling per rendered file
TARGET_BYTES = 340_000   # content target per part (leaves room for nav)
TABLE_HEADER = "| Paper | Importance | arXiv | Authors | Published | Added | Summary |"
TABLE_SEP = "|---|---|---|---|---|---|---|"


def is_row(line):
    return line.startswith("| ") and "★" in line


def rows_hash(lines):
    h = hashlib.sha256()
    n = 0
    for line in lines:
        if is_row(line):
            h.update(line.encode())
            h.update(b"\n")
            n += 1
    return n, h.hexdigest()


def slugify(heading, seen):
    s = heading.lstrip("#").strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    s = s.replace(" ", "-")
    count = seen.get(s, 0)
    seen[s] = count + 1
    return s if count == 0 else f"{s}-{count}"


def strip_generated(lines):
    """Remove generated nav blocks / repeated table headers from a part."""
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if line.strip() in ("<!-- slice:header -->", "<!-- slice:footer -->"):
            end = "<!-- /slice:header -->" if "header" in line else "<!-- /slice:footer -->"
            while i < len(lines) and lines[i].strip() != end:
                i += 1
            i += 1  # skip end marker
            continue
        if line.strip() == "<!-- slice:table-header -->":
            i += 3  # marker + header + separator
            continue
        out.append(line)
        i += 1
    # undo link deepening so reassembly matches the original depth;
    # also drop blank lines at part boundaries (trimmed when sliced)
    out = [l.replace("](../../papers/", "](../papers/") for l in out]
    while out and not out[0].strip():
        out.pop(0)
    while out and not out[-1].strip():
        out.pop()
    return out


def load_topic(slug):
    """Return original content lines, from the flat file or existing parts."""
    parts_dir = TOPICS / slug
    if parts_dir.is_dir():
        lines = []
        for part in sorted(parts_dir.glob("part-*.md")):
            lines.extend(strip_generated(part.read_text().splitlines()))
        return lines
    return (TOPICS / f"{slug}.md").read_text().splitlines()


def chunk(lines):
    """Split lines into chunks <= TARGET_BYTES, preferring heading breaks."""
    chunks, cur, cur_bytes = [], [], 0
    for line in lines:
        b = len(line.encode()) + 1
        if cur and cur_bytes + b > TARGET_BYTES:
            cut = None
            acc = 0
            for j, l in enumerate(cur):
                if j and l.startswith("### ") and acc > TARGET_BYTES * 0.55:
                    cut = j
                acc += len(l.encode()) + 1
            if cut:
                chunks.append(cur[:cut])
                cur = cur[cut:]
                cur_bytes = sum(len(l.encode()) + 1 for l in cur)
            else:
                chunks.append(cur)
                cur, cur_bytes = [], 0
        cur.append(line)
        cur_bytes += b
    if cur:
        chunks.append(cur)
    return chunks


def title_and_intro(lines):
    title = next((l[2:].strip() for l in lines if l.startswith("# ")), "")
    intro = []
    started = False
    for line in lines:
        if line.startswith("# "):
            started = True
            continue
        if not started:
            continue
        if line.startswith("#") or line.startswith("|"):
            break
        if line.strip():
            intro.append(line.strip())
    return title, " ".join(intro)


def slice_topic(slug):
    lines = load_topic(slug)
    before_n, before_h = rows_hash(lines)
    total_bytes = sum(len(l.encode()) + 1 for l in lines)
    parts_dir = TOPICS / slug
    if total_bytes <= MAX_BYTES and not parts_dir.is_dir():
        return None
    title, intro = title_and_intro(lines)
    chunks = chunk(lines)
    parts_dir.mkdir(exist_ok=True)
    for old in parts_dir.glob("part-*.md"):
        old.unlink()

    seen, anchor_part = {}, {}
    part_meta = []
    for idx, ch in enumerate(chunks, 1):
        # anchor in the original file -> (part, anchor within that part);
        # duplicate headings lose their -1/-2 suffix when split across parts
        local_seen = {}
        if idx > 1:
            slugify(f"# {title} — part {idx} of {len(chunks)}", local_seen)
        for line in ch:
            if line.startswith("#"):
                anchor_part[slugify(line, seen)] = (idx, slugify(line, local_seen))
        rows = [l for l in ch if is_row(l)]
        sections = [l.lstrip("#").strip() for l in ch if l.startswith("### ")]
        first = rows[0].split("|")[1].strip()[:80] if rows else ""
        part_meta.append((idx, len(rows), sections, first))

        nav = [f"[← Index](../{slug}.md)"]
        if idx > 1:
            nav.append(f"[← Part {idx-1:03d}](part-{idx-1:03d}.md)")
        if idx < len(chunks):
            nav.append(f"[Part {idx+1:03d} →](part-{idx+1:03d}.md)")
        header = ["<!-- slice:header -->"]
        if idx > 1:
            header.append(f"# {title} — part {idx} of {len(chunks)}")
            header.append("")
        header += [" · ".join(nav), "", "<!-- /slice:header -->"]
        body = [l.replace("](../papers/", "](../../papers/") for l in ch]
        while body and not body[0].strip():
            body.pop(0)
        while body and not body[-1].strip():
            body.pop()
        if body and is_row(body[0]):
            body = ["<!-- slice:table-header -->", TABLE_HEADER, TABLE_SEP] + body
        footer = ["", "<!-- slice:footer -->", "", " · ".join(nav),
                  "<!-- /slice:footer -->"]
        text = "\n".join(header + body + footer) + "\n"
        assert len(text.encode()) <= MAX_BYTES, (slug, idx, len(text.encode()))
        (parts_dir / f"part-{idx:03d}.md").write_text(text)

    idx_lines = [f"# {title}", ""]
    if intro:
        idx_lines += [intro, ""]
    idx_lines += [
        f"This topic is sliced into {len(chunks)} parts so GitHub can render "
        f"it ({before_n:,} papers total). Parts are in reading order; add new "
        f"rows to the part holding the target section, then run "
        f"`python3 tools/slice_topics.py` to re-balance.",
        "",
        "## Contents",
        "",
        "| Part | Papers | Contents |",
        "|---|---:|---|",
    ]
    for idx, nrows, sections, first in part_meta:
        if sections:
            desc = "; ".join(sections[:4])
            if len(sections) > 4:
                desc += f"; +{len(sections)-4} more sections"
        elif first:
            desc = f"from “{first}…”"
        else:
            desc = ""
        desc = desc.replace("|", "\\|")
        idx_lines.append(
            f"| [Part {idx:03d}]({slug}/part-{idx:03d}.md) | {nrows:,} | {desc} |")
    idx_lines.append("")
    (TOPICS / f"{slug}.md").write_text("\n".join(idx_lines))

    after_n, after_h = rows_hash(load_topic(slug))
    assert (before_n, before_h) == (after_n, after_h), (slug, before_n, after_n)
    return {
        "slug": slug, "bytes_before": total_bytes, "parts": len(chunks),
        "rows": before_n, "hash": before_h, "anchor_part": anchor_part,
        "largest_part": max(p.stat().st_size for p in parts_dir.glob("part-*.md")),
    }


def rewrite_readme(results):
    readme = ROOT / "README.md"
    text = readme.read_text()
    changed = 0
    for r in results:
        slug = r["slug"]
        def repl(m, slug=slug, r=r):
            nonlocal changed
            anchor = m.group(1)
            hit = r["anchor_part"].get(anchor)
            if hit is None:
                return m.group(0)
            part, local_anchor = hit
            changed += 1
            return f"topics/{slug}/part-{part:03d}.md#{local_anchor}"
        text = re.sub(rf"topics/{re.escape(slug)}\.md#([a-z0-9\-]+)", repl, text)
    readme.write_text(text)
    return changed


def main():
    slugs = sorted(p.stem for p in TOPICS.glob("*.md"))
    if "--check" in sys.argv:
        bad = [(str(p.relative_to(ROOT)), p.stat().st_size)
               for p in sorted(TOPICS.rglob("*.md"))
               if p.stat().st_size > MAX_BYTES]
        total = sum(rows_hash(load_topic(s))[0] for s in slugs)
        print(f"total papers: {total:,}")
        print("oversize:", bad or "none")
        return 1 if bad else 0
    results = []
    for slug in slugs:
        r = slice_topic(slug)
        if r:
            results.append(r)
            print(f"{slug}: {r['bytes_before']:,}B -> {r['parts']} parts, "
                  f"largest {r['largest_part']:,}B, {r['rows']:,} rows, "
                  f"row-hash {r['hash'][:12]} verified")
    print(f"README anchor links repointed: {rewrite_readme(results)}")
    total = sum(rows_hash(load_topic(s))[0] for s in slugs)
    print(f"total papers: {total:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
