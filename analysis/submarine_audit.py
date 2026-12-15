"""Audit UKHO's hedged submarine identifications ("U 58 (POSSIBLY)") against surveyed wreck size.

Usage: python -I audit.py <UKHO Wrecks.txt> <INFOMAR shapefile stem> > audit.md
A submarine wreck can be shorter than the boat (broken, buried) but cannot be much longer or much
wider. Flags: sonar length > 1.3 x registered length, or sonar width > 12 m (largest U-boat beam ~7.6 m,
plus scour/debris margin); and duplicate hedges of the same boat on different wrecks.
"""
import csv, math, re, sys, collections
import shapefile
def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None
def ll(s):
    p = s.split(); v = float(p[0]) + float(p[1]) / 60
    return -v if p[2] in "SW" else v
SUB = re.compile(r"^(U ?-?\d|UC ?\d|UB ?\d|HMSM|HMS? SUBMARINE|SUBMARINE)")
rows = list(csv.DictReader(open(sys.argv[1], encoding="latin1"), delimiter="\t"))
sr = shapefile.Reader(sys.argv[2]); fl = [x[0] for x in sr.fields[1:]]
G = [dict(zip(fl, x)) for x in sr.records()]
def gsi(la, lo):
    best = min(G, key=lambda g: math.hypot((g["latitude"] - la) * 111, (g["longitude"] - lo) * 111 * math.cos(math.radians(la))))
    d = math.hypot((best["latitude"] - la) * 111, (best["longitude"] - lo) * 111 * math.cos(math.radians(la)))
    return f"GSI#{best['gsi_ref']} ({best['vesselname'] or 'unnamed'}, {best['wrecklen_m']} x {best['wreckwid_m']} m)" if d < 0.3 else ""
hedged = []
for r in rows:
    n = r["name"].upper().strip()
    if not re.search(r"\((POSS|PROB)", n) or not SUB.search(n): continue
    try: la, lo = ll(r["latitude"]), ll(r["longitude"])
    except Exception: continue
    boat = re.sub(r"[\s-]", "", re.sub(r"\s*\(.*", "", n))
    hedged.append(dict(id=r["wreck_id"], name=n, boat=boat, L=f(r["length"]), sL=f(r["sonar_length"]), sW=f(r["sonar_width"]),
                       la=la, lo=lo, gsi=gsi(la, lo)))
print(f"# UKHO hedged submarine identifications: size and duplicate audit\n\n{len(hedged)} hedged submarine records "
      f"(name contains 'POSSIBLY'/'PROBABLY'), {sum(1 for h in hedged if h['sL'])} with a sonar length.\n")
print("## Size contradictions\n\n| UKHO id | Label | Registered L (m) | Sonar L x W (m) | Position | INFOMAR | Problem |\n|---|---|---|---|---|---|---|")
n_flag = 0
for h in hedged:
    prob = []
    if h["sL"] and h["L"] and h["sL"] > 1.3 * h["L"]: prob.append(f"wreck {h['sL']/h['L']:.1f}x the boat's length")
    if h["sW"] and h["sW"] > 12: prob.append(f"wreck {h['sW']} m wide (U-boat beam <= 7.6 m)")
    if prob:
        n_flag += 1
        print(f"| {h['id']} | {h['name']} | {h['L'] or '?'} | {h['sL']} x {h['sW'] or '?'} | {h['la']:.4f}, {h['lo']:.4f} | {h['gsi']} | {'; '.join(prob)} |")
print(f"\n{n_flag} flagged.\n\n## Same boat hedged on more than one wreck\n\n| Boat | UKHO records |\n|---|---|")
by = collections.defaultdict(list)
for h in hedged: by[h["boat"]].append(h)
named = collections.defaultdict(list)
for r in rows:
    n = r["name"].upper().strip()
    if SUB.search(n) and not re.search(r"\(", n):
        named[re.sub(r"[\s-]", "", n)].append(r["wreck_id"])
for b, hs in sorted(by.items()):
    if len(hs) > 1 or named.get(b):
        recs = "; ".join(f"{h['id']} {h['name']} @ {h['la']:.3f},{h['lo']:.3f} {h['gsi']}" for h in hs)
        if named.get(b): recs += f"; also firm record(s) {', '.join(named[b])}"
        print(f"| {b} | {recs} |")
