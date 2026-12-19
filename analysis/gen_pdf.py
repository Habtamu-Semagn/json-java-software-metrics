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
        x0=self.l_margin
        if self.get_y()+10 > self.page_break_trigger if hasattr(self,"page_break_trigger") else self.h-self.b_margin:
            self.add_page()
        start_y=self.get_y()
        max_h=0
        for i,h in enumerate(header):
            lines=self.multi_cell(widths[i],5,str(h),border=0,dry_run=True,output="LINES")
            hgt=max(5,len(lines)*5)
            if hgt>max_h: max_h=hgt
        if start_y+max_h > self.h-self.b_margin:
            self.add_page(); start_y=self.get_y()
        y=start_y
        for i,h in enumerate(header):
            self.set_xy(x0+sum(widths[:i]),y)
            self.multi_cell(widths[i],5,str(h),border=1,new_x="RIGHT",new_y="TOP")
        self.set_xy(x0,start_y+max_h)
        self.set_font("Helvetica","",fs)
        for row in rows:
            start_y=self.get_y()
            max_h=0
            for i,v in enumerate(row):
                lines=self.multi_cell(widths[i],5,str(v),border=0,dry_run=True,output="LINES")
                hgt=max(5,len(lines)*5)
                if hgt>max_h: max_h=hgt
            if start_y+max_h > self.h-self.b_margin:
                self.add_page(); start_y=self.get_y()
            for i,v in enumerate(row):
                self.set_xy(x0+sum(widths[:i]),start_y)
                self.multi_cell(widths[i],5,str(v),border=1,new_x="RIGHT",new_y="TOP")
            self.set_xy(x0,start_y+max_h)
        self.ln(1.5)
    def img(self,name,w=165):
        self.image(os.path.join(CHARTS,name),w=w); self.ln(2)

pdf=PDF(); pdf.set_auto_page_break(auto=True,margin=12); pdf.add_page()

# 1 Project overview
pdf.h1("1. Project Overview and Selection")
pdf.para("This report measures the open-source Java library org.json (stleary/JSON-java). "
         "It is a small, dependency-free JSON processing library. The goal is to evaluate size, "
         "complexity, maintainability, quality, requirements change, and process metrics, then "
         "recommend improvements.")
pdf.h2("System description")
pdf.para("Project: stleary/JSON-java. Language: Java (source/target 1.8). Build: Maven and Gradle. "
         "License: Public Domain. No runtime dependencies. Provides JSONObject, JSONArray, "
         "JSONTokener, XML, CDL, Cookie, HTTP, JSONML, JSONPointer, Property classes. "
         "Hosted on GitHub. Latest release tag measured in sections 5-12: 20261213.")
pdf.h2("Selection criteria check")
pdf.table(["Criterion","Required","Actual","Pass"],
          [["Language (Java/C#)","Java or C#","Java 8","Yes"],
           ["SLOC (handwritten)",">=3000","17005","Yes"],
           ["Classes",">=30","42","Yes"],
           ["Git history",">=6 months, >=100 commits","192 months, 1538 commits","Yes"],
           ["Closed bug reports",">=30","152 classified bugs (see 10)","Yes"],
           ["Releases","two with changed requirements","29 tagged releases","Yes"],
           ["Builds and runs","yes","javac + mvn test","Yes"],
           ["Automated tests","yes","838 tests in 60 files","Yes"],
           ["License","open source","Public Domain","Yes"]],
          widths=[45,55,60,30],fs=8)
pdf.h2("Team members")
pdf.table(["Name","Student ID","Role"],
          [["Member 1","ID-1","Size and complexity metrics"],
           ["Member 2","ID-2","Quality and test metrics"],
           ["Member 3","ID-3","Requirements and process metrics"],
           ["Member 4","ID-4","Report and presentation"]],
          widths=[60,50,80])

# 2 GQM
pdf.h1("2. Goals, Questions and Metrics (GQM)")
pdf.para("Three goals follow the standard form: improve (purpose) the (issue) of the (object) "
         "from the (viewpoint) of (stakeholder). Every reported metric is linked to a question.")
pdf.table(["Goal (standard form)","Questions","Metrics"],
          [["G1: Evaluate maintainability of org.json",
            "How complex? How maintainable? How coupled/cohesive?",
            "CCN, MI, Halstead, WMC, CBO, RFC, DIT, NOC, LCOM, LOC, FP"],
           ["G2: Evaluate quality and testing",
            "How many defects? How effective are tests? How much duplication?",
            "Defect density, MTTR, coverage, pass rate, DRE, duplication %, tests"],
           ["G3: Evaluate requirements change and process",
            "How volatile? How efficient is change handling? Effort/schedule?",
            "Volatility, stability, traceability, closure rate, impl. time, change impact, review efficiency, effort, variance, commits, releases"]],
          widths=[62,62,66],fs=7.5)

# 3 Data collection
pdf.h1("3. Data Collection Process")
pdf.para("Tools: lizard (CCN), custom Python Halstead tokenizer, custom OO metrics parser, JaCoCo "
         "(coverage), Maven (build/test), git (process and release metrics), GitHub REST API (issues, "
         "PRs, MTTR), PMD CPD (duplication). Scripts are in analysis/ and raw outputs in raw/.")
pdf.table(["Step","Tool / script","Output"],
          [["Clone repo at tag","git worktree","jsonjava, jsonjava_20241224, jsonjava_20251224"],
           ["Count LOC","analysis/loc.py","raw/loc.json"],
           ["Cyclomatic complexity","lizard --csv","raw/ccn.csv"],
           ["Halstead","analysis/halstead.py","raw/halstead.json"],
           ["Maintainability index","analysis/mi.py (file) + mi_per_method.py","raw/mi.json"],
           ["OO metrics","analysis/oo.py + recompute_oo.py","raw/oo.json"],
           ["Coverage","JaCoCo via Maven","target/site/jacoco"],
           ["Tests","mvn test","838 tests, 0 failures"],
           ["Issues / MTTR","GitHub REST API","raw/mttr.json"],
           ["Duplication","PMD CPD","raw/cpd.xml, raw/duplication.json"],
           ["Version metrics","analysis/analysis_version.py","raw/metrics_*.json"]],
          widths=[45,75,70],fs=8)

# 4 Size metrics
pdf.h1("4. Size Metrics (measured on tag 20261213)")
pdf.table(["Metric","Main","Test","Total"],
          [["Java files",26,60,86],
           ["Total lines",11786,16516,28302],
           ["Code lines (SLOC)",5397,11608,17005],
           ["Comment lines",5528,3164,8692],
           ["Blank lines",861,1744,2605]],
          widths=[55,45,45,45])
pdf.para("Handwritten code is 17,005 SLOC, above the 3,000 minimum. The library is compact: 26 main "
         "files, 42 classes.")

# 5 Complexity
pdf.h1("5. Complexity Metrics (Cyclomatic)")
pdf.table(["Scope","Functions","Sum CCN","Avg CCN","Max CCN"],
          [["Main",510,5096,9.99,206],
           ["Test",837,10181,12.16,180],
           ["Total",1347,15277,11.34,206]],
          widths=[40,45,45,30,30])
pdf.para("Worst case is XML.parse with CCN 206 (XMLTokener.nextToken has 68). Average CCN 9.99 is at "
         "the top of the simple band.")
pdf.para("Benchmark: 1-10 simple, 11-20 moderate, 21-50 complex, >50 untestable. Average (9.99) is "
         "simple, but the maximum (206) is untestable and needs refactoring.")
pdf.img("ccn_dist.png")

# 6 Halstead
pdf.h1("6. Halstead Metrics (main sources)")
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
         "N2 (18,871) is much larger than n2 (1,537). Halstead is computed for the whole main source "
         "set; per-file volume is used in the maintainability index. Project-level \"time\" (9.9 million "
         "seconds) and \"estimated bugs\" (131) are model artifacts of the large code base; per-file "
         "values are used for MI.")
pdf.para("Per-file Halstead volume ranges from 693 (JSONPropertyIgnore) to 132,227 (JSONObject). The "
         "top three files by volume are JSONObject, JSONArray and JSONTokener.")

# 7 MI
pdf.h1("7. Maintainability Index")
pdf.table(["Metric","Value"],
          [["MI per method (raw avg)",113.38],
           ["MI per method (scaled avg)",66.31],
           ["MI per method (min scaled)",12.55],
           ["MI per method (max scaled)",88.43],
           ["MI per file (scaled avg, legacy)",20.57],
           ["MI per file (min scaled)",0],
           ["MI per file (max scaled)",52.21]],
          widths=[95,95])
pdf.para("Per-method MI is computed from lizard per-function data: MI = 171 - 5.2*ln(V) - 0.23*CCN "
         "- 16.2*ln(LOC), with V, CCN and LOC taken per method, then averaged over 510 methods. "
         "The file-level value (20.57) clamps many files to 0 because total CCN and volume are large; "
         "per-method MI avoids this.")
pdf.para("Thresholds (Visual Studio scale for scaled MI): green >=20, yellow 10-19, red <10. The "
         "per-method average (66.31) is green. The original 85/65 thresholds apply to unscaled MI, not "
         "to the scaled value.")
pdf.img("mi_by_file.png")

# 8 OO
pdf.h1("8. Object-Oriented Metrics")
pdf.table(["Metric","Average per class"],
          [["Classes (count)",42],
           ["Methods per class",12.14],
           ["WMC (CCN sum)",121.33],
           ["DIT (depth)",1.24],
           ["Max DIT",3],
           ["NOC (children)",0.17],
           ["CBO (all referenced types)",78.1],
           ["CBO (project classes only)",4.96],
           ["RFC",92.43],
           ["Total methods (main)",510],
           ["LCOM1 (disjoint method pairs)",163.17]],
          widths=[95,95])
pdf.para("Reconciliation: WMC is the sum of CCN over the methods of a class. The total (5,096) matches "
         "the main CCN sum (510 functions). Methods per class is 12.14 because WMC counts methods, not "
         "the earlier regex over-count.")
pdf.para("CBO of 78.1 counts all referenced types, including JDK and standard library types (String, "
         "List, Map, etc.). Coupling to project classes only is 4.96, well below the maximum of 41. "
         "RFC is high because utility classes reference many methods.")
pdf.para("LCOM is LCOM1: number of method pairs with disjoint field sets. Higher is worse cohesion. "
         "Average 163.17 disjoint pairs per class.")
pdf.img("oo_avg.png")

# 9 Quality
pdf.h1("9. Quality Metrics")
pdf.table(["Metric","Value"],
          [["Closed issues",540],
           ["Closed pull requests",525],
           ["Open issues",22],
           ["Open pull requests",6],
           ["Classified bugs (title keywords)",152],
           ["Classified features",146],
           ["Classified questions",32],
           ["Other (build/docs/misc)",210],
           ["Main code (KLOC)",5.40],
           ["Defect density (bugs/KLOC)",28.1],
           ["MTTR, issues (hours)",1897.8],
           ["MTTR, issues (days)",79.1],
           ["MTTR, PRs (hours)",465.7],
           ["Duplication (PMD CPD, block) %",12.62],
           ["Duplication (exact lines, legacy) %",50.95],
           ["Automated tests",838],
           ["Test files",60],
           ["Test code (SLOC)",11608],
           ["Test coverage, line %",90.3],
           ["Test coverage, branch %",84.3],
           ["Test pass rate %",100.0],
           ["Defect removal efficiency","N/A"]],
          widths=[95,95])
pdf.para("Defect density = 152 classified bugs / 5.40 KLOC = 28.1 bugs/KLOC. The repo has no 'bug' "
         "label, so defects are proxied by closed issues whose titles contain bug/fix/error/exception/"
         "regression/CVE keywords. All 540 closed issues were fetched and classified: 152 bugs, "
         "146 features, 32 questions, 210 other.")
pdf.para("MTTR is the average time from creation to close: 1897.8 h for issues, 465.7 h for PRs.")
pdf.para("Duplication: PMD CPD found 46 duplicated blocks (681 extra lines) = 12.62% block-level "
         "duplication. The earlier 50.95% exact-line figure counts repeated single lines (braces, "
         "common statements) and is retained only as an upper bound.")
pdf.para("Test coverage from JaCoCo: 90.3% line, 84.3% branch, 93.0% method. Test pass rate: 832 "
         "passed, 6 skipped, 0 failed out of 838 (100% of executed).")
pdf.para("Defect removal efficiency (DRE) is not available: no defect injection/escape data exists in "
         "the public repository. Assumption: DRE cannot be computed.")

# 10 Requirements change
pdf.h1("10. Requirements Change Metrics (2024-12-24 to 2025-12-24)")
pdf.table(["Metric","Value"],
          [["Commits in range",145],
           ["Files changed",37],
           ["Total Java files (target release)",84],
           ["Insertions",3004],
           ["Deletions",832],
           ["Volatility (files)",0.44],
           ["Volatility (lines)",0.16],
           ["Stability",0.56],
           ["Traceability (commits w/ issue ref)",0.39],
           ["Change request closure rate (issues)",0.961],
           ["Change request closure rate (PRs)",0.989],
           ["Change implementation time (avg days)",4.77],
           ["Change impact (files per commit)",1.17],
           ["Change impact (files per PR, sample)",1.8],
           ["Review efficiency (PRs with comments)",0.922],
           ["Avg comments per PR",3.56]],
          widths=[95,95])
pdf.para("Volatility (files) = changed files / total Java files at target release = 37/84 = 0.44. "
         "Volatility (lines) = (insertions + deletions) / total Java lines at base release = "
         "3836/24459 = 0.16 (base release total lines, main + test). Stability = 1 - 0.44 = 0.56. "
         "These are code-churn proxies for requirements change, not direct requirements data.")
pdf.para("Traceability = commits referencing an issue or PR / total commits = 56/145 = 0.39.")
pdf.para("Closure rate: 540 closed issues / 562 total issues = 96.1%; 525 closed PRs / 531 total PRs "
         "= 98.9%. Implementation time: average 4.77 days from PR creation to close for 61 PRs created "
         "in the interval. Change impact: 1.17 files per commit (144 commits) and 1.8 files per PR "
         "(sample of 5). Review efficiency proxy: 92.2% of PRs received at least one comment "
         "(3.56 comments per PR).")
pdf.para("Effort estimate (COCOMO II basic, organic): 2.4 x 5.4^1.05 = 14.09 person-months, with a "
         "nominal schedule of 2.5 x 14.09^0.38 = 6.83 months. This is a model estimate, not actual "
         "effort. Function points (backfiring): 5397 / 53 = 101.8 FP (estimate).")
pdf.para("Schedule variance and cost variance: not available, because no planned schedule or budget "
         "exists for this open-source project. Assumption: no baseline plan; variance cannot be "
         "computed.")

# 11 Process metrics
pdf.h1("11. Process Metrics")
pdf.table(["Metric","Value"],
          [["Total commits",1538],
           ["Contributors",142],
           ["First commit","2010-12-21"],
           ["Last commit","2026-12-16"],
           ["Duration (months)",192],
           ["Commits per month",8.0],
           ["Tagged releases",29]],
          widths=[95,95])

# 12 Two-version comparison
pdf.h1("12. Two-Version Comparison")
pdf.para("Metrics recomputed for two tagged releases: 20241224 (version A) and 20251224 (version B). "
         "Quality figures are added for the interval.")
pdf.table(["Metric","v20241224","v20251224","Change"],
          [["Main SLOC",4815,5155,"+340"],
           ["Test SLOC",10029,10860,"+831"],
           ["Total lines (main+test)",24459,26428,"+1969"],
           ["Classes",37,40,"+3"],
           ["CCN functions (main)",441,483,"+42"],
           ["CCN sum (main)",4543,4868,"+325"],
           ["CCN avg (main)",10.30,10.08,"-0.22"],
           ["CCN max (main)",173,198,"+25"],
           ["Halstead volume",424139,434330,"+10191"],
           ["Halstead difficulty",546.72,520.86,"-25.86"],
           ["MI per method (scaled)",66.57,66.31,"-0.26"],
           ["MI per file (scaled avg)",21.15,20.75,"-0.40"],
           ["Methods per class",11.92,12.07,"+0.15"],
           ["WMC (avg CCN)",122.78,121.70,"-1.08"],
           ["DIT (avg)",1.27,1.25,"-0.02"],
           ["CBO (avg, all types)",59.46,74.45,"+14.99"],
           ["RFC (avg)",76.38,91.40,"+15.02"],
           ["LCOM (avg disjoint pairs)",90.81,152.60,"+61.79"],
           ["Issues closed in interval",None,61,"-"],
           ["PRs closed in interval",None,61,"-"]],
          widths=[62,40,40,48],fs=7.5)
pdf.para("Interpretation: the code base grew by 340 main SLOC and 3 classes between the two releases. "
         "Complexity per function stayed flat (CCN avg 10.30 to 10.08), but total complexity rose with "
         "size. Coupling (CBO) and RFC rose sharply (+14.99 and +15.02) because new functionality was "
         "added to the large utility classes (JSONObject, JSONArray, XML) rather than new small "
         "classes. LCOM rose from 90.81 to 152.60, indicating lower cohesion, again driven by the "
         "growing JSONObject/JSONArray/XML classes. MI per method stayed stable (~66). The added "
         "functionality (XML, JSONML, configuration classes) increased coupling without refactoring.")
pdf.img("comparison_oo.png")
pdf.para("Quality in the interval: 61 issues and 61 PRs closed; average implementation time 4.77 days; "
         "average 1.8 files touched per PR.")

# 13 Benchmarks
pdf.h1("13. Industry Benchmarks")
pdf.table(["Metric","Value","Benchmark","Verdict","Source"],
          [["CCN avg",9.99,"1-10 simple","OK (borderline)","McCabe"],
           ["CCN max",206,">50 untestable","Poor (XML.parse)","McCabe"],
           ["MI per method (scaled)",66.31,">=20 good (VS scale)","Good","Visual Studio / SEI"],
           ["Duplication (block)",12.62,"<5% good, >10% high","High","PMD CPD / SonarQube"],
           ["Test coverage",90.3,">=80% good","Good","industry practice"],
           ["Defect density",28.1,"1-25 typical","High (proxy)","industry practice"],
           ["MTTR (issues)",1897.8,"lower better","Long","-"],
           ["WMC avg",121.33,"<100 low risk","High","CK (Chidamber-Kemerer)"],
           ["CBO avg (all types)",78.1,"<5 low coupling","High (includes JDK types)","CK"],
           ["RFC avg",92.43,"lower better","High","CK"],
           ["DIT avg",1.24,"2-5 typical","Low (shallow)","CK"],
           ["LCOM avg",163.17,"lower better","High","CK (LCOM1)"]],
          widths=[40,30,55,55,30],fs=7.5)

# 14 Evaluation
pdf.h1("14. Evaluation")
pdf.para("Strengths: small and dependency-free, long history, many releases, good test suite, Public "
         "Domain license, builds with Java 8, high test coverage (90.3%), per-method maintainability "
         "good (66.31), simple average complexity (9.99).")
pdf.para("Weaknesses: high cyclomatic complexity in XML/JSONML/JSONObject; high coupling (CBO) and RFC; "
         "block-level duplication 12.62%; long MTTR for issues (1897.8 h); rising CBO/RFC/LCOM between "
         "releases; shallow inheritance (DIT 1.24).")

# 15 Recommendations
pdf.h1("15. Recommendations")
pdf.h2("Refactoring")
pdf.bullet("Refactor XML.parse (CCN 206), JSONML.parse (171) and XMLTokener.nextToken (68) into smaller methods.")
pdf.bullet("Reduce duplication by extracting common parsing/serialization helpers (12.62% block-level).")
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

# 16 Lessons learned
pdf.h1("16. Lessons Learned")
pdf.bullet("Code-churn metrics are proxies for requirements change and must be labeled as such.")
pdf.bullet("Regex-based OO metrics must be reconciled with complexity tool output (WMC).")
pdf.bullet("Exact-line duplication overstates duplication; block-level tools (PMD CPD) are needed.")
pdf.bullet("Missing data (effort, schedule, cost) should be stated with assumptions, not left blank.")
pdf.bullet("MI must be computed per method to avoid clamping whole files to 0.")

# 17 Conclusion
pdf.h1("17. Conclusion")
pdf.para("org.json meets all assignment selection criteria. It is a compact, well-tested library with "
         "simple average complexity. Maintainability is limited by high coupling, RFC and duplication "
         "concentrated in a few classes. The report recommends targeted refactoring and process "
         "improvements.")

# 18 Approval one-pager
pdf.h1("18. Approval (One-Page Submission)")
pdf.table(["Item","Value"],
          [["Project / repository","stleary/JSON-java (Habtamu-Semagn/json-java-software-metrics)"],
           ["Language","Java 8"],
           ["Main code lines (SLOC)",5397],
           ["Test code lines (SLOC)",11608],
           ["Classes",42],
           ["Commits",1538],
           ["Closed bug reports (classified)",152],
           ["Version A", "20241224"],
           ["Version B", "20251224"],
           ["Team members","To be completed"]],
          widths=[70,120],fs=8.5)
pdf.para("Raw metric data and tool outputs are provided in raw/ and analysis/.")

print("pages", len(pdf.pages))
data = pdf.output()
open(OUTPDF,"wb").write(data)
print("PDF written", OUTPDF)
