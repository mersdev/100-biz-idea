#!/usr/bin/env python3
"""Independent, read-only STL unit and dimension preflight. Standard library only."""
import argparse
import json
import math
import re
import struct
from pathlib import Path

MAX_BYTES = 15 * 1024 * 1024
MAX_FILES = 12
UNITS = {"mm": 1.0, "cm": 10.0, "in": 25.4}
NUM = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?"
VERTEX = re.compile(r"^\s*vertex\s+(" + NUM + r")\s+(" + NUM + r")\s+(" + NUM + r")\s*$", re.I | re.M)

def inspect(payload):
    if len(payload) < 15:
        raise ValueError("File is too short to be an STL.")
    lo, hi = [math.inf]*3, [-math.inf]*3
    def vertex(xyz):
        if any(not math.isfinite(v) for v in xyz):
            raise ValueError("Non-finite vertex coordinate.")
        for i,v in enumerate(xyz):
            lo[i] = min(lo[i], v)
            hi[i] = max(hi[i], v)
    n = struct.unpack_from("<I", payload, 80)[0] if len(payload) >= 84 else 0
    if len(payload) >= 84 and 84 + n * 50 == len(payload):
        if not n:
            raise ValueError("No triangles.")
        if n > 1_000_000:
            raise ValueError("Too many triangles.")
        for i in range(n):
            start = 84 + i * 50 + 12
            for j in range(3):
                vertex(struct.unpack_from("<fff", payload, start + j * 12))
        fmt = "Binary"
    else:
        txt = payload.decode("latin-1")
        if not re.search(r"^\s*solid(?:\s|$)", txt, re.I) or not re.search(r"\bendsolid(?:\s|$)", txt, re.I):
            raise ValueError("Not a recognized complete ASCII or binary STL.")
        count = 0
        for v in VERTEX.finditer(txt):
            vertex(tuple(map(float, v.groups())))
            count += 1
        n = len(re.findall(r"^\s*facet\s+normal\b", txt, re.I | re.M))
        ends = len(re.findall(r"^\s*endfacet\b", txt, re.I | re.M))
        if not n or count != n * 3 or ends != n:
            raise ValueError("Incomplete or malformed ASCII facets.")
        fmt = "ASCII"
    xyz = [hi[i] - lo[i] for i in range(3)]
    if not all(map(math.isfinite, xyz)):
        raise ValueError("Invalid bounds.")
    candidates = {}
    for u,scale in UNITS.items():
        dims = [x * scale for x in xyz]
        candidates[u] = dims if all(map(math.isfinite, dims)) else None
    return {"format":fmt,"triangles":n,"raw_extent_xyz":xyz,"bounds_min":lo,"bounds_max":hi,"candidate_dimensions_mm":candidates}

def check(result, unit, expected, tol):
    if unit is None:
        return {"verdict":"Unit not confirmed","unit":None,"actual_mm":None,"expected_mm":expected,"tolerance_mm":tol}
    actual = result["candidate_dimensions_mm"][unit]
    if actual is None:
        verdict, diff = "Overflow", None
    elif expected is None:
        verdict, diff = "Expected dimensions not entered", None
    else:
        diff = [abs(a-e) for a,e in zip(actual,expected)]
        verdict = "Within tolerance" if all(v <= tol + 1e-9 for v in diff) else "Dimension mismatch"
    return {"verdict":verdict,"unit":unit,"actual_mm":actual,"expected_mm":expected,"tolerance_mm":tol,"absolute_difference_mm":diff}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("files",nargs="+",type=Path)
    p.add_argument("--unit",choices=UNITS,help="Same source unit for all selected files; do not guess.")
    p.add_argument("--expected-mm",nargs=3,type=float,metavar=("X","Y","Z"))
    p.add_argument("--tolerance-mm",type=float,default=0.1)
    a=p.parse_args()
    if len(a.files)>MAX_FILES:
        p.error("At most 12 files per invocation.")
    if not math.isfinite(a.tolerance_mm) or a.tolerance_mm<0:
        p.error("Tolerance must be finite and nonnegative.")
    if a.expected_mm is not None and any(not math.isfinite(x) or x<0 for x in a.expected_mm):
        p.error("Expected dimensions must be finite and nonnegative.")
    rows=[]
    for f in a.files:
        try:
            if f.stat().st_size > MAX_BYTES:
                raise ValueError("File exceeds 15 MiB limit.")
            with f.open("rb") as fd:
                payload = fd.read(MAX_BYTES+1)
            if len(payload)>MAX_BYTES:
                raise ValueError("File exceeds 15 MiB limit.")
            result=inspect(payload)
            rows.append({"file":f.name,**result,**check(result,a.unit,a.expected_mm,a.tolerance_mm)})
        except (OSError,ValueError,struct.error) as ex:
            rows.append({"file":f.name,"verdict":"Unreadable","error":str(ex)})
    print(json.dumps({"files":rows,"note":"Axis-aligned bounds only; originals unchanged, no printability guarantee."},indent=2,ensure_ascii=False,allow_nan=False))
    return 2 if any(x["verdict"]=="Unreadable" for x in rows) else (1 if any(x["verdict"]=="Dimension mismatch" for x in rows) else 0)
if __name__=="__main__":
    raise SystemExit(main())
