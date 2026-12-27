"""Metric estimates from rectified imagery or a local map. Standard library only."""
import argparse, csv, math
p = argparse.ArgumentParser(description=__doc__)
s = p.add_subparsers(dest="mode",required=True)
for name,fields in [("ratio","known_m known_px target_px"),("road","height_m left_px right_px row_px horizon_px")]:
    sub = s.add_parser(name)
    for field in fields.split(): sub.add_argument(field,type=float)
s.add_parser("align").add_argument("csv")
a = p.parse_args()
def fit(points):
    u = sum(x for x,y in points)/len(points)
    v = sum(y for x,y in points)/len(points)
    d = sum(abs(x-u)**2 for x,y in points)
    if d < 1e-12: p.error("duplicate pixel controls")
    k = sum((x-u).conjugate()*(y-v) for x,y in points)/d
    if abs(k)<1e-12: p.error("invalid scale")
    return k,v-k*u
if a.mode=="align":
    with open(a.csv,encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f))
    def pixel(r): return complex(float(r["u"]),-float(r["v"]))
    pts=[(pixel(r),complex(float(r["x"]),float(r["y"]))) for r in rows if r["kind"]=="control"]
    if len(pts)<4: p.error("need >=4 well distributed controls")
    k,b=fit(pts)
    print("m/px %.6f, rotation %.3f degrees"%(abs(k),math.degrees(math.atan2(k.imag,k.real))))
    errors=[]
    for i,(x,y) in enumerate(pts):
        h,c=fit(pts[:i]+pts[i+1:])
        errors.append(abs(h*x+c-y))
    print("leave-one-out errors (m)",*[round(e,3) for e in errors])
    for r in rows:
        z=k*pixel(r)+b
        if r["kind"]=="check":
            print(r["id"],"independent error (m)",round(abs(z-complex(float(r["x"]),float(r["y"]))),3))
        elif r["kind"]=="target": print(r["id"],"estimated XY (m)",round(z.real,3),round(z.imag,3))
        elif r["kind"]!="control": p.error("unknown kind")
elif a.mode=="ratio":
    if min(a.known_m,a.known_px,a.target_px)<=0: p.error("positive lengths only")
    print("estimate %.3f m"%(a.known_m*a.target_px/a.known_px))
else:
    if a.row_px<=a.horizon_px or a.height_m<=0 or a.right_px<=a.left_px: p.error("check horizon and endpoints")
    print("approximate horizontal span %.3f m"%(a.height_m*(a.right_px-a.left_px)/(a.row_px-a.horizon_px)))
