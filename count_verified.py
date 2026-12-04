import pathlib,re,json,sys
A=pathlib.Path("artifacts");obs=0;facts=set();drift={};bad=[];seenval={}
for p in sorted(A.glob("real_*.md")):
    t=p.read_text(encoding="utf-8",errors="replace")
    if not(re.search(r"Stars:\s*[1-9][\d,]*",t) and '"success"' not in t
           and "Ready for deployment" not in t and re.search(r"\d{4}-\d{2}-\d{2}",t)):
        bad.append(p.name);continue
    obs+=1
    for blk in t.split("\n## ")[1:]:
        lines=blk.strip().split("\n");rp=lines[0].strip()
        g=lambda k: (re.search(r"^- "+k+r": (.+)$",blk,re.M) or [None,None])[1]
        s=g("Stars");pu=g("Last_push")
        if not rp or not s: continue
        if pu: facts.add((rp,pu))
        if rp in seenval and seenval[rp]!=s: drift[rp+".stars"]=[seenval[rp],s]
        seenval[rp]=s
print(json.dumps({"observations":obs,"distinct_facts":len(facts),
 "drift_fields":sorted(drift),"rejected":bad},ensure_ascii=False))
sys.exit(0 if obs and not bad else 1)
