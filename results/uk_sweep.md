# UK + Irish waters sweep: UKHO's unnamed surveyed wrecks vs its own never-found named losses

**Status:** method result and an unverified shortlist. **Nothing here is claimed as a discovery.** Checked 2026-12-15.

## What it does
`sweep.py` takes every UKHO record in 48–62°N, 15°W–4°E (from the 103,244-record Wrecks.txt, OGL v3):
- **2,981 targets:** unnamed, not-dead wrecks with a sonar length of 30 m or more.
- **2,584 losses:** named, dated losses with no sonar record, not lifted, and never found under that name.

It scores every position each loss record states (charted, quoted lat/long, and "N miles <point> of <landmark>" read four ways with IGRF declination) against size-compatible targets (length ratio 0.72–1.25). The chance of a coincidence comes from the local density of such targets.

The **displacement null** reruns the whole sweep 5 times, each time with every loss shifted by one random 10–25 km vector, to count how many matches luck alone produces.

```bash
python -I sweep.py <Wrecks.txt> pairs.json 5   # ~40 s on a laptop
```

## Result: the signal is real in aggregate

| chance p ≤ | real pairs | null mean | expected true | precision |
|---|---|---|---|---|
| 0.001 | 19 | 1.6 | 17.4 | 0.92 |
| 0.005 | 34 | 6.4 | 27.6 | 0.81 |
| 0.01 | 51 | 14.4 | 36.6 | 0.72 |
| 0.02 | 81 | 31.4 | 49.6 | 0.61 |
| 0.05 | 136 | 67.2 | 68.8 | 0.51 |

## But almost none of it is new
Of the 450 pairs:
- 296 have an attribution in the wreck's own UKHO text ("possibly …", "probably …").
- 88 more have a cross-reference, a "located" note, or salvage in the loss record.

Of the **21** clean pairs at p ≤ 0.05, most are beach and harbour strandings, modern fishing losses, or duplicates of French and Dutch chart records. Two are not ships at all (*Princess Alice* matches a "sunken barge"; *Eclipse* matches a US Navy pontoon). See `shortlist.md`.

**Non-trivial leads (unverified; each needs the full dossier treatment: dedicated null, second source, prior-attribution search):**
- *Paros* (1915, 105.5 m) ↔ UKHO 9932 (110 m, examined 1980), 0.82 km, Irish Sea W of Bardsey.
- *Dalryan* (1939, 122.5 m) ↔ UKHO 14008 (145 m), 0.88 km, Thames approaches.
- *Magician* (1944, 120 m) ↔ UKHO 108325, a 126 m wreck split in two, logged as a new feature in July 2026 near Craig Ewen Point, Peterhead (stranding, so it is probably locally known).
- *Jersey City* (1940, U-99) ↔ UKHO 69470 (123 m, 137 m deep), 5.2 km, NW of Ireland.
- *Vulcana* (1917 trawler) ↔ UKHO 72962, 5.8 km, Orkney.

## Lesson
Record linkage across UKHO's own database finds real matches at a calibrated 70–90 % precision. But the surveyors have usually already noted the link in free text, so the genuinely unattributed residue is small (about 5 non-trivial leads from 2,981 wrecks). Getting to "100 discoveries" would need a new evidence class, not more matching.

## Follow-up on the non-trivial leads (2026-12-15)
| Lead | Verdict | Reason |
|---|---|---|
| *Paros* ↔ UKHO 9932 | Rejected | Matches only a 1975 "for filing only" position UKHO abandoned in 1976; the official "23 M W by N from Bardsey" is ~40 km from the wreck |
| *Dalryan* ↔ UKHO 14008 | Rejected | *Dalryan*'s own record (14010) is already located (near *Girasol*); 14008 is a different wreck in the same Thames cluster |
| *Magician* ↔ UKHO 108325 | Rejected for posting | A shore stranding in 4 m of water at Craig Ewen Point, very likely locally known; no public sonar image |
| *Jersey City* ↔ UKHO 69470 / INFOMAR GSI#2 | Rejected for posting | One position only (uboat.net 55°47'N 9°18'W, grid AM 5285 = the Trade Division fix), 5.2 km off, in dense 1940 convoy-loss water; INFOMAR's only image is a 2.5 m 3D plot with axes, not a clean hull. No prior attribution found (web search 2026-12-15) |
| *Vulcana* ↔ UKHO 72962 | Rejected | 5.8 km from a single "40 M ESE of Auskerry" fix; 35 m trawler in a crowded fishing ground |

## Prior-attribution check of the 11 clean p≤0.001 names (2026-12-15)
| Name | Verdict | Why |
|---|---|---|
| **Etna** (Swedish steamer, 1954) ↔ UKHO 100483 | **Plausibly new** | Searched for in 1983 and not found ("may have broken up"). A 57.8 m wreck lying on its side was found by multibeam in 2020, 0.2 km from the charted loss position, and is still unnamed. No web source links them. |
| **HMS Loch Alsh** (minesweeping trawler, 1942) ↔ UKHO 94769 | **Plausibly new** | Dispersed in 1948 and not found in 1993. A 40 m obstruction turned up in the 2018–19 Triton Knoll wind-farm survey, 0.17 km away, unnamed. No web source links them. |
| Cameo (1950) ↔ UKHO 102153 | Known | A diver confirmed the wreck at the listed position in 2003 (UKHO note) |
| Normannia (1940) | Known | Identified by the Historic England / DRASSM Dunkirk survey in 2023 |
| Princess Alice (1878) | Wrong | Raised and broken up in 1878 |
| Val Salice (1916) | Rejected | UKHO says it was not located near that position in four surveys; Kent HER places it 9.3 km away |
| HMS Gourko, Xavier Dorsch | Duplicate | Both records come from the same French chart entry |
| Bjarnarey (1998) | Artifact | The target "size" is the vessel's length from a notice, not a survey |
| Malin Head (1910), Castle Island (1923) | Known | Shore strandings; dive sites |
