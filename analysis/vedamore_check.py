"""Independent re-check of the SS Vedamore <-> INFOMAR GSI#551 association (byrohan/Vetamore).

Usage: python -I vedamore_check.py <INFOMAR shapefile stem>
Re-derives the 1917 two-light cross-fix with IGRF, finds the closing rotation, and runs the same
displacement null used for our own leads (random 10-40 km shifts kept in surveyed water).
"""
import shapefile, numpy as np, sys, math, ppigrf
from datetime import datetime
sr=shapefile.Reader(sys.argv[1])
F=[f[0] for f in sr.fields[1:]]; recs=[dict(zip(F,r)) for r in sr.records()]
R=6371.0088
def hv(a,b,c,d):
    a,b,c,d=map(np.radians,(a,b,c,d)); return 2*R*np.arcsin(np.sqrt(np.sin((c-a)/2)**2+np.cos(a)*np.cos(c)*np.sin((d-b)/2)**2))
lat=np.array([float(r['latitude']) for r in recs]); lon=np.array([float(r['longitude']) for r in recs])
def near(p,k=3,show=True):
    d=hv(p[0],p[1],lat,lon); o=np.argsort(d)[:k]
    if show:
        for i in o: r=recs[i]; print(f"  {d[i]:6.2f} km GSI#{r['gsi_ref']} {r['vesselname']!r} {r['wrecklen_m']}x{r['wreckwid_m']} depth {r['h2odepth_m']} {r['survey_id']} {lat[i]:.4f} {lon[i]:.4f} | {str(r['comments'])[:150]}")
    return o, d[o]
def dest(la,lo,b,km):
    p1,l1,t,dd=map(math.radians,(la,lo,b,0)); dd=km/R
    p2=math.asin(math.sin(p1)*math.cos(dd)+math.cos(p1)*math.sin(dd)*math.cos(t))
    l2=l1+math.atan2(math.sin(t)*math.sin(dd)*math.cos(p1),math.cos(dd)-math.sin(p1)*math.sin(p2))
    return math.degrees(p2),math.degrees(l2)
def decl(la,lo,dt):
    e,n,u=ppigrf.igrf(lo,la,0,dt); return float(np.degrees(np.arctan2(e,n)).ravel()[0])
D=datetime(1917,2,7)
fast=(51+23.358/60,-(9+36.178/60)); bull=(51+35.521/60,-(10+18.073/60))
dF,dB=decl(*fast,D),decl(*bull,D); print("declination F,B",round(dF,2),round(dB,2))
site=(51.2540,-10.1431)
for mode,(oF,oB) in [("true",(0,0)),("magnetic",(dF,dB))]:
  for unit,u in [("nm",1.852),("sm",1.609344)]:
    a=dest(*fast,270+oF,20*u); b=dest(*bull,180+oB,20*u)
    gap=hv(a[0],a[1],b[0],b[1]); mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
    o,dd=near(mid,2,False)
    print(f"{mode:8s} {unit} gap {gap:5.2f} km  midpoint->GSI#551 {hv(mid[0],mid[1],*site):5.2f} km  nearest GSI#{recs[o[0]]['gsi_ref']} {dd[0]:.2f} km next {dd[1]:.2f}")
# null: shift the magnetic-nm midpoint by random 10-40 km vectors; keep only shifts landing within 15 km of some GSI wreck (i.e. in surveyed water);
# ask how often a size-compatible wreck (L 98-171 m) lies within 3.43 km, and how often the nearest-any is a clear winner (next > 3x closest)
a=dest(*fast,270+dF,20*1.852); b=dest(*bull,180+dB,20*1.852); mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
L=np.array([float(r['wrecklen_m'] or 0) for r in recs]); ok=(L/136.6>=0.72)&(L/136.6<=1.25)
rng=np.random.default_rng(7); hit=hitany=tot=0
for _ in range(20000):
    p=dest(*mid,rng.uniform(0,360),rng.uniform(10,40))
    d=hv(p[0],p[1],lat,lon)
    if d.min()>15: continue
    tot+=1; hit+= (d[ok].min()<=3.43); hitany+=(d.min()<=3.43)
print(f"null (surveyed water, n={tot}): P(size-compatible wreck within 3.43 km)={hit/tot:.3f}  P(any wreck within 3.43 km)={hitany/tot:.3f}")
# same for the 1953 salvage fix at 1.49 km
s53=(51+16/60,-(10+9/60)); hit=tot=0
for _ in range(20000):
    p=dest(*s53,rng.uniform(0,360),rng.uniform(10,40)); d=hv(p[0],p[1],lat,lon)
    if d.min()>15: continue
    tot+=1; hit+=(d[ok].min()<=1.49)
print(f"null for 1953 salvage fix: P(size-compatible within 1.49 km)={hit/tot:.4f}")
# local density of size-compatible wrecks within 40 km of site
n40=(hv(*site,lat[ok],lon[ok])<40).sum()-1; lam=n40/(math.pi*40**2)
for d in (1.49,2.81,3.43): print(f"Poisson p_chance at {d} km (lambda from {n40} size-compatible within 40 km): {1-math.exp(-lam*math.pi*d*d):.4f}")
