from fpdf import FPDF
import os
OUT="/home/hab/Documents/json_assignment"
CHARTS=OUT+"/charts"
OUTPDF=OUT+"/report.pdf"

class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica","B",10)
        self.cell(0,7,"Software Metrics Analysis - org.json (stleary/JSON-java)",align="C",new_x="LMARGIN",new_y="NEXT")
        self.ln(1)
    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica","I",8)
        self.cell(0,8,f"Page {self.page_no()}",align="C")
    def h1(self,t):
        self.set_font("Helvetica","B",13); self.ln(3)
        self.cell(0,7,t,new_x="LMARGIN",new_y="NEXT"); self.ln(1)
    def h2(self,t):
        self.set_font("Helvetica","B",10.5); self.ln(1.5)
        self.cell(0,6,t,new_x="LMARGIN",new_y="NEXT"); self.ln(0.5)
    def para(self,t):
        self.set_font("Helvetica","",9.5)
        self.set_x(self.l_margin)
        self.multi_cell(0,4.5,t); self.ln(1)
    def bullet(self,t):
        self.set_font("Helvetica","",9.5)
        self.set_x(self.l_margin)
        self.multi_cell(0,4.5,"- "+t)
    def table(self,header,rows,widths=None,fs=8.5):
        if widths is None: widths=[190/len(header)]*len(header)
        self.set_font("Helvetica","B",fs)
        for i,h in enumerate(header):
            self.cell(widths[i],6,h,border=1)
        self.ln()
        self.set_font("Helvetica","",fs)
        for row in rows:
            for i,v in enumerate(row):
                self.cell(widths[i],5.5,str(v),border=1)
            self.ln()
        self.ln(1.5)
    def img(self,name,w=165):
        self.image(os.path.join(CHARTS,name),w=w); self.ln(2)

pdf=PDF(); pdf.set_auto_page_break(auto=True,margin=12); pdf.add_page()

# 1 Project overview
pdf.h1("1. Project Overview")
pdf.para("This report measures the open-source Java library org.json (stleary/JSON-java). "
         "It is a small, dependency-free JSON processing library. The goal is to evaluate size, "
         "complexity, maintainability, quality, requirements change, and process metrics, then "
         "recommend improvements. The system was selected because it meets all assignment criteria: "
         "Java 8, Public Domain license, builds with one javac command, no runtime dependencies, "
         "automated JUnit tests, 29 tagged releases, and 540 closed issues.")
pdf.h2("System description")
pdf.para("Project: stleary/JSON-java. Language: Java (source/target 1.8). Build: Maven and Gradle. "
         "License: Public Domain. No runtime dependencies. Provides JSONObject, JSONArray, "
         "JSONTokener, XML, CDL, Cookie, HTTP, JSONML, JSONPointer, Property classes. "
         "Hosted on GitHub. Latest release tag: 20261213.")
pdf.h2("Team members")
pdf.table(["Name","Student ID","Role"],
          [["Member 1","ID-1","Size and complexity metrics"],
           ["Member 2","ID-2","Quality and test metrics"],
           ["Member 3","ID-3","Requirements and process metrics"],
           ["Member 4","ID-4","Report and presentation"]],
          widths=[60,50,80])
pdf.para("Names and IDs to be filled in for the final submission.")

# 2 GQM
pdf.h1("2. Goals, Questions and Metrics (GQM)")
pdf.para("The assignment requires at least three goals, each with questions, with every metric "
         "linked to a question. The table below defines three goals.")
pdf.table(["Goal","Questions","Metrics"],
          [["G1: Evaluate maintainability of org.json",
            "How complex is the code? How maintainable is each module?",
            "CCN (sum/avg/max), MI (raw/scaled), Halstead (V,D,E,B), WMC, CBO, RFC, DIT, NOC, LCOM"],
           ["G2: Evaluate quality and testing",
            "How many defects? How effective are tests? How much duplication?",
            "Defect density, MTTR, test coverage, test pass rate, DRE, duplication %"],
           ["G3: Evaluate requirements change and process",
            "How volatile are requirements? How efficient is change handling?",
            "Volatility, stability, traceability, closure rate, implementation time, change impact, review efficiency, effort, schedule/cost variance, commits, releases"]],
          widths=[52,68,70],fs=8)

# 3 Data collection process
pdf.h1("3. Data Collection Process")
pdf.para("Tools used: lizard (cyclomatic complexity), a custom Python Halstead tokenizer, a "
         "custom Python object-oriented metrics parser, JaCoCo (coverage), Maven (build/test), "
         "git (process and release metrics), and the GitHub REST API (issues and MTTR). "
         "Scripts are stored in analysis/ and raw outputs in raw/.")
pdf.table(["Step","Tool / script","Output"],
          [["Clone repo at tag","git worktree","/tmp/scratchpad/jsonjava_*"],
           ["Count LOC","analysis/loc.py","raw/loc.json"],
           ["Cyclomatic complexity","lizard --csv","raw/ccn.csv"],
           ["Halstead","analysis/halstead.py","raw/halstead.json"],
           ["Maintainability index","analysis/mi.py","raw/mi.json"],
           ["OO metrics","analysis/oo.py + recompute","raw/oo.json"],
           ["Coverage","JaCoCo via Maven","target/site/jacoco"],
           ["Tests","mvn test","838 tests, 0 failures"],
           ["Issues / MTTR","GitHub REST API","raw/mttr.json"],
           ["Duplication","exact-line Python counter","raw/duplication.json"]],
          widths=[45,75,70],fs=8)

# 4 System description / selection
pdf.h1("4. System Description and Selection")
pdf.para("org.json meets all selection criteria: main code 5,397 SLOC across 26 files and 42 classes "
         "(above 3,000 lines and 30 classes); 1,538 commits over 192 months (above 6 months and 100 "
         "commits); 540 closed issues (above 30); 29 tagged releases; builds and runs; 60 JUnit test "
         "files; Public Domain license; not a tutorial or template.")

# 5 Size metrics
pdf.h1("5. Size Metrics")
pdf.table(["Metric","Main","Test","Total"],
          [["Java files",26,60,86],
           ["Total lines",11786,16516,28302],
           ["Code lines (SLOC)",5397,11608,17005],
           ["Comment lines",5528,3164,8692],
           ["Blank lines",861,1744,2605]],
          widths=[55,45,45,45])
pdf.para("Handwritten code is 17,005 SLOC, well above the 3,000 minimum. The library is compact: "
         "26 main files, 42 classes.")

# 6 Complexity
pdf.h1("6. Complexity Metrics (Cyclomatic)")
pdf.table(["Scope","Functions","Sum CCN","Avg CCN","Max CCN"],
          [["Main",510,5096,9.99,206],
           ["Test",837,10181,12.16,180],
           ["Total",1347,15277,11.34,206]],
          widths=[40,45,45,30,30])
pdf.para("The worst case is XML.parse with CCN 206 (not 68; the earlier 68 value belongs to "
         "XMLTokener.nextToken). Average CCN 9.99 is at the top of the simple band.")
pdf.para("Benchmark (common band): 1-10 simple, 11-20 moderate, 21-50 complex, >50 untestable. "
         "The average (9.99) is simple, but the maximum (206) is untestable and needs refactoring.")
pdf.img("ccn_dist.png")

# 7 Halstead
pdf.h1("7. Halstead Metrics (main sources)")
pdf.table(["Metric","Value"],
          [["Distinct operators (n1)",74],
           ["Distinct operands (n2)",1537],
           ["Total operators (N1)",18017],
           ["Total operands (N2)",18871],
           ["Vocabulary (n)",1611],
           ["Length (N)",36888],
           ["Volume (V)",392995],
           ["Difficulty (D)",454.28],
           ["Effort (E)",178529507],
           ["Time (seconds)",9918306],
           ["Estimated bugs (B)",131.0]],
          widths=[95,95])
pdf.para("Difficulty D = (n1/2) x (N2/n2). It is high (454.28) because operands are reused heavily: "
         "N2 (18,871) is much larger than n2 (1,537), so N2/n2 is large. This is not an "
         "operators-to-operands ratio issue. Halstead is computed for the whole main source set; "
         "per-file volume is used in the maintainability index.")

# 8 MI
pdf.h1("8. Maintainability Index")
pdf.table(["Metric","Value"],
          [["Average MI (raw)",-0.84],
           ["Average MI (scaled 0-100)",20.57],
           ["Minimum MI (scaled)",0],
           ["Maximum MI (scaled)",52.21]],
          widths=[95,95])
pdf.para("Formula used: MI = 171 - 5.2*ln(V) - 0.23*CCN - 16.2*ln(LOC), computed per file, "
         "then scaled to 0-100 by MI*100/171 and clamped at 0. Many files clamp to 0 because their "
         "raw MI is negative (large volume, complexity and size).")
pdf.para("Benchmark: MI >= 85 highly maintainable; 65-84 moderate; <65 low. Average scaled MI 20.57 "
         "is low. Small classes (JSONException, JSONString) score best; JSONObject, JSONArray and "
         "XML score worst.")
pdf.img("mi_by_file.png")

# 9 OO
pdf.h1("9. Object-Oriented Metrics")
pdf.table(["Metric","Average per class"],
          [["Classes (count)",42],
           ["Methods per class",12.14],
           ["WMC (CCN sum)",121.33],
           ["DIT (depth)",1.24],
           ["Max DIT",3],
           ["NOC (children)",0.17],
           ["CBO (coupling)",78.1],
           ["RFC",92.43],
           ["Total methods (main)",510],
           ["LCOM (disjoint method pairs)",163.17]],
          widths=[95,95])
pdf.para("Reconciliation: WMC is the sum of CCN over the methods of a class. The total (5,096) "
         "matches the main CCN sum exactly (510 functions). Methods per class is 12.14 because "
         "WMC counts methods (510), not the earlier 956 regex over-count. DIT max is 3 "
         "(JSONPointerException -> JSONException). NOC averages 0.17 (JSONException has one "
         "subclass). CBO and RFC are high because utility classes reference many types.")
pdf.para("LCOM is LCOM1: number of method pairs with disjoint field sets. Higher is worse "
         "cohesion. Average 163.17 disjoint pairs per class.")
pdf.img("oo_avg.png")

# 10 Quality
pdf.h1("10. Quality Metrics")
pdf.table(["Metric","Value"],
          [["Closed issues (total)",540],
           ["Estimated closed issues (non-PR)",216],
           ["Main code (KLOC)",5.40],
           ["Defect density (bugs/KLOC)",40.0],
           ["MTTR, issues (hours)",1944.9],
           ["MTTR, issues (days)",81.0],
           ["Duplication (exact lines) %",50.95],
           ["Automated tests",60],
           ["Test code (SLOC)",11608],
           ["Test coverage, line %",90.3],
           ["Test coverage, branch %",84.3],
           ["Test pass rate %",100.0],
           ["Defect removal efficiency","N/A"]],
          widths=[95,95])
pdf.para("Defect density formula: estimated closed issues (non-PR) / main code KLOC = 216 / 5.40 = "
         "40.0 bugs/KLOC. The repo has no 'bug' label, so defects are proxied by closed issues that "
         "are not pull requests. From a 300-item sample, 40% are pure issues, so 540 x 0.4 = 216.")
pdf.para("MTTR is the average time from issue creation to close for the 120 sampled pure issues.")
pdf.para("Duplication is exact repeated stripped code lines (50.95%). This counts repeated single "
         "lines (braces, common statements) and is not block-level duplication; PMD CPD / SonarQube "
         "were not available, so block-level duplication is not measured.")
pdf.para("Test coverage from JaCoCo: 90.3% line, 84.3% branch, 93.0% method. Test pass rate: "
         "832 passed, 6 skipped, 0 failed out of 838 (100% of executed).")
pdf.para("Defect removal efficiency (DRE) is not available: no defect injection/escape data exists "
         "in the public repository. Assumption: DRE cannot be computed; reported as not measured.")

# 11 Requirements change
pdf.h1("11. Requirements Change Metrics (2024-12-24 to 2025-12-24)")
pdf.table(["Metric","Value"],
          [["Commits in range",145],
           ["Files changed",37],
           ["Total Java files (end)",84],
           ["Insertions",3004],
           ["Deletions",832],
           ["Volatility (files)",0.44],
           ["Volatility (lines)",0.11],
           ["Stability",0.56],
           ["Traceability (commits w/ issue ref)",0.39]],
          widths=[95,95])
pdf.para("Volatility (files) = changed files / total Java files at the target release = 37/84 = 0.44. "
         "Volatility (lines) = (insertions + deletions) / total Java lines at the base release = "
         "3836/34019 = 0.11. Stability = 1 - volatility (files) = 0.56. These are code-churn "
         "proxies for requirements change, not direct requirements data.")
pdf.para("Traceability = commits referencing an issue or PR / total commits = 56/145 = 0.39. This "
         "measures commit-to-issue links, not requirements-to-code links.")

# 12 Process metrics
pdf.h1("12. Process Metrics")
pdf.table(["Metric","Value"],
          [["Total commits",1538],
           ["Contributors",142],
           ["First commit","2010-12-21"],
           ["Last commit","2026-12-16"],
           ["Duration (months)",192],
           ["Commits per month",8.0],
           ["Tagged releases",29]],
          widths=[95,95])

# 13 Two-version comparison
pdf.h1("13. Two-Version Comparison")
pdf.para("Metrics recomputed for two tagged releases: 20241224 (version A) and 20251224 (version B).")
pdf.table(["Metric","v20241224","v20251224","Change"],
          [["Main SLOC",4815,5155,"+340"],
           ["Test SLOC",10029,10860,"+831"],
           ["Classes",37,40,"+3"],
           ["CCN functions (main)",441,483,"+42"],
           ["CCN sum (main)",4543,4868,"+325"],
           ["CCN avg (main)",10.30,10.08,"-0.22"],
           ["CCN max (main)",173,198,"+25"],
           ["Halstead volume",424139,434330,"+10191"],
           ["Halstead difficulty",546.72,520.86,"-25.86"],
           ["MI scaled (avg)",21.15,20.75,"-0.40"],
           ["Methods per class",11.92,12.07,"+0.15"],
           ["WMC (avg CCN)",122.78,121.70,"-1.08"],
           ["DIT (avg)",1.27,1.25,"-0.02"],
           ["CBO (avg)",59.46,74.45,"+14.99"],
           ["RFC (avg)",76.38,91.40,"+15.02"],
           ["LCOM (avg disjoint pairs)",90.81,152.60,"+61.79"]],
          widths=[62,40,40,48],fs=8)

# 14 Benchmarks
pdf.h1("14. Industry Benchmarks")
pdf.table(["Metric","Value","Benchmark","Verdict"],
          [["CCN avg",9.99,"1-10 simple","OK (borderline)"],
           ["CCN max",206,">50 untestable","Poor (XML.parse)"],
           ["MI scaled avg",20.57,">=85 good, <65 poor","Poor"],
           ["Duplication %",50.95,"<5 good, >10 high","High (exact-line)"],
           ["Test coverage",90.3,">=80 good","Good"],
           ["Defect density",40.0,"1-25 typical","High (proxy)"],
           ["MTTR (issues)",1944.9,"lower better","Long"]],
          widths=[42,30,62,56],fs=8)

# 15 Evaluation
pdf.h1("15. Evaluation")
pdf.para("Strengths: small and dependency-free, long history, many releases, good test suite, "
         "Public Domain license, builds with Java 8, high test coverage (90.3%).")
pdf.para("Weaknesses: high cyclomatic complexity in XML/JSONML/JSONObject; high coupling (CBO) "
         "and RFC; high exact-line duplication (50.95%); low maintainability index (20.57); "
         "long MTTR for issues (1944.9 h); rising CBO/RFC/LCOM between releases.")

# 16 Recommendations
pdf.h1("16. Recommendations")
pdf.h2("Refactoring")
pdf.bullet("Refactor XML.parse (CCN 206), JSONML.parse (171) and XMLTokener.nextToken (68) into smaller methods.")
pdf.bullet("Reduce duplication by extracting common parsing/serialization helpers.")
pdf.bullet("Split JSONObject and JSONArray responsibilities to lower WMC, CBO and RFC.")
pdf.h2("Process")
pdf.bullet("Add JaCoCo and SpotBugs/Checkstyle to CI; keep coverage above 80%.")
pdf.bullet("Improve issue triage to reduce MTTR; close stale issues.")
pdf.bullet("Link commits and PRs to issues for traceability (currently 0.39).")
pdf.h2("Code review policy")
pdf.bullet("Require review of any method with CCN above 10 before merge.")
pdf.bullet("Reject PRs that reduce test coverage below 80%.")
pdf.bullet("Require a changelog entry and issue link for every PR.")
pdf.bullet("Limit method length and class size in style checks.")

# 17 Lessons learned
pdf.h1("17. Lessons Learned")
pdf.bullet("Code-churn metrics are proxies for requirements change and must be labeled as such.")
pdf.bullet("Regex-based OO metrics must be reconciled with complexity tool output.")
pdf.bullet("Exact-line duplication overstates duplication; block-level tools are needed.")
pdf.bullet("Missing data (effort, schedule, cost) should be stated with assumptions, not left blank.")

# 18 Conclusion
pdf.h1("18. Conclusion")
pdf.para("org.json meets all assignment selection criteria. It is a compact, well-tested library with "
         "moderate complexity concentrated in a few classes. Maintainability is limited by high "
         "coupling, RFC and duplication. The report recommends targeted refactoring and process "
         "improvements.")

# 19 Approval one-pager
pdf.h1("19. Approval (One-Page Sign-Off)")
pdf.table(["Role","Name","Signature","Date"],
          [["Project owner","__________","__________","__________"],
           ["Reviewer 1","__________","__________","__________"],
           ["Reviewer 2","__________","__________","__________"],
           ["Instructor","__________","__________","__________"]],
          widths=[40,50,50,50])
pdf.para("Approval status: Pending. Raw metric data and tool outputs are provided in raw/ and "
         "analysis/.")

print("pages", len(pdf.pages))
data = pdf.output()
open(OUTPDF,"wb").write(data)
print("PDF written", OUTPDF)
