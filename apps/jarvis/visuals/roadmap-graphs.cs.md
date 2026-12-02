# Grafy roadmapy Jarvise

Tato stránka je vstup pro omezené vykreslení veřejné roadmapy. Kanonický
`roadmap-editions.svg` zůstává jako zdrojový artefakt, ale jeho výška 60 797 px
a velikost 3,4 MB nejsou vložené do README. Stejný obsah je deterministicky
rozdělen na menší stránky, které GitHub umí zobrazit.

## Kompaktní přehled

![Přehled implementace Jarvise](implementation-overview.svg)

![Graf závislostí architektury Jarvise](architecture-map.svg)

![Kapitoly architektury Jarvise](architecture-chapters.svg)

![Historie pokroku Jarvise](progress-history.svg)

## Podrobná milestone evidence

![Matice milestone evidence Jarvise](milestone-evidence.svg)

[Otevřít matici milestone evidence přímo](milestone-evidence.svg).

## Celá roadmapa a historie edic

Každá stránka je samostatné SVG. Malý překryv mezi stránkami brání oříznutí
řádku na hranici stránky.

| Stránka | Vykreslený graf |
| --- | --- |
| 1 | [roadmap-editions-01.svg](roadmap-editions-01.svg) |
| 2 | [roadmap-editions-02.svg](roadmap-editions-02.svg) |
| 3 | [roadmap-editions-03.svg](roadmap-editions-03.svg) |
| 4 | [roadmap-editions-04.svg](roadmap-editions-04.svg) |
| 5 | [roadmap-editions-05.svg](roadmap-editions-05.svg) |
| 6 | [roadmap-editions-06.svg](roadmap-editions-06.svg) |
| 7 | [roadmap-editions-07.svg](roadmap-editions-07.svg) |
| 8 | [roadmap-editions-08.svg](roadmap-editions-08.svg) |

### Náhledy stránek

<details open>
<summary>Stránky 1–2</summary>

![Roadmapa, stránka 1](roadmap-editions-01.svg)

![Roadmapa, stránka 2](roadmap-editions-02.svg)
</details>

<details>
<summary>Stránky 3–4</summary>

![Roadmapa, stránka 3](roadmap-editions-03.svg)

![Roadmapa, stránka 4](roadmap-editions-04.svg)
</details>

<details>
<summary>Stránky 5–6</summary>

![Roadmapa, stránka 5](roadmap-editions-05.svg)

![Roadmapa, stránka 6](roadmap-editions-06.svg)
</details>

<details>
<summary>Stránky 7–8</summary>

![Roadmapa, stránka 7](roadmap-editions-07.svg)

![Roadmapa, stránka 8](roadmap-editions-08.svg)
</details>

## Obnovení

Po nahrazení kanonického SVG spusť z kořene repozitáře:

```powershell
python tools/split_jarvis_roadmap_svg.py
python tools/split_jarvis_roadmap_svg.py --check
```

Tato projekce zdrojové SVG nemaže ani nepřepisuje.
