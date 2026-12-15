---
claim: "INFOMAR unnamed wreck GSI#371 (UKHO 108083) is a size-matched candidate for SS Westbury (ex-Gogovale, ON 119115), torpedoed by U-48 on 31 Aug 1917; the position evidence does not beat the null test"
claim_type: "Candidate (below the Possible Discovery bar)"
coords: "51.32752 N, -9.44316 W (51°19.63'N 09°26.59'W), 69 m least depth, ~7 nm ESE of Fastnet Rock, Co. Cork"
discoverer: "Path to 42 (INFOMAR fleet audit)"
date: "2026-12-15"
sources_checked:
  - "INFOMAR shipwreck shapefile (geodata.gov.ie, CC BY 4.0): GSI#371 vesselname empty, 100 x 20 m, survey CV14_03 (2014), checked 2026-12-15"
  - "UKHO Wrecks & Obstructions (OGL v3): 108083 unnamed, inserted 15.6.2026 'NEW WRECK FOUND 2014'; 11339 WESTBURY amended DEAD 17.6.2026 'NOT LOCATED IN M/B DATASET 2014'; 11337 BATOUM and 11338 HAZELSIDE named from the same dataset in the same batch (RSDRA2026000218970), checked 2026-12-15"
  - "Irish NMS Wreck Inventory CSV (data.gov.ie, 17,981 records): Westbury W09257 only at its filing position; no NMS record within 3 km of GSI#371, checked 2026-12-15"
  - "Caledonian Maritime Research Trust, Clyde-built ships database: GOGOVALE (renamed WESTBURY 1914), ON 119115, Anderson Rodger & Co. yard 374, 320.1 x 47.5 x 23.0 ft, 3,097 grt; 'Torpedoed by U.48 when 8 miles SSE of Fastnet', checked 2026-12-15"
  - "uboat.net ships_hit/6498 (8 miles SSE of Fastnet, 51°18'N 9°22'W), checked 2026-12-15"
  - "Wikipedia 'List of shipwrecks in August 1917', checked 2026-12-15"
  - "naval-history.net transcription of British Vessels Lost at Sea 1914-18 (HMSO 1919): 'WESTBURY, 3,097grt, 31 August 1917, 8 miles SSE from the Fastnet', checked 2026-12-15"
  - "Mizen Head 'Dive Ireland' wreck list (mizenhead.ie Wrecks.pdf): 'WESTBURY ... TORPEDOED BY U-48, 8 MILES SOUTH-SOUTH-EAST OF' (no wreck position, no attribution), checked 2026-12-15"
  - "GitHub code and repo search ('Westbury' Fastnet / 1917 wreck, 'Gogovale', '108083', 'GSI371'): no attribution (one unrelated ship-name list), 2026-12-15"
  - "Web searches (Google-indexed; Divernet, Irish Wrecks Online, Baltimore dive pages, INFOMAR, Bangor/Bournemouth work), and McCartney 'Echoes from the Deep' full text: no attribution, 2026-12-15"
  - "Google-indexed X/Twitter, Facebook, Divernet, Wrecksite and uboat.net pages ('Westbury' Fastnet 1917 wreck / Gogovale): no attribution, 2026-12-15"
  - "Reddit public search ('Westbury Fastnet wreck'): no attribution, 2026-12-15"
  - "X native search (logged-in browser; 'Westbury Fastnet', 'Westbury wreck 1917', 'Gogovale', 'GSI371 wreck', 'Unknown Shipwreck 420'): no attribution (only horse-racing posts and the unrelated 1940 Gogovale), checked 2026-12-15"
  - "Wrecksite public page wreck.aspx?13543 (SS Westbury [+1917]): UKHO position (member-only), depth 90 m, history '8 miles SSE of Fastnet'; no surveyed-wreck attribution, no link to GSI#371 or UKHO 108083, checked 2026-12-15"
  - "NOT checked: Wrecksite member-only position and neighbour list, local dive clubs (Baltimore/Schull), INFOMAR CV14_03 H525 wreck report (not online)"
---

# SS *Westbury* (1917) ↔ INFOMAR GSI#371: candidate, not a discovery

![GSI#371, INFOMAR 50 cm multibeam](sonar_gsi371_clean.webp)

*INFOMAR's image of GSI#371, cropped only to remove INFOMAR's scale bar (no rotation, resampling or drawing; the hull is ~100 m long). Uncropped original: `sonar_gsi371_infomar.png`. © Geological Survey Ireland / Marine Institute, CC BY 4.0.*

> **Status: candidate, below the Possible Discovery bar.** It was briefly promoted on 2026-12-15 using the "8 miles SE" wording in the UKHO record. The official Admiralty wording is "8 miles **SSE** from the Fastnet" (*British Vessels Lost at Sea 1914-18*, also uboat.net and the Clyde-built ships register). With all wordings tested, the match does **not** beat the displacement null, so it is not claimed.

## Summary

| | |
|---|---|
| Ship | SS *Westbury*, ex-*Gogovale*, built 1904 by Anderson Rodger & Co., Port Glasgow; 3,097 grt; **320.1 × 47.5 ft (97.6 × 14.5 m)**; Barry → Halifax with coal; torpedoed by U-48 on 31 Aug 1917, no lives lost |
| Wreck | GSI#371 / UKHO 108083: **100 × 20 m** (UKHO 100 × 24 m, 10 m high), 69 m least depth in 79 m, axis 173/353°, found by RV *Celtic Voyager* (CV14_03) 16 Sep 2014 |
| Length match | 100 / 97.6 m = **1.025** (45 % of 107 identified INFOMAR wrecks are this close or closer to their registered length, so this is weak evidence) |
| "8 miles SE" (UKHO, citing Lloyd's) | GSI#371 at 1.34–3.68 km under the four readings (IGRF declination −19.2°) |
| "8 miles SSE" (official HMSO list; uboat.net; Clydeships) | true north: 7.99–8.75 km, and the reading lands **0.35 km from the wreck UKHO named *Batoum*** in the same batch. Magnetic: 3.76–4.39 km, about as close as *Batoum* and *Hazelside* |
| Quoted positions | UKHO filing 51°17'N 9°28'W: 5.18 km; uboat.net 51°18'N 9°22'W: 6.13 km |
| Record conflict | UKHO filed GSI#371 as a new unnamed wreck on 15 Jun 2026 and marked *Westbury* DEAD ("not located in 2014 multibeam") on 17 Jun 2026, naming *Batoum* and *Hazelside* in the same batch |
| Displacement null (`verify.py`: 4,000 rigid 10–40 km shifts of all ten fixes, only into surveyed water) | Position + size (±2.5 %): best fix p = 0.020; all eight bearing readings p = 0.038; official SSE readings only p = 0.106. Position only: p = 0.13 / 0.23 / 0.42. Over the 6 statistics (×6) and the 43 "not located" records screened, **none survives** |

## Why it was downgraded

The earlier p = 0.001 used only the UKHO "SE" wording. Three independent sources give "SSE", and the official list is the more authoritative. Picking the wording that fits best is exactly the look-elsewhere problem the null test is meant to catch. Once both wordings are tested, the position evidence is ordinary for this crowded stretch of sea, which has three ~100 m steamers within 10 km of each other.

An open question that also cuts the other way: the SSE / true-north reading falls 0.35 km from the wreck UKHO now calls *Batoum*, whose own record says "6 miles S of Fastnet". UKHO's names for these neighbours are proximity-based too.

## What would confirm or kill it

1. U-48's war diary (KTB, BArch RM 97) entry for 31 Aug 1917: attack time and bearing.
2. *Westbury*'s survivors' report (TNA ADM 137 shipping casualty section).
3. Native 50 cm grid for CV14_03 wreck 371 (infomar@gsi.ie): boiler count and engine position vs a 1904 Rodger single-screw tramp, compared with *Batoum* and *Hazelside*.
4. A dive or ROV look for the bell or builder's plate.

## Limitations

- No physical identification. The INFOMAR length is a multibeam footprint.
- The null test's survey-coverage proxy (an INFOMAR wreck within 8 km) is approximate.
- Not checked: Wrecksite member-only fields, local dive clubs, and the INFOMAR H525 report. (X and Wrecksite's public page were checked on 2026-12-15: no attribution.)

## Reproduce

```bash
python -I verify.py <workdir>          # downloads INFOMAR + UKHO, writes results.json
```
