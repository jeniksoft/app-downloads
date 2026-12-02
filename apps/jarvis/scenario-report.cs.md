# Evidence scénářů Jarvise na jednom počítači

> Veřejný sanitizovaný snímek vytvořený **2026-12-02**. Jde o QA evidenci, nikoli o tvrzení připravenosti k vydání.

## Aktuální snímek

| Metrika | Hodnota |
| --- | ---: |
| Scénáře | 640 |
| PASS | 103 |
| Neproběhlo | 537 |
| Selhání | 0 |
| Neznámé | 0 |
| Ovlivněné změnou závislostí | 0 |
| Další položka scheduleru | `F94` |
| Otisk zdrojové revize | `e350e38a0813fb6f6abf15895acb977e8005ef83333e606c38fa5ead142b77f5` |

Scénář je PASS až po ověření route, result, durable events nebo receipt, skutečného účinku cíle, read-backu a sémantické kontroly. U scénářů s modelem je průchod cloudovým modelem pouze předběžný: stejný scénář musí projít i lokální cestou. Lokální běh zůstává povinnou kompatibilitní cestou.

## Bloky po deseti scénářích

| Blok | PASS | Neproběhlo | Selhání | Neznámé | Ovlivněno | Stav bloku |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `F00-F09` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F10-F19` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F20-F29` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F30-F39` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F40-F49` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F50-F59` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F60-F69` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F70-F79` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F80-F89` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F90-F99` | 4 | 6 | 0 | 0 | 0 | NEPROBĚHLO |
| `F100-F109` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F110-F119` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F120-F129` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F130-F139` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F140-F149` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F150-F159` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F160-F169` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F170-F179` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F180-F189` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F190-F199` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F200-F209` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F210-F219` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F220-F229` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F230-F239` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F240-F249` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F250-F259` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F260-F269` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F270-F279` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F280-F289` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F290-F299` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F300-F309` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F310-F319` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F320-F329` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F330-F339` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F340-F349` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F350-F359` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F360-F369` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F370-F379` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F380-F389` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F390-F399` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F400-F409` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F410-F419` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F420-F429` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F430-F439` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F440-F449` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F450-F459` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F460-F469` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F470-F479` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F480-F489` | 9 | 1 | 0 | 0 | 0 | NEPROBĚHLO |
| `F500-F509` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F510-F519` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F520-F529` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F530-F539` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F540-F549` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F550-F559` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F560-F569` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F570-F579` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F580-F589` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F590-F599` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F600-F609` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F610-F619` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F620-F629` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F630-F639` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |
| `F640-F649` | 0 | 10 | 0 | 0 | 0 | NEPROBĚHLO |

## Pravidlo opakování

PASS blok se neopakuje jen proto, že se testuje nový blok. Opakuj ho pouze při změně jeho kódu, runtime, modelové/providerové cesty, předpokladů hosta, kontraktu důkazů nebo jiného zaznamenaného otisku závislostí. Ovlivněný blok se nejdřív označí jako OVlivněno a na PASS se vrátí až po čerstvém důkazu.

## Evidence a aktualizace

Strojový zdroj je [`scenario-status.json`](scenario-status.json) a vizuální mapa [`scenario-map.svg`](visuals/scenario-map.svg). Po každém ověřeném bloku nebo změně závislosti report obnov `python tools/generate_jarvis_scenario_report.py --as-of YYYY-MM-DD` a v CI spusť kontrolní režim. Zadání, cesty hosta, výstup modelu a soukromá místa důkazů se záměrně nezveřejňují.
