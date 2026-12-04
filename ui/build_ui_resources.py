#!/usr/bin/env python3
"""Independent UI assets; leave Books' catalog unchanged."""
import hashlib,json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
assets=[]
for f in sorted((root/"translations").glob("*.tsv")):
    seen=set()
    for line in f.read_text(encoding="utf-8").splitlines():
        fields=line.split("\t")
        assert len(fields)==3 and fields[0]==fields[1] and fields[2]
        assert fields[0].casefold() not in seen
        assert all(len(v.encode())<=255 and "%" not in v and "\\" not in v for v in fields)
        seen.add(fields[0].casefold())
    target=out/f.name;target.write_bytes(f.read_bytes());assets.append(target)
subprocess.run([sys.executable,str(root/"generate_ui_glyphs.py"),str(out/"ui-glyphs.bin")],check=True)
assets.append(out/"ui-glyphs.bin")
for pkg in ("fonts-noto-core","fonts-noto-cjk"):
    p=out/(pkg+"-LICENSE.txt");p.write_bytes((Path("/usr/share/doc")/pkg/"copyright").read_bytes());assets.append(p)
(out/"ui-catalog.json").write_text(json.dumps({"schema":1,"assets":[{"name":p.name,"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in assets]},indent=2)+"\n")
