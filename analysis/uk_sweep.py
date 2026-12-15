"""UK + Irish waters sweep: UKHO's own unnamed surveyed wrecks <-> UKHO named losses never located.

Usage: python -I sweep.py <UKHO Wrecks.txt> <out.json> [n_null_runs]

Targets: unnamed, not-dead UKHO records with a sonar length >= 30 m (multibeam/sidescan surveyed).
Losses:  named UKHO records with a sinking date, no sonar length, not lifted, whose name does
         not appear on any surveyed record (i.e. never found).
Every position a loss record states (charted, quoted lat/long, "N miles <point> of <landmark>"
read true/magnetic x nautical/statute with IGRF declination) is scored against size-compatible
targets (length ratio 0.72-1.25). Chance of a coincidence uses the local density of
size-compatible targets. A displacement null (every loss shifted by one random 10-25 km vector)
measures how many matches appear by luck at each score, giving an expected precision.
"""
import csv, json, math, os, re, sys
from datetime import datetime
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "infomar-fleet"))
from match import ll, dest, positions, est_len  # noqa: E402

POS_E = re.compile(r"\b(\d{4,6}(?:\.\d+)?)\s*N[,\s]+(\d{4,7}(?:\.\d+)?)\s*E\b")
ATTR = re.compile(r"COULD BE|POSS|PROBABL|BELIEVED|THOUGHT TO BE|IDENTIFIED AS|REPORTED TO BE|IS THE |MAY BE|MIGHT BE|CONSIDERED TO BE|LIKELY")
R = 6371.0088

def fnum(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def hav_v(la, lo, LA, LO):
    p1, p2 = np.radians(la), np.radians(LA)
    a = np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(np.radians(LO - lo) / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(a))

def dm(s, lon):
    ip = s.split(".")[0]; frac = s[len(ip):]
    dd = 3 if lon and len(ip) in (5, 7) else 2
    d = int(ip[:dd]); rest = ip[dd:]
    if len(rest) == 2: return d + float(rest + frac) / 60
    if len(rest) == 4: return d + int(rest[:2]) / 60 + float(rest[2:] + frac) / 3600
    return None

def load(path):
    rows = []
    with open(path, encoding="latin1") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            try: r["_lat"], r["_lon"] = ll(r["latitude"]), ll(r["longitude"])
            except Exception: continue
            if 48 < r["_lat"] < 62 and -15 < r["_lon"] < 4: rows.append(r)
    return rows

def base(n): return re.sub(r"\s*\(.*\)", "", n.strip().upper()).strip()

def build(rows):
    surveyed_names = {base(r["name"]) for r in rows if r["name"].strip() and fnum(r["sonar_length"])}
    T = [r for r in rows if not r["name"].strip() and (fnum(r["sonar_length"]) or 0) >= 30 and r["status"] != "dead"]
    for t in T:
        txt = (t["surveying_details"] + " " + t["general_comments"]).upper()
        t["_attr"] = bool(ATTR.search(txt))
    losses = []
    for r in rows:
        nm = r["name"].strip()
        if not nm or fnum(r["sonar_length"]) or not r["date_sunk"][:4].isdigit() or r["status"] == "lifted": continue
        b = base(nm)
        if "(POSS" in nm.upper() or "(PROB" in nm.upper() or b in surveyed_names: continue
        try: date = datetime.strptime(r["date_sunk"][:8], "%Y%m%d")
        except ValueError: date = datetime(int(r["date_sunk"][:4]), 7, 1)
        L, Lsrc = est_len(r)
        if not L or L < 30: continue
        pos = [p for p in positions(r, date) if p["kind"] != "located"]
        text = " ".join((r["circumstances_of_loss"], r["surveying_details"], r["general_comments"])).upper()
        for m in POS_E.finditer(text):
            la, lo = dm(m.group(1), False), dm(m.group(2), True)
            if la and lo and 48 < la < 62 and 0 <= lo < 4:
                ctx = text[max(0, m.start() - 120):m.start()]
                if not re.search(r"LOCATED|FOUND|SALVAG|DIVED|DIVERS|SURVEY|EXAMINED|SWEPT|IDENTIFIED|SONAR|M/B", ctx):
                    pos.append(dict(src=f"quoted {m.group(0)}", lat=la, lon=lo, kind="quoted"))
        losses.append(dict(r=r, name=b, date=date, L=L, Lsrc=Lsrc, pos=pos))
    return T, losses

def score(T, losses, shift_rng=None, keep_km=6.0):
    TL = np.array([t["_lat"] for t in T]); TO = np.array([t["_lon"] for t in T])
    TS = np.array([fnum(t["sonar_length"]) for t in T])
    out = []
    for s in losses:
        P = [(p["lat"], p["lon"], p["src"]) for p in s["pos"]]
        if shift_rng is not None:
            b, km = shift_rng.uniform(0, 360), shift_rng.uniform(10, 25)
            P = [(*dest(la, lo, b, km), src) for la, lo, src in P]
        ratio = TS / s["L"]; ok = (ratio >= 0.72) & (ratio <= 1.25)
        if not ok.any(): continue
        idx = np.where(ok)[0]
        D = np.stack([hav_v(la, lo, TL[idx], TO[idx]) for la, lo, _ in P])  # positions x targets
        best_pos = D.argmin(0); dmin = D.min(0)
        j = int(dmin.argmin()); d = float(dmin[j])
        if d > keep_km: continue
        g = idx[j]
        nxt = float(np.partition(dmin, 1)[1]) if len(dmin) > 1 else 99.0
        n_pos = len(P)
        conv = sorted({P[k][2].split(" (")[0] for k in range(n_pos) if D[k, j] < 5})
        comp = int((hav_v(TL[g], TO[g], TL[idx], TO[idx]) < 40).sum()) - 1
        lam = max(comp, 0.5) / (math.pi * 40 ** 2)
        p_chance = 1 - math.exp(-lam * n_pos * math.pi * d ** 2)
        t = T[g]
        out.append(dict(ship=s["name"], ukho_loss_id=s["r"]["wreck_id"], loss_status=s["r"]["status"] or "live",
                        date_sunk=s["r"]["date_sunk"], ship_L=round(s["L"], 1), ship_L_src=s["Lsrc"], tonnage=s["r"]["tonnage"],
                        target_id=t["wreck_id"], target_L=fnum(t["sonar_length"]), target_W=fnum(t["sonar_width"]),
                        target_h=fnum(t["shadow_height"]), lat=round(t["_lat"], 5), lon=round(t["_lon"], 5),
                        len_ratio=round(float(ratio[g]), 3), d_km=round(d, 2), best_fix=P[int(best_pos[j])][2],
                        next_km=round(nxt, 2), n_positions=n_pos, converging=conv, n_converging=len(conv),
                        p_chance=round(p_chance, 5), target_has_attribution=t["_attr"],
                        target_text=(" ".join((t["surveying_details"] + " " + t["general_comments"]).split()))[:600],
                        circ=" ".join(s["r"]["circumstances_of_loss"].split())[:400],
                        loss_text=" ".join(s["r"]["surveying_details"].split())[:700]))
    # one loss per target: keep the best-scoring loss, record competitors
    by = {}
    for q in out: by.setdefault(q["target_id"], []).append(q)
    final = []
    for qs in by.values():
        qs.sort(key=lambda q: q["p_chance"])
        top = qs[0]; top["competitors"] = [(q["ship"], q["d_km"], q["p_chance"]) for q in qs[1:]]
        final.append(top)
    final.sort(key=lambda q: q["p_chance"])
    return final

def main(ukho, outp, n_null=5):
    rows = load(ukho)
    T, losses = build(rows)
    print(f"targets {len(T)} (with attribution text {sum(t['_attr'] for t in T)}), losses {len(losses)}", file=sys.stderr)
    real = score(T, losses)
    cuts = [0.001, 0.005, 0.01, 0.02, 0.05, 0.1]
    nulls = []
    for k in range(int(n_null)):
        nl = score(T, losses, np.random.default_rng(100 + k))
        nulls.append([sum(q["p_chance"] <= c for q in nl) for c in cuts])
        print("null", k, nulls[-1], file=sys.stderr)
    nm = np.mean(nulls, 0)
    calib = []
    for c, n0 in zip(cuts, nm):
        nr = sum(q["p_chance"] <= c for q in real)
        calib.append(dict(p_chance_max=c, real_pairs=nr, null_mean=round(float(n0), 1),
                          expected_true=round(max(nr - n0, 0), 1), precision=round(max(nr - n0, 0) / nr, 2) if nr else None))
    for q in real:
        c = next((x for x in calib if q["p_chance"] <= x["p_chance_max"]), None)
        q["bin_precision"] = c["precision"] if c else None
    json.dump(dict(n_targets=len(T), n_losses=len(losses), calibration=calib, null_runs=nulls, pairs=real),
              open(outp, "w"), indent=1)
    print(json.dumps(calib, indent=1), file=sys.stderr)
    print("pairs", len(real), file=sys.stderr)

if __name__ == "__main__":
    main(*sys.argv[1:4])
