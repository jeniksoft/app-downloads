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

### Page previews

<details open>
<summary>Pages 1–2</summary>

![Roadmap page 1](roadmap-editions-01.svg)

![Roadmap page 2](roadmap-editions-02.svg)
</details>

<details>
<summary>Pages 3–4</summary>

![Roadmap page 3](roadmap-editions-03.svg)

![Roadmap page 4](roadmap-editions-04.svg)
</details>

<details>
<summary>Pages 5–6</summary>

![Roadmap page 5](roadmap-editions-05.svg)

![Roadmap page 6](roadmap-editions-06.svg)
</details>

<details>
<summary>Pages 7–8</summary>

![Roadmap page 7](roadmap-editions-07.svg)

![Roadmap page 8](roadmap-editions-08.svg)
</details>

## Regeneration

From the repository root, regenerate the bounded pages after replacing the
canonical SVG:

```powershell
python tools/split_jarvis_roadmap_svg.py
python tools/split_jarvis_roadmap_svg.py --check
```

The source SVG is not deleted or rewritten by this projection.
