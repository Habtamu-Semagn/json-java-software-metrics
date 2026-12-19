import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import json, csv, os

OUT="/home/hab/Documents/json_assignment/charts"

# Chart 1: LOC by release
releases=["2024-12-24","2025-12-24","2026-12-13"]
loc=[4815,5155,5397]
plt.figure(figsize=(6,4))
plt.bar(releases,loc,color="#4C72B0")
plt.title("Main source LOC by release")
plt.ylabel("Code lines")
for i,v in enumerate(loc): plt.text(i,v+50,str(v),ha="center")
plt.tight_layout()
plt.savefig(os.path.join(OUT,"loc_by_release.png")); plt.close()

# Chart 2: CCN distribution (main functions)
ccns=[int(r[0]) for r in csv.reader(open("/home/hab/Documents/json_assignment/raw/ccn.csv")) if r and r[0].isdigit() and "src/main" in r[6]]
plt.figure(figsize=(6,4))
plt.hist(ccns,bins=[0,2,5,10,20,40,80,250],color="#55A868",edgecolor="white")
plt.title("Cyclomatic complexity distribution (main)")
plt.xlabel("CCN"); plt.ylabel("Functions")
plt.tight_layout()
plt.savefig(os.path.join(OUT,"ccn_dist.png")); plt.close()

# Chart 3: MI scaled per file (sorted)
mi=json.load(open("/home/hab/Documents/json_assignment/raw/mi.json"))["files"]
mi_sorted=sorted(mi,key=lambda x:x["MI_scaled"])
names=[m["file"].replace(".java","") for m in mi_sorted]
vals=[m["MI_scaled"] for m in mi_sorted]
plt.figure(figsize=(8,5))
plt.barh(names,vals,color="#C44E52")
plt.title("Maintainability Index (scaled) by file")
plt.xlabel("MI (scaled 0-100)")
plt.tight_layout()
plt.savefig(os.path.join(OUT,"mi_by_file.png")); plt.close()

# Chart 4: OO metrics averages
oo=json.load(open("/home/hab/Documents/json_assignment/raw/oo.json"))
import statistics
classes=oo["classes"]
avg_methods=sum(c["methods"] for c in classes.values())/len(classes)
avg_wmc=sum(c["WMC_ccn"] for c in classes.values())/len(classes)
avg_dit=sum(c["DIT"] for c in classes.values())/len(classes)
avg_cbo=sum(c["CBO"] for c in classes.values())/len(classes)
avg_rfc=sum(c["RFC"] for c in classes.values())/len(classes)
labels=["Methods","WMC","DIT","CBO","RFC"]
vals=[avg_methods,avg_wmc,avg_dit,avg_cbo,avg_rfc]
plt.figure(figsize=(6,4))
plt.bar(labels,vals,color="#8172B2")
plt.title("Average OO metrics per class")
plt.tight_layout()
plt.savefig(os.path.join(OUT,"oo_avg.png")); plt.close()
print("charts done")
# Chart 5: OO metrics comparison across versions
import numpy as np
versions=["2024-12-24","2025-12-24","2026-12-13"]
cbo=[59.46,74.45,78.1]
rfc=[76.38,91.40,92.43]
lcom=[90.81,152.60,163.17]
x=np.arange(len(versions))
w=0.25
plt.figure(figsize=(7,4))
plt.bar(x-w,cbo,w,label="CBO")
plt.bar(x,rfc,w,label="RFC")
plt.bar(x+w,lcom,w,label="LCOM")
plt.xticks(x,versions)
plt.title("OO metrics comparison across versions")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUT,"comparison_oo.png")); plt.close()
print("chart 5 done")
