"""Reproduce every number in finding.md for SS Westbury (ex-Gogovale, 1917) vs INFOMAR GSI#371.

Usage: python -I verify.py <workdir>
Downloads INFOMAR shipwrecks (CC BY 4.0) and UKHO Wrecks & Obstructions (OGL v3) into <workdir>.
Needs numpy, pyshp, ppigrf.  Prints and writes results.json.
"""
import csv, json, math, os, sys, urllib.request, zipfile
from datetime import datetime
import numpy as np, shapefile, ppigrf

GSI_URL = "https://gsi.geodata.gov.ie/downloads/Marine/Data/Downloads/Shapefiles/IE_GSI_MI_Shipwrecks_IE_Waters_WGS84_LAT.zip"
UKHO_URL = "https://datahub.admiralty.co.uk/portal/sharing/rest/content/items/60c0908526b844a68494c038a457e1a7/data"
FASTNET = (51.3893, -9.6034)
REG_LENGTH_M = 320.1 * 0.3048   # Caledonian Maritime Research Trust, GOGOVALE ON 119115: 320.1 ft x 47.5 ft x 23.0 ft
SINK = datetime(1917, 8, 31)

def fetch(url, dest):
    if not os.path.exists(dest):
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "pathto42-verify"}), timeout=300) as r, open(dest, "wb") as f:
            f.write(r.read())
    return dest

def hav_arr(la, lo, A):
    dl = np.radians(A[:, 0] - la); dn = np.radians(A[:, 1] - lo)
    a = np.sin(dl/2)**2 + np.cos(np.radians(la))*np.cos(np.radians(A[:, 0]))*np.sin(dn/2)**2
    return 2*6371.0088*np.arcsin(np.sqrt(a))

def dest(lat, lon, brg, km):
    R = 6371.0088; d = km/R; t = math.radians(brg); p1 = math.radians(lat); l1 = math.radians(lon)
    p2 = math.asin(math.sin(p1)*math.cos(d) + math.cos(p1)*math.sin(d)*math.cos(t))
    l2 = l1 + math.atan2(math.sin(t)*math.sin(d)*math.cos(p1), math.cos(d) - math.sin(p1)*math.sin(p2))
    return math.degrees(p2), math.degrees(l2)

def ll(s):
    p = s.split(); v = float(p[0]) + float(p[1])/60
    return -v if p[2] in "SW" else v

def main(wd):
    os.makedirs(wd, exist_ok=True)
    z = zipfile.ZipFile(fetch(GSI_URL, os.path.join(wd, "gsi.zip"))); z.extractall(os.path.join(wd, "gsi"))
    stem = [n for n in z.namelist() if n.endswith(".shp")][0][:-4]
    G = [r.as_dict() for r in shapefile.Reader(os.path.join(wd, "gsi", stem)).records()]
    uk = os.path.join(wd, "Wrecks.txt")
    if not os.path.exists(uk):
        zz = zipfile.ZipFile(fetch(UKHO_URL, os.path.join(wd, "ukho.zip")))
        open(uk, "wb").write(zz.read([n for n in zz.namelist() if n.lower().endswith("wrecks.txt")][0]))
    U = {}
    with open(uk, encoding="latin1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["wreck_id"] in ("11339", "108083", "11337", "11338"): U[r["wreck_id"]] = r
    g = next(x for x in G if x["gsi_ref"] == 371)
    Be, Bn, _ = ppigrf.igrf(FASTNET[1], FASTNET[0], 0, SINK)
    D = math.degrees(math.atan2(float(np.ravel(Be)[0]), float(np.ravel(Bn)[0])))
    fixes = {"UKHO filing 51 17.0N 09 28.0W": (51 + 17/60, -(9 + 28/60)),
             "uboat.net / clydeships 51 18N 09 22W": (51.3, -(9 + 22/60))}
    # Two wordings exist: "8 miles SE" (UKHO, citing Lloyd's) and "8 miles SSE from the Fastnet"
    # (British Vessels Lost at Sea 1914-18, HMSO 1919; uboat.net). Both are tested.
    for word, b0 in (("SE", 135.0), ("SSE", 157.5)):
        for north, b in (("true", b0), ("magnetic", b0 + D)):
            for unit, f in (("nautical", 1.852), ("statute", 1.609344)):
                fixes[f"8 miles {word} of Fastnet ({north}, {unit})"] = dest(*FASTNET, b, 8*f)
    keys = list(fixes); P = [fixes[k] for k in keys]
    un = [x for x in G if not x["vesselname"].strip() and x["wrecklen_m"]]
    A = np.array([[x["latitude"], x["longitude"], x["wrecklen_m"]] for x in un])
    allw = np.array([[x["latitude"], x["longitude"]] for x in G])
    loose = (A[:, 2]/REG_LENGTH_M >= 0.72) & (A[:, 2]/REG_LENGTH_M <= 1.25)
    dev = abs(g["wrecklen_m"]/REG_LENGTH_M - 1)
    tight = np.abs(A[:, 2]/REG_LENGTH_M - 1) <= dev + 1e-9
    d_site = {k: round(float(hav_arr(*fixes[k], np.array([[g["latitude"], g["longitude"]]]))[0]), 2) for k in keys}
    nearest_loose = {k: round(float(hav_arr(*fixes[k], A[loose]).min()), 2) for k in keys}
    named = {x["vesselname"]: (x["latitude"], x["longitude"]) for x in G if x["gsi_ref"] in (365, 368)}
    d_named = {k: {n: round(float(hav_arr(*fixes[k], np.array([p]))[0]), 2) for n, p in named.items()} for k in keys}
    def null(mask, stat, seed, n_target=4000):
        obs = [hav_arr(la, lo, A[mask]).min() for la, lo in P]
        o = stat(obs); rng = np.random.default_rng(seed); n = h = 0
        while n < n_target:
            b, km = rng.uniform(0, 360), rng.uniform(10, 40)
            sh = [dest(la, lo, b, km) for la, lo in P]
            c = np.mean(sh, axis=0)
            if hav_arr(c[0], c[1], allw).min() > 8: continue   # keep shifts inside surveyed water
            n += 1
            h += stat([hav_arr(la, lo, A[mask]).min() for la, lo in sh]) <= o
        return round(float(o), 2), round(h/n, 4), n
    best = lambda d: min(d); allb = lambda d: max(d[2:]); sse = lambda d: max(d[6:])
    nulls = {}
    for name, mask in (("size 0.72-1.25 (tonnage-era window)", loose), (f"size within +-{dev:.3f} of registered length", tight)):
        for sname, st, seed in (("best single fix", best, 1), ("all eight bearing readings (SE+SSE)", allb, 2),
                                ("four SSE readings only (official wording)", sse, 3)):
            o, p, n = null(mask, st, seed)
            nulls[f"{name} | {sname}"] = dict(observed_km=o, p=p, trials=n)
    out = dict(
        gsi371=dict(lat=round(g["latitude"], 5), lon=round(g["longitude"], 5), length_m=g["wrecklen_m"], width_m=g["wreckwid_m"],
                    depth_m=g["h2odepth_m"], survey=g["survey_id"], name=g["vesselname"], image=g["url_image"]),
        registered_length_m=round(REG_LENGTH_M, 2), length_ratio=round(g["wrecklen_m"]/REG_LENGTH_M, 3),
        declination_deg=round(D, 2), distance_km_fix_to_gsi371=d_site, nearest_size_compatible_unnamed_km=nearest_loose,
        distance_km_fix_to_named_neighbours=d_named,
        ukho={k: dict(name=v["name"], status=v["status"], details=" ".join(v["surveying_details"].split())[:400]) for k, v in U.items()},
        displacement_null=nulls,
        bonferroni_note="6 statistics tested; multiply p by 6 for a family-wise bound",
        look_elsewhere_note="Westbury was found among 43 UKHO records amended 'not located in multibeam' by INFOMAR; ~43 x p expected chance hits at this level")
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json"), "w"), indent=1)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "verify_data")
