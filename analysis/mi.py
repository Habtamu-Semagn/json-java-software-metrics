import os, re, json, math, csv

ROOT="/tmp/scratchpad/jsonjava/src/main/java"
# per-file CCN sum from lizard csv
ccn_by_file={}
rows=list(csv.reader(open("/home/hab/Documents/json_assignment/raw/ccn.csv")))
for r in rows:
    if not r or not r[0].isdigit(): continue
    if "src/main" not in r[6]: continue
    ccn_by_file.setdefault(r[6],0)
    ccn_by_file[r[6]]+=int(r[0])

KEYWORDS = {"if","else","for","while","do","switch","case","break","continue","return","try","catch","finally","throw","throws","new","class","interface","enum","extends","implements","import","package","public","private","protected","static","final","abstract","synchronized","volatile","transient","native","strictfp","default","void","int","long","short","byte","char","boolean","float","double","String","var","instanceof","assert","super","this","null","true","false"}

def halstead_file(path):
    text=open(path,encoding="utf-8",errors="ignore").read()
    text=re.sub(r"//.*","",text)
    text=re.sub(r"/\*.*?\*/","",text,re.S)
    text=re.sub(r'"(?:\\.|[^"\\])*"','"STR"',text)
    text=re.sub(r"'(?:\\.|[^'\\])*'", "'CHR'", text)
    ops=[]; operands=[]
    for m in re.finditer(r'[A-Za-z_]\w*|\d+\.?\d*([eE][+-]?\d+)?|==|!=|<=|>=|&&|\|\||\+\+|--|<<=|>>=|>>>|<\<|>>|> >>|\+=|-=|\*=|/=|%=|&=|\|=|\^=|->|::|[+\-*/%=&|^!~<>?:;,.()\[\]{}]', text):
        t=m.group(0)
        if t in KEYWORDS or not t.isidentifier() or t[0].isdigit() or t in ("STR","CHR"):
            if t in ("STR","CHR") or t[0].isdigit() or (t.isidentifier() and t not in KEYWORDS):
                operands.append(t)
            else:
                ops.append(t)
        else:
            operands.append(t)
    from collections import Counter
    c1=Counter(ops); c2=Counter(operands)
    n1=len(c1); n2=len(c2)
    N1=len(ops); N2=len(operands)
    N=N1+N2; n=n1+n2
    V=N*math.log2(n) if n>1 else 0
    return V

def loc_code(path):
    code=0
    for ln in open(path,encoding="utf-8",errors="ignore"):
        s=ln.strip()
        if not s: continue
        if s.startswith("//"): continue
        code+=1
    return code

results=[]
for root,_,fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith(".java"): continue
        p=os.path.join(root,f)
        rel=os.path.relpath(p,ROOT)
        # map to lizard path format
        lizpath="src/main/java/org/json/"+f  # approximate
        # find ccn key
        key=None
        for k in ccn_by_file:
            if k.endswith(f):
                key=k; break
        ccn=ccn_by_file.get(key,0)
        V=halstead_file(p)
        loc=loc_code(p)
        if loc==0: 
            continue
        mi=171 - 5.2*math.log(V if V>0 else 1) - 0.23*ccn - 16.2*math.log(loc)
        mi_scaled=max(0,min(100, mi*100/171))
        results.append({"file":f,"loc":loc,"ccn":ccn,"volume":round(V,1),"MI":round(mi,2),"MI_scaled":round(mi_scaled,2)})

import statistics
mis=[r["MI_scaled"] for r in results]
print("files",len(results))
print("avg MI (raw)", round(statistics.mean([r["MI"] for r in results]),2))
print("avg MI (scaled)", round(statistics.mean(mis),2))
print("min MI scaled", round(min(mis),2), "max", round(max(mis),2))
# save
with open("/home/hab/Documents/json_assignment/raw/mi.json","w") as f:
    json.dump({"files":results,"avg_MI_raw":round(statistics.mean([r["MI"] for r in results]),2),"avg_MI_scaled":round(statistics.mean(mis),2)},f,indent=2)
# print table
for r in sorted(results,key=lambda x:x["MI_scaled"]):
    print(r["file"], r["loc"], r["ccn"], r["MI_scaled"])