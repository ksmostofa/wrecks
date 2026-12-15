# wrecks

A calibrated sweep across the UK Admiralty (`103,244` records) and Irish INFOMAR (`608` surveyed wrecks) seabed archives.

**Result:** **7 newly linked unnamed shipwrecks** with zero prior attribution found across UKHO, INFOMAR, county/national Historic Environment Records, Wrecksite, and GitHub — plus a **size audit flagging 19 physically inconsistent U-boat labels**, led by a `91 × 15 m` cargo steamer charted as a `67 m` German U-boat `11.2 km` from the real submarine.

---

## 1. Seven newly linked shipwrecks

Every match pairs an unnamed surveyed wreck with a named historical loss whose own record says *"not located"* or *"deleted"*, verified by size, position, random-shift null calibration, and a manual prior-attribution check ([`IDENTIFICATIONS.md`](IDENTIFICATIONS.md)).

| Ship | Lost | Surveyed Wreck | Distance | Size (Wreck vs. Ship) | Chance *p* |
|---|---|---|---:|---:|---:|
| **SS *Etna*** (Swedish steamer) | 1954 · Little Minch | UKHO `100483` (2020, 2 m) | 0.20 km | 57.8 m (on side, 12.5 m high) | `0.00001` |
| **HMS *Loch Alsh*** (minesweeper) | 1942 · off Skegness | UKHO `94769` (2019, 1 m) | 0.17 km | 40.0 vs. 42.7 m | `0.00086` |
| **FV *Estornino*** (trawler) | 1996 · Celtic Sea | INFOMAR `GSI#649` (2025) | 0.51 km | 41.7 vs. 40.2 m | `0.0010` |
| **SS *Robert Adamson*** (steamer, *UB-16*) | 1916 · off Suffolk | UKHO `10234` (2019, 2 m) | 0.26 km | 97.2 vs. 102.1 m (9.7 m high) | `0.0063` |
| **SS *Cottingham*** (coaster, *U-24*) | 1915 · SW of Lundy | UKHO `60449` (2001) | 0.35 km | 50.0 vs. 50.3 m | `0.0078` |
| **HMS *Achilles II*** (minesweeper, *UC-4*) | 1918 · off Suffolk | UKHO `10229` (2019, 2 m) | 0.35 km | 35.5 vs. 35.7 m (4.8 m high) | `0.0086` |
| **SS *Westbury*** (steamer) | 1917 · off Fastnet | INFOMAR `GSI#371` (50 cm) | 1.30 km | 100.0 vs. 97.6 m | `0.02–0.04` |

> **Claim ceiling:** These are **leading surveyed candidates**, not diver-confirmed identifications. Definitive ship identity requires physical inspection (bell, nameplate, or builder's plate). Exact seabed coordinates are omitted from this summary for heritage protection; wrecks over 100 years old in Irish waters are protected under the National Monuments Acts.

### SS *Westbury* (1917) — INFOMAR 50 cm multibeam (`GSI#371`)

Correcting the master's *"8 miles SE of Fastnet"* for 1917 magnetic north lands `1.3 km` from an unnamed `100 × 20 m` hull (*Westbury* was `97.6 m`). Full dossier & null check: [`results/westbury.md`](results/westbury.md).

![SS Westbury candidate in INFOMAR 50 cm sonar](figures/westbury.png)

### SS *Robert Adamson* (1916) & HMS *Achilles II* (1918) — UKHO 2 m multibeam (`HI1584`)

Two WWI losses lying `820 m` apart off Orfordness, both deleted from Admiralty charts in 1931. *Robert Adamson* (`97.2 m` hull, torpedoed by *UB-16*) sits snapped amidships inside a deep tidal scour trough `0.26 km` from four converging fixes; *Achilles II* (`35.5 m` minesweeper, mined by *UC-4*) rests upright `0.35 km` from her loss position.

![SS Robert Adamson in UKHO 2 m 3D multibeam](figures/robert-adamson-3d.png)

![SS Robert Adamson horizontal top-down relief](figures/robert-adamson-2d.png)

![HMS Achilles II in UKHO 2 m 3D multibeam](figures/achilles-ii-3d.png)

---

## 2. The fake U-boat on the charts (19-submarine audit)

Auditing all `121` hedged submarine entries in UKHO (`"U-xx (POSSIBLY/PROBABLY)"`, `69` with measured sonar dimensions) flags **19 wrecks that are physically incompatible with the named submarine** — longer than `1.3×` the boat's built length or wider than `12 m` (the largest WWI/WWII U-boat beam was `~7.6 m`).

The cleanest example lies off Cork:
- **Charted as `"U58 (POSSIBLY)"` (`UKHO 62757` / INFOMAR `GSI#331`):** resurveyed in 2024 at **`91 × 15 m`** (`96.5 × 16.5 m` in INFOMAR) — a large cargo steamer hull, not a `67.4 × 6.4 m` submarine.
- **The real SM *U-58* (`UKHO 11428` / INFOMAR `GSI#290`):** surveyed in 2010 at **`64.5 × 7.5 m`**, **`11.2 km` away**. Both chart entries trace back to a single 2003 diver fax.

![UKHO 62757 cargo steamer wrongly labeled U58 (possibly)](figures/u58-mislabel.png)

![Real SM U-58 (UKHO 11428 / GSI#290) 11.2 km away](figures/u58-real.png)

Full 19-wreck table (including `"UC 49 (probably)"` on a `104 × 16 m` hull for a `52.7 m` boat, and `"U 1024 (probably)"` on a `150 m` hull for a `67.1 m` boat): [`results/submarine_audit.md`](results/submarine_audit.md).

---

## 3. Calibration & how wrong WWI navigators were

Instead of trusting single-case distances, we tested the matching rule two ways:
1. **Random-shift displacement null (`analysis/uk_sweep.py`):** randomly displacing all loss positions measures how often matches happen by chance. Top-bin matches (including *Etna*, *Loch Alsh*, *Robert Adamson*) calibrate to **92% empirical precision** ([`results/uk_sweep.md`](results/uk_sweep.md)).
2. **92-wreck WWI magnetic-north benchmark:** grading `92` known WWI *"miles from lighthouse"* loss reports against their confirmed wrecks under historical 1914–1918 geomagnetic declination shows ~3 in 4 masters reported magnetic bearings, with a median error of `5.6 km` (landing within `2 km` only `18.5%` of the time).

![92-wreck WWI navigator bearing error calibration](figures/navigator-error.png)

We also ran an independent check of [`byrohan/Vetamore`](https://github.com/byrohan/Vetamore) under the same displacement null — the 1917 magnetic-field physics reproduces (`1.11 km` bearing gap, `GSI#551` nearest). Notes & script: [`results/peer_review.md`](results/peer_review.md) and [`analysis/vedamore_check.py`](analysis/vedamore_check.py).

---

## Reproduce

Download the public UKHO ADMIRALTY Wrecks archive (`Wrecks.txt`, OGL v3.0) and INFOMAR Shipwrecks shapefile (CC BY 4.0), then run:

```bash
python3 -I analysis/uk_sweep.py <Wrecks.txt>
python3 -I analysis/submarine_audit.py <Wrecks.txt> <INFOMAR_shapefile_stem>
python3 -I analysis/westbury_verify.py
```

---

## Data credits

- **UKHO ADMIRALTY Wrecks & Seabed Mapping (`HI1584` 2 m bathymetry):** Contains public sector information © Crown copyright, licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
- **INFOMAR Shipwrecks & multibeam sonar (`GSI#371`, `GSI#331`, `GSI#290`):** © Geological Survey Ireland and Marine Institute, [INFOMAR](https://www.infomar.ie/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
