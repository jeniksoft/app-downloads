# Evidence scénářů Jarvise na jednom počítači

> Veřejný sanitizovaný snímek vytvořený **2026-12-02**. Jde o QA evidenci, nikoli o tvrzení připravenosti k vydání.

## Aktuální snímek

| Metrika | Hodnota |
| --- | ---: |
| Scénáře | 640 |
| PASS | 459 |
| Neproběhlo | 181 |
| Selhání | 0 |
| Neznámé | 0 |
| Ovlivněné změnou závislostí | 0 |
| Další položka scheduleru | `F450` |
| Otisk zdrojové revize | `7eff05473f575df2b94cb50bd0c356df93f54ccec0b36e01fb36aed32436fe26` |
| SHA-256 evidence ledgeru | `6412243bfeb8ae5b8edbb2786cd6c6d32387a57bcf4e9c4a0b46b41882547b78` |
| Zdrojová revize evidence ledgeru | `f10cb4775` |
| Vztah zdroje a evidence | zaznamenané rozšíření/změna katalogu; kanonická evidence zachována |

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
| `F90-F99` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F100-F109` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F110-F119` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F120-F129` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F130-F139` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F140-F149` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F150-F159` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F160-F169` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F170-F179` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F180-F189` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F190-F199` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F200-F209` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F210-F219` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F220-F229` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F230-F239` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F240-F249` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F250-F259` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F260-F269` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F270-F279` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F280-F289` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F290-F299` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F300-F309` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F310-F319` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F320-F329` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F330-F339` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F340-F349` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F350-F359` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F360-F369` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F370-F379` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F380-F389` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F390-F399` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F400-F409` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F410-F419` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F420-F429` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F430-F439` | 10 | 0 | 0 | 0 | 0 | PASS |
| `F440-F449` | 10 | 0 | 0 | 0 | 0 | PASS |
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
