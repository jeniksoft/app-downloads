# Jarvis roadmap graphs

This page is the bounded rendering entry point for the public roadmap. The
canonical `roadmap-editions.svg` is retained as a provenance artifact, but its
60,797 px height and 3.4 MB payload are not embedded in the README. The same
content is split deterministically into smaller pages so GitHub can render it.

## Compact overview

![Jarvis implementation overview](implementation-overview.svg)

![Jarvis architecture dependency graph](architecture-map.svg)

![Jarvis architecture chapters](architecture-chapters.svg)

![Jarvis progress history](progress-history.svg)

## Detailed milestone evidence

![Jarvis milestone evidence matrix](milestone-evidence.svg)

[Open the milestone evidence matrix directly](milestone-evidence.svg).

## Full roadmap and edition history

Each page is a self-contained SVG. The small overlap between pages prevents a
row at a page boundary from being clipped.

| Page | Rendered graph |
| --- | --- |
+| 1 | [roadmap-editions-01.svg](roadmap-editions-01.svg) |
| 2 | [roadmap-editions-02.svg](roadmap-editions-02.svg) |
| 3 | [roadmap-editions-03.svg](roadmap-editions-03.svg) |
| 4 | [roadmap-editions-04.svg](roadmap-editions-04.svg) |
| 5 | [roadmap-editions-05.svg](roadmap-editions-05.svg) |
| 6 | [roadmap-editions-06.svg](roadmap-editions-06.svg) |
| 7 | [roadmap-editions-07.svg](roadmap-editions-07.svg) |
| 8 | [roadmap-editions-08.svg](roadmap-editions-08.svg) |
| 9 | [roadmap-editions-09.svg](roadmap-editions-09.svg) |
| 10 | [roadmap-editions-10.svg](roadmap-editions-10.svg) |
| 11 | [roadmap-editions-11.svg](roadmap-editions-11.svg) |
| 12 | [roadmap-editions-12.svg](roadmap-editions-12.svg) |
| 13 | [roadmap-editions-13.svg](roadmap-editions-13.svg) |
| 14 | [roadmap-editions-14.svg](roadmap-editions-14.svg) |
| 15 | [roadmap-editions-15.svg](roadmap-editions-15.svg) |
| 16 | [roadmap-editions-16.svg](roadmap-editions-16.svg) |
| 17 | [roadmap-editions-17.svg](roadmap-editions-17.svg) |
| 18 | [roadmap-editions-18.svg](roadmap-editions-18.svg) |
| 19 | [roadmap-editions-19.svg](roadmap-editions-19.svg) |
| 20 | [roadmap-editions-20.svg](roadmap-editions-20.svg) |
| 21 | [roadmap-editions-21.svg](roadmap-editions-21.svg) |
| 22 | [roadmap-editions-22.svg](roadmap-editions-22.svg) |
| 23 | [roadmap-editions-23.svg](roadmap-editions-23.svg) |
| 24 | [roadmap-editions-24.svg](roadmap-editions-24.svg) |
| 25 | [roadmap-editions-25.svg](roadmap-editions-25.svg) |
| 26 | [roadmap-editions-26.svg](roadmap-editions-26.svg) |
| 27 | [roadmap-editions-27.svg](roadmap-editions-27.svg) |
| 28 | [roadmap-editions-28.svg](roadmap-editions-28.svg) |
| 29 | [roadmap-editions-29.svg](roadmap-editions-29.svg) |
| 30 | [roadmap-editions-30.svg](roadmap-editions-30.svg) |
| 31 | [roadmap-editions-31.svg](roadmap-editions-31.svg) |
| 32 | [roadmap-editions-32.svg](roadmap-editions-32.svg) |
| 33 | [roadmap-editions-33.svg](roadmap-editions-33.svg) |
| 34 | [roadmap-editions-34.svg](roadmap-editions-34.svg) |
| 35 | [roadmap-editions-35.svg](roadmap-editions-35.svg) |
| 36 | [roadmap-editions-36.svg](roadmap-editions-36.svg) |
| 37 | [roadmap-editions-37.svg](roadmap-editions-37.svg) |
| 38 | [roadmap-editions-38.svg](roadmap-editions-38.svg) |
| 39 | [roadmap-editions-39.svg](roadmap-editions-39.svg) |
| 40 | [roadmap-editions-40.svg](roadmap-editions-40.svg) |
| 41 | [roadmap-editions-41.svg](roadmap-editions-41.svg) |
| 42 | [roadmap-editions-42.svg](roadmap-editions-42.svg) |
| 43 | [roadmap-editions-43.svg](roadmap-editions-43.svg) |
| 44 | [roadmap-editions-44.svg](roadmap-editions-44.svg) |
| 45 | [roadmap-editions-45.svg](roadmap-editions-45.svg) |
| 46 | [roadmap-editions-46.svg](roadmap-editions-46.svg) |
| 47 | [roadmap-editions-47.svg](roadmap-editions-47.svg) |
| 48 | [roadmap-editions-48.svg](roadmap-editions-48.svg) |
| 49 | [roadmap-editions-49.svg](roadmap-editions-49.svg) |
| 50 | [roadmap-editions-50.svg](roadmap-editions-50.svg) |
| 51 | [roadmap-editions-51.svg](roadmap-editions-51.svg) |
| 52 | [roadmap-editions-52.svg](roadmap-editions-52.svg) |
| 53 | [roadmap-editions-53.svg](roadmap-editions-53.svg) |
| 54 | [roadmap-editions-54.svg](roadmap-editions-54.svg) |
| 55 | [roadmap-editions-55.svg](roadmap-editions-55.svg) |
| 56 | [roadmap-editions-56.svg](roadmap-editions-56.svg) |
| 57 | [roadmap-editions-57.svg](roadmap-editions-57.svg) |
| 58 | [roadmap-editions-58.svg](roadmap-editions-58.svg) |
| 59 | [roadmap-editions-59.svg](roadmap-editions-59.svg) |
| 60 | [roadmap-editions-60.svg](roadmap-editions-60.svg) |
| 61 | [roadmap-editions-61.svg](roadmap-editions-61.svg) |

### Page previews

The table above is the navigation index. Open a page directly when you need to
read a particular section; keeping all 61 pages out of the inline preview keeps
this index quick to load.

For full-width reading, use the Markdown preview below. GitHub's standalone SVG
viewer caps the file preview at 600 px, while this page can use the available
document width.

![Roadmap page 8, full-width preview](roadmap-editions-08.svg)

## Regeneration

From the repository root, regenerate the bounded pages after replacing the
canonical SVG:

```powershell
python tools/split_jarvis_roadmap_svg.py
python tools/split_jarvis_roadmap_svg.py --check
```

The source SVG is not deleted or rewritten by this projection.
