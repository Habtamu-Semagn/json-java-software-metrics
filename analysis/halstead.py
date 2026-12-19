import os, re, json, math

ROOT="/tmp/scratchpad/jsonjava/src/main/java"
# operator tokens (multi-char first)
OP_PATTERN = re.compile(r"""
    ==|!=|<=|>=|&&|\|\||\+\+|--|<<=|>>=|>>>|<<|>>|>>>|\+=|-=|\*=|/=|%=|&=|\|=|\^=|->|::|[+\-*/%=&|^!~<>?:;,.()\[\]{}]
""", re.X)
KEYWORDS = {"if","else","for","while","do","switch","case","break","continue","return","try","catch","finally","throw","throws","new","class","interface","enum","extends","implements","import","package","public","private","protected","static","final","abstract","synchronized","volatile","transient","native","strictfp","default","void","int","long","short","byte","char","boolean","float","double","String","var","instanceof","assert","super","this","null","true","false"}

def tokenize(path):
    text=open(path,encoding="utf-8",errors="ignore").read()
    # remove comments
    text=re.sub(r"//.*","",text)
    text=re.sub(r"/\*.*?\*/","",text,re.S)
    # remove string literals -> placeholder operand
    text=re.sub(r'"(?:\\.|[^"\\])*"','"STR"',text)
    text=re.sub(r"'(?:\\.|[^'\\])*'", "'CHR'", text)
    ops=[]; operands=[]
    i=0
    # simple scan
    for m in re.finditer(r'[A-Za-z_]\w*|\d+\.?\d*([eE][+-]?\d+)?|==|!=|<=|>=|&&|\|\||\+\+|--|<<=|>>=|>>>|<<|>>|>>>|\+=|-=|\*=|/=|%=|&=|\|=|\^=|->|::|[+\-*/%=&|^!~<>?:;,.()\[\]{}]', text):
        t=m.group(0)
        if t in KEYWORDS or not t.isidentifier() or t.isdigit() or t in ("STR","CHR"):
            # operator if keyword or symbol or literal? treat literals as operands
            if t.isidentifier() and t not in KEYWORDS and t not in ("STR","CHR"):
                operands.append(t)
            elif t in ("STR","CHR") or t[0].isdigit():
                operands.append(t)
            else:
                ops.append(t)
        else:
            operands.append(t)
    return ops,operands

all_ops=[]; all_operands=[]
nfiles=0
for root,_,fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith(".java"): continue
        nfiles+=1
        o,op=tokenize(os.path.join(root,f))
        all_ops+=o; all_operands+=op

from collections import Counter
c1=Counter(all_ops); c2=Counter(all_operands)
n1=len(c1); n2=len(c2)
N1=len(all_ops); N2=len(all_operands)
N=N1+N2; n=n1+n2
V=N*math.log2(n) if n>0 else 0
D=(n1/2)*(N2/n2) if n2>0 else 0
E=D*V
T=E/18.0
B=V/3000.0
res={"files":nfiles,"n1":n1,"n2":n2,"N1":N1,"N2":N2,"vocabulary":n,"length":N,"volume":round(V,2),"difficulty":round(D,2),"effort":round(E,2),"time_sec":round(T,2),"bugs":round(B,4)}
print(res)
with open("/home/hab/Documents/json_assignment/raw/halstead.json","w") as f:
    json.dump(res,f,indent=2)
    json.dump({"operators":dict(c1),"operands_top":c2.most_common(20)},f,indent=2)