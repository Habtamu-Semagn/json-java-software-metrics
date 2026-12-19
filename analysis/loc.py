import os, json

ROOT = "/tmp/scratchpad/jsonjava"
def count(path):
    files=0; total=0; code=0; comment=0; blank=0
    for root,_,fs in os.walk(path):
        for f in fs:
            if not f.endswith(".java"): continue
            p=os.path.join(root,f)
            files+=1
            try:
                lines=open(p,encoding="utf-8",errors="ignore").read().splitlines()
            except: continue
            total+=len(lines)
            in_block=False
            for ln in lines:
                s=ln.strip()
                if not s:
                    blank+=1; continue
                if in_block:
                    comment+=1
                    if "*/" in s: in_block=False
                    continue
                if s.startswith("//"):
                    comment+=1; continue
                if s.startswith("/*"):
                    comment+=1
                    if "*/" not in s: in_block=True
                    continue
                code+=1
    return {"files":files,"total":total,"code":code,"comment":comment,"blank":blank}

main=count(os.path.join(ROOT,"src/main/java"))
test=count(os.path.join(ROOT,"src/test/java"))
allc=count(ROOT)
print("main",main)
print("test",test)
print("all",allc)
with open("/home/hab/Documents/json_assignment/raw/loc.json","w") as f:
    json.dump({"main":main,"test":test,"all_java":allc},f,indent=2)