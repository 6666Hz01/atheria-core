import json,urllib.request,time,pathlib,sys
REPOS=["modelcontextprotocol/servers","pingdotgg/t3code","microsoft/autogen","crewAIInc/crewAI"]
def get(u):
    try:
        r=urllib.request.Request(u,headers={"User-Agent":"sauron/1.0"})
        return json.loads(urllib.request.urlopen(r,timeout=15).read())
    except Exception as e:return {"error":str(e)[:120]}
rows=[];errs=[]
for rp in REPOS:
    m=get("https://api.github.com/repos/"+rp)
    if "error" in m:errs.append((rp,m["error"]));print("FAIL",rp,m["error"]);continue
    s=m.get("stargazers_count");f=m.get("forks_count")
    if not isinstance(s,int) or s<=0:errs.append((rp,"bad payload"));print("FAIL",rp);continue
    rows.append((rp,s,f,str(m.get("pushed_at"))[:10]));print("OK",rp,s);time.sleep(0.4)
if not rows:print("NO REAL DATA - nothing written.");sys.exit(1)
L=["# Agent Landscape measured","Date: "+time.strftime("%Y-%m-%d %H:%M"),""]
for rp,s,f,p in rows:L+=["## "+rp,"- Stars: {:,}".format(s),"- Forks: {:,}".format(f or 0),"- Last_push: "+p,""]
if errs:L+=["## Failed"]+["- "+r+": "+e for r,e in errs]
p=pathlib.Path("artifacts")/("real_gh_%d.md"%int(time.time()))
p.parent.mkdir(exist_ok=True);p.write_text("\n".join(L),encoding="utf-8")
print("WROTE",p.name,len(rows),"real");sys.exit(2 if errs else 0)
