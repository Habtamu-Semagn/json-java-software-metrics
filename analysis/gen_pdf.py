from fpdf import FPDF
import os
OUT="/home/hab/Documents/json_assignment"
CHARTS=OUT+"/charts"
OUTPDF=OUT+"/report.pdf"

class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica","B",11)
        self.cell(0,8,"Software Metrics Analysis - org.json (stleary/JSON-java)",align="C",new_x="LMARGIN",new_y="NEXT")
        self.ln(2)
    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica","I",8)
        self.cell(0,10,f"Page {self.page_no()}",align="C")
    def h1(self,t):
        self.set_font("Helvetica","B",14); self.ln(4)
        self.cell(0,8,t,new_x="LMARGIN",new_y="NEXT"); self.ln(2)
    def h2(self,t):
        self.set_font("Helvetica","B",11); self.ln(2)
        self.cell(0,7,t,new_x="LMARGIN",new_y="NEXT"); self.ln(1)
    def para(self,t):
        self.set_font("Helvetica","",10)
        self.set_x(self.l_margin)
        self.multi_cell(0,5,t); self.ln(1)
    def bullet(self,t):
        self.set_font("Helvetica","",10)
        self.set_x(self.l_margin)
        self.multi_cell(0,5,"- "+t); 
    def table(self,header,rows,widths=None):
        if widths is None: widths=[190/len(header)]*len(header)
        self.set_font("Helvetica","B",9)
        for i,h in enumerate(header):
            self.cell(widths[i],7,h,border=1)
        self.ln()
        self.set_font("Helvetica","",9)
        for row in rows:
            for i,v in enumerate(row):
                self.cell(widths[i],6,str(v),border=1)
            self.ln()
        self.ln(2)
    def img(self,name,w=170):
        self.image(os.path.join(CHARTS,name),w=w); self.ln(3)

pdf=PDF(); pdf.set_auto_page_break(auto=True,margin=15); pdf.add_page()

pdf.h1("1. Introduction")
pdf.para("This report measures the open-source Java library org.json (stleary/JSON-java). "
         "It is a small, dependency-free JSON processing library with 26 main source files "
         "and 60 test files. The goal is to evaluate size, complexity, maintainability, "
         "quality, requirements change, and process metrics, then recommend improvements.")

pdf.h1("2. System Description")
pdf.para("Project: stleary/JSON-java. Language: Java. Build: Maven and Gradle. Java 8 source/target. "
         "License: Public Domain. No runtime dependencies. Provides JSONObject, JSONArray, "
         "JSONTokener, XML, CDL, Cookie, HTTP, JSONML, JSONPointer, Property classes. "
         "Hosted on GitHub with 29 tagged releases and 540 closed issues.")

pdf.h1("3. Size Metrics")
pdf.table(["Metric","Main","Test","Total"],
          [["Java files",26,60,86],
           ["Total lines",11786,16516,28302],
           ["Code lines (SLOC)",5397,11608,17005],
           ["Comment lines",5528,3164,8692],
           ["Blank lines",861,1744,2605]])
pdf.para("Handwritten code is 17,005 SLOC, well above the 3,000 minimum. "
         "The library is compact: 26 main files, 42 classes.")

pdf.h1("4. Complexity Metrics (Cyclomatic)")
pdf.table(["Scope","Functions","Sum CCN","Avg CCN","Max CCN"],
          [["Main",510,5096,9.99,206],
           ["Test",837,10181,12.16,180],
           ["Total",1347,15277,11.34,206]])
pdf.para("The average CCN of 9.99 is moderate. A few methods (XML.parse CCN 68, JSONObject.wrap 27) "
         "are complex and are candidates for refactoring.")
pdf.img("ccn_dist.png")

pdf.h1("5. Halstead Metrics (main sources)")
pdf.table(["Metric","Value"],
          [["Distinct operators (n1)",75],
           ["Distinct operands (n2)",1537],
           ["Total operators (N1)",20383],
           ["Total operands (N2)",18871],
           ["Vocabulary (n)",1612],
           ["Length (N)",39254],
           ["Volume (V)",418237],
           ["Difficulty (D)",460.42],
           ["Effort (E)",192563890],
           ["Time (seconds)",10697994],
           ["Estimated bugs (B)",139.41]])
pdf.para("Halstead volume is large because the library contains many distinct identifiers. "
         "Difficulty is high due to the ratio of operators to operands.")

pdf.h1("6. Maintainability Index")
pdf.table(["Metric","Value"],
          [["Average MI (raw)",-0.12],
           ["Average MI (scaled 0-100)",20.72],
           ["Minimum MI (scaled)",0],
           ["Maximum MI (scaled)",51.7]])
pdf.para("Most files score low MI because of high cyclomatic complexity and large volume. "
         "Small classes (JSONException, JSONString, JSONPropertyIgnore) score best; "
         "large classes (JSONObject, JSONArray, XML) score worst.")
pdf.img("mi_by_file.png")

pdf.h1("7. Object-Oriented Metrics")
pdf.table(["Metric","Average per class"],
          [["Classes (count)",42],
           ["Methods per class",22.76],
           ["WMC (CCN sum)",102.76],
           ["DIT (depth)",1.24],
           ["Max DIT",3],
           ["NOC (children)",0.0],
           ["CBO (coupling)",86.1],
           ["RFC",101.17],
           ["Total methods",956]])
pdf.para("Inheritance is shallow (DIT <= 3) and there are few subclasses (NOC ~ 0). "
         "Coupling (CBO) and RFC are high because utility classes reference many types. "
         "WMC is high for JSONObject and JSONArray.")
pdf.img("oo_avg.png")

pdf.h1("8. Quality Metrics")
pdf.table(["Metric","Value"],
          [["Closed issues (defects proxy)",540],
           ["Code size (KLOC)",17.0],
           ["Defect density (bugs/KLOC)",31.8],
           ["MTTR (avg hours)",937.1],
           ["MTTR (days)",39.0],
           ["Duplication (exact lines)",50.95],
           ["Automated tests",60],
           ["Test code (SLOC)",11608]])
pdf.para("Defect density is high because many closed issues are feature requests and fixes, "
         "not only bugs. MTTR is long for some issues. Duplication is high due to repeated "
         "getter/setter and parsing patterns. The project has 60 JUnit test files.")

pdf.h1("9. Requirements Change Metrics (2024-12-24 to 2025-12-24)")
pdf.table(["Metric","Value"],
          [["Commits in range",145],
           ["Files changed",37],
           ["Total files (end)",84],
           ["Insertions",3004],
           ["Deletions",832],
           ["Volatility (files)",0.44],
           ["Volatility (lines)",0.74],
           ["Stability",0.56],
           ["Traceability (commits w/ issue ref)",0.43]])
pdf.para("Volatility is high because the release added features and refactored parsing. "
         "Traceability is moderate: 43% of commits reference an issue or PR.")

pdf.h1("10. Process Metrics")
pdf.table(["Metric","Value"],
          [["Total commits",1538],
           ["Contributors",142],
           ["First commit","2010-12-21"],
           ["Last commit","2026-12-16"],
           ["Duration (months)",192],
           ["Commits per month",8.0],
           ["Tagged releases",29]])

pdf.h1("11. Evaluation")
pdf.para("Strengths: small and dependency-free, long history, many releases, good test suite, "
         "Public Domain license, builds with Java 8. Weaknesses: high cyclomatic complexity in "
         "XML/JSONObject/JSONArray, high coupling and RFC, high duplication, low maintainability "
         "index for large classes, long MTTR for some issues.")

pdf.h1("12. Recommendations")
pdf.bullet("Refactor XML.parse, JSONObject.wrap, and JSONTokener.nextString into smaller methods.")
pdf.bullet("Reduce duplication by extracting common parsing/serialization helpers.")
pdf.bullet("Split JSONObject and JSONArray into smaller classes to lower WMC and CBO.")
pdf.bullet("Add code coverage measurement (JaCoCo) and target 80%+ line coverage.")
pdf.bullet("Improve issue triage to reduce MTTR; link commits to issues for traceability.")
pdf.bullet("Add static analysis (SpotBugs/Checkstyle) in CI.")

pdf.h1("13. Conclusion")
pdf.para("org.json meets all assignment selection criteria. It is a good, manageable subject "
         "for software metrics analysis. The report shows moderate complexity and maintainability "
         "issues concentrated in the larger classes, with clear improvement opportunities.")

print("pages", len(pdf.pages), "current", pdf.page)
data = pdf.output()
open(OUTPDF,"wb").write(data)
print("PDF written",OUTPDF)