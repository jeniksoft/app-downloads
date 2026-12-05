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
| 1 | [roadmap-editions-01.svg](roadmap-editions-01.svg) |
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

### Page previews

The table above is the navigation index. Open a page directly when you need to
read a particular section; keeping all 24 pages out of the inline preview keeps
this index quick to load.

## Regeneration

From the repository root, regenerate the bounded pages after replacing the
canonical SVG:

```powershell
python tools/split_jarvis_roadmap_svg.py
python tools/split_jarvis_roadmap_svg.py --check
```

The source SVG is not deleted or rewritten by this projection.
