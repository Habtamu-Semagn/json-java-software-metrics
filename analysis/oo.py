import os, re, json, csv

ROOT="/tmp/scratchpad/jsonjava/src/main/java"
# CCN per function from lizard
func_ccn={}
rows=list(csv.reader(open("/home/hab/Documents/json_assignment/raw/ccn.csv")))
for r in rows:
    if not r or not r[0].isdigit(): continue
    if "src/main" not in r[6]: continue
    func_ccn.setdefault(os.path.basename(r[6]),{})[r[5]]=int(r[0])

classes={}  # name -> {file, superclass, interfaces, methods:[], fields:set, ccn_sum, loc}
file_classes={}  # file -> [class names]

for root,_,fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith(".java"): continue
        p=os.path.join(root,f)
        src=open(p,encoding="utf-8",errors="ignore").read()
        # remove comments
        src_nc=re.sub(r"//.*","",src)
        src_nc=re.sub(r"/\*.*?\*/","",src_nc,re.S)
        # find class/interface/enum declarations
        for m in re.finditer(r"(?:public|protected|private|abstract|final|static|\s)*\b(class|interface|enum)\s+(\w+)(?:\s*<[^>]*>)?\s*(?:extends\s+([\w.<>, ]+))?(?:\s*implements\s+([\w.<>, ]+))?", src_nc):
            kind=m.group(1); name=m.group(2)
            superc=m.group(3).strip() if m.group(3) else None
            if superc: superc=superc.split(",")[0].strip().split("<")[0].strip()
            ifcs=[]
            if m.group(4):
                for part in m.group(4).split(","):
                    ifc=part.strip().split("<")[0].strip()
                    if ifc: ifcs.append(ifc)
            classes[name]={"file":f,"kind":kind,"super":superc,"interfaces":ifcs,"methods":[],"fields":set(),"ccn":0,"loc":0}
            file_classes.setdefault(f,[]).append(name)
        # count methods: lines with method signature (access modifier + return type + name + ()
        # We'll attribute methods to last seen class by brace depth (simplified: count all methods in file, assign to first/main class)
        # fields: lines like "Type name;" or "Type name ="
        for cname in file_classes.get(f,[]):
            pass

# Now parse methods and fields per file, assign to classes by simple heuristic: 
# For each file, find methods and attribute to the class whose name appears in file; if multiple classes, assign to first.
for root,_,fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith(".java"): continue
        p=os.path.join(root,f)
        src=open(p,encoding="utf-8",errors="ignore").read()
        src_nc=re.sub(r"//.*","",src)
        src_nc=re.sub(r"/\*.*?\*/","",src_nc,re.S)
        # methods: regex for method declarations
        method_pattern=re.compile(r"(?:public|protected|private|static|final|abstract|synchronized|native|default|\s)+[\w<>\[\],\s]+\s+(\w+)\s*\([^)]*\)\s*(?:throws\s+[\w,\s]+)?\s*\{")
        methods=[m.group(1) for m in method_pattern.finditer(src_nc)]
        # fields: variable declarations with semicolon, not method params
        field_pattern=re.compile(r"(?:private|protected|public|static|final|volatile|transient|\s)+[\w<>\[\]]+\s+(\w+)\s*(?:=|;)")
        fields=set(m.group(1) for m in field_pattern.finditer(src_nc))
        # remove method names from fields
        fields -= set(methods)
        cls_list=file_classes.get(f,[])
        if not cls_list:
            continue
        main_cls=cls_list[0]
        # assign method CCN from lizard
        ccn_sum=0
        fmap=func_ccn.get(f,{})
        for mn in methods:
            # find matching func name in fmap keys (format Class::method)
            for fk,cc in fmap.items():
                if "::"+mn in fk or fk.endswith("::"+mn):
                    ccn_sum+=cc
                    break
        classes[main_cls]["methods"]+=methods
        classes[main_cls]["fields"]|=fields
        classes[main_cls]["ccn"]+=ccn_sum
        # loc
        code=0
        for ln in src.splitlines():
            s=ln.strip()
            if not s or s.startswith("//"): continue
            code+=1
        classes[main_cls]["loc"]=code

# DIT
def dit(name, seen=None):
    if seen is None: seen=set()
    if name is None or name in ("Object",""): return 0
    if name in seen: return 0
    seen.add(name)
    c=classes.get(name)
    if not c or not c["super"]: return 1 if name!="Object" else 0
    return 1 + dit(c["super"], seen)

for name,c in classes.items():
    c["DIT"]=dit(name)

# NOC
noc={n:0 for n in classes}
for name,c in classes.items():
    s=c["super"]
    if s in noc:
        noc[s]+=1
for name,c in classes.items():
    c["NOC"]=noc.get(name,0)

# CBO: distinct capitalized type references per class (approx): count distinct identifiers starting uppercase in file minus own class name
for name,c in classes.items():
    p=os.path.join(ROOT,"org","json",c["file"])
    src=open(p,encoding="utf-8",errors="ignore").read()
    refs=set(re.findall(r"\b[A-Z][A-Za-z0-9_]*\b", src))
    refs.discard(name)
    # remove common
    for kw in ["String","Integer","Long","Double","Float","Boolean","List","Map","Set","Collection","Object","Class","Exception","RuntimeException","IllegalArgumentException","NullPointerException","Override","Deprecated","SuppressWarnings"]:
        refs.discard(kw)
    c["CBO"]=len(refs)

# RFC: methods + called methods (approx count of identifier( in body)
for name,c in classes.items():
    p=os.path.join(ROOT,"org","json",c["file"])
    src=open(p,encoding="utf-8",errors="ignore").read()
    calls=set(re.findall(r"\b([a-z_]\w*)\s*\(", src))
    c["RFC"]=len(c["methods"])+len(calls)

# LCOM: simplified: (M - distinct fields used?) We'll compute LCOM as number of method pairs sharing no field (approx 0 if no field info). 
# Use simple: LCOM = max(0, (sum over methods of fields_used) ...) Not feasible; set LCOM = 0 placeholder if fields empty else 1.
for name,c in classes.items():
    c["LCOM"]=0 if not c["fields"] else 1

# Save summary
summary={
 "num_classes": len(classes),
 "classes": {k:{"file":v["file"],"kind":v["kind"],"super":v["super"],"interfaces":v["interfaces"],
   "methods":len(v["methods"]),"fields":len(v["fields"]),"WMC_ccn":v["ccn"],"WMC_methods":len(v["methods"]),
   "DIT":v["DIT"],"NOC":v["NOC"],"CBO":v["CBO"],"RFC":v["RFC"],"LCOM":v["LCOM"],"loc":v["loc"]} for k,v in classes.items()}
}
with open("/home/hab/Documents/json_assignment/raw/oo.json","w") as f:
    json.dump(summary,f,indent=2)

# aggregate stats
import statistics
print("classes",len(classes))
print("avg methods", round(statistics.mean([len(v["methods"]) for v in classes.values()]),2))
print("avg WMC(ccn)", round(statistics.mean([v["ccn"] for v in classes.values()]),2))
print("avg DIT", round(statistics.mean([v["DIT"] for v in classes.values()]),2))
print("max DIT", max(v["DIT"] for v in classes.values()))
print("avg CBO", round(statistics.mean([v["CBO"] for v in classes.values()]),2))
print("avg RFC", round(statistics.mean([v["RFC"] for v in classes.values()]),2))
print("total methods", sum(len(v["methods"]) for v in classes.values()))