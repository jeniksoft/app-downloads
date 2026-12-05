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

### Náhledy stránek

Tabulka výše je navigační index. Konkrétní část otevři přímo přes její odkaz;
nevkládáme všech 24 stran do náhledu, takže tento index zůstává rychlý.

## Obnovení

Po nahrazení kanonického SVG spusť z kořene repozitáře:

```powershell
python tools/split_jarvis_roadmap_svg.py
python tools/split_jarvis_roadmap_svg.py --check
```

Tato projekce zdrojové SVG nemaže ani nepřepisuje.
