# Audit: UKHO's hedged submarine identifications

**Status:** record audit, not a discovery claim. Checked 2026-12-15 against UKHO Wrecks (OGL v3) and the INFOMAR shipwreck inventory (CC BY 4.0).
`python -I audit.py <Wrecks.txt> <INFOMAR shapefile stem> > audit.md` regenerates `audit.md`.

## Method
UKHO names 121 surveyed wrecks as "U-xx (POSSIBLY/PROBABLY)" or similar. A submarine wreck can survey *shorter* than the boat (broken, buried, silted). It cannot survey much *longer* or *wider*: the widest U-boat beam is ~7.6 m.

The audit flags any hedged submarine whose wreck is more than 1.3× the boat's length or more than 12 m wide, plus any boat hedged on more than one wreck.

## Result
**19 of the 69 hedged submarine wrecks with a sonar size are physically inconsistent with the named boat** (`audit.md`). Examples:
- "UC 49 (probably)": 104 × 16 m against a 52.7 m boat.
- "U 1024 (probably)": 150 m against 67 m.
- "UC 32 (probably)": 80 × 20 m against 52 m.
- "U 1169 (possibly)": 110 × 15 m against 67 m.

Some of these may be a submarine lying beside or on another wreck. None should keep the label without a second look.

## Worked case: the second "U-58" off Cork
- **2003:** a diver (M. Dennehy, fax 4 Feb 2003) reported a "submarine, possibly U58" at 51°40.63'N 8°03.07'W. UKHO opened records 62757 and 11428.
- **2010:** a DGPS multibeam examination (8 Aug 2010) measured an intact 64.5 × 7.5 m submarine at 51°36.34'N 8°09.89'W (11428). INFOMAR now names it **U-58** (GSI#290, 60.7 × 8.4 m, with its own report).
- **2024:** the Marine Institute resurveyed the 2003 position. UKHO 62757 now reads **91 × 15 × 4 m**, which is INFOMAR **GSI#331**, unnamed, 96.5 × 16.5 m. UKHO still labels it "U58 (POSSIBLY)".
- **Physics check:** INFOMAR's image of GSI#331 shows a ship-shaped hull with a raised central block, typical of a steamer's boilers and engine. It is not a submarine. **UKHO's "U58 (possibly)" label on 62757 is wrong**, and GSI#331 is a ~96 m steamer of unknown identity. No steamer of that size is recorded lost within 13 km.
- **Same test, other side:** the diver's *Carrabin* report (a 96.5 × 13.2 m steel four-masted barque, torpedoed 1 Sep 1917) lies 0.75 km from INFOMAR **GSI#330** (90.8 × 12.6 m). GSI#330's image is a long, flat hull with raised ends and **no central machinery block**, as expected for a sailing ship. That supports UKHO's hedged "Carrabin (possibly)". It is consistent, not a new identification.

## Caveat: the engine-block test did not validate (2026-12-15)
Blind test on 22 named INFOMAR wrecks (11 sailing ships, 11 random steamers; images shuffled and renamed, calls made before unblinding):
- 9 of 22 were unreadable.
- Of the 13 calls made, 8 were right (62 %): 5 of 7 "steam" calls were right, but only 3 of 6 "sail" calls.

Judging machinery from INFOMAR's rendered images is barely better than chance. So the GSI#330 / GSI#331 profile readings above are **suggestive only**. The U-58 conclusion rests on size alone: 91 × 15 m at 62757, against the 64.5 × 7.5 m U-58 examined in 2010 10 km away.

## What would settle it
Native INFOMAR grids for GSI#329–331 (boiler count, hull form); the diver's original notes; UKHO review of 62757.
