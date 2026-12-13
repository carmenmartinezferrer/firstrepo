import csv, json, sys
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.formula import ArrayFormula
from openpyxl.comments import Comment

S = sys.argv[1]
rows = [r for r in csv.DictReader(open(f"{S}/ig/instagram_post_by_post.csv")) if r["date"] >= "2026-06-01"]
rows.sort(key=lambda r: (r["date"], r["id"]))
kids = json.load(open(f"{S}/ig/children.json"))
IMG = {"R": "Runway photos", "K": "Cutout collage", "C": "Carmen on camera", "P": "Celebrity, sport or street photo",
       "G": "Photo collage", "W": "White page with icons", "D": "Chart or colour palette", "O": "Other image or graphic"}
TXT = {"H": "Big headline", "S": "Small title", "N": "No text"}
STAT = {15,45,55,58,74,78,83,86,87,89,106,122,140,143,160,169,173,178,179}
TAGS = {}
for line in open(f"{S}/tags.txt"):
    i, a, b = line.split(); TAGS[int(i)] = (IMG[a], TXT[b], "Yes" if int(i) in STAT else "No")

F = "Arial"
HFILL = PatternFill("solid", fgColor="000000")
PINK = "D6447A"
def hdr(ws, r, vals, c0=1):
    for i, v in enumerate(vals):
        c = ws.cell(r, c0 + i, v)
        c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HFILL
        c.alignment = Alignment(wrap_text=True, vertical="center")
def title(ws, text, sub=None):
    ws["A1"] = text; ws["A1"].font = Font(name=F, bold=True, size=14, color=PINK)
    if sub:
        ws["A2"] = sub; ws["A2"].font = Font(name=F, italic=True, color="555555")
def sect(ws, r, text):
    ws.cell(r, 1, text).font = Font(name=F, bold=True, size=11)
def note(ws, r, text):
    c = ws.cell(r, 1, text); c.font = Font(name=F, italic=True, color="555555")
def num(x):
    return int(float(x)) if x not in ("", None, "None") else None

wb = Workbook()
summ = wb.active; summ.title = "Summary"
ct = wb.create_sheet("Content types")
fm = wb.create_sheet("Formats and design")
tp = wb.create_sheet("Top posts")
wt = wb.create_sheet("When to post")
cd = wb.create_sheet("Cover design")
st = wb.create_sheet("Strategy")
P = wb.create_sheet("Posts")
ds = wb.create_sheet("Data Sources")

# ---------------- Posts ----------------
cols = ["Date", "Day", "Hour (UK)", "Format", "Content type", "In analysis", "First line of caption",
        "Reach", "Views", "Likes", "Comments", "Saves", "Shares", "Follows", "Profile visits",
        "Avg watch time (s)", "Slides", "Video slides", "Link", "Follows per 1,000 reached",
        "Likes per 1,000 reached", "Comments per 1,000 reached", "Cover image", "Cover text",
        "Statistic or chart on cover"]
hdr(P, 1, cols)
P["A1"].comment = Comment("Source: Instagram Graph API, @thedatafashionbrief media and insights, "
                          f"{len(rows)} posts since 1 Jun 2026, pulled 30 Nov 2026. Run by Claude "
                          "(dfb-analyst, scripts/pull_instagram.py). Content type is Claude's reading of "
                          "each caption: edit column E to relabel and every tab recalculates.", "Claude")
rowof = {}
for i, r in enumerate(rows, start=2):
    rowof[r["id"]] = i
    reel = r["format"] == "Reel"
    k = kids.get(r["id"]) or []
    vals = [date.fromisoformat(r["date"]), r["day"], int(r["hour_uk"]), r["format"], r["content_type"],
            "No" if reel and int(r["reach"]) < 300 else "Yes", r["first_line"][:100],
            num(r["reach"]), num(r["views"]), num(r["likes"]), num(r["comments"]), num(r["saves"]),
            num(r["shares"]), None if reel else num(r["follows"]), None if reel else num(r["profile_visits"]),
            num(r["avg_watch_s"]) if reel else None,
            len(k) if r["format"] == "Carousel" else None,
            sum(1 for c in k if c["media_type"] == "VIDEO") if r["format"] == "Carousel" else None,
            r["link"],
            f'=IF(OR($D{i}="Reel",$H{i}=0),"",1000*$N{i}/$H{i})',
            f'=IF($H{i}=0,"",1000*$J{i}/$H{i})',
            f'=IF($H{i}=0,"",1000*$K{i}/$H{i})', *TAGS[i - 1]]
    for j, v in enumerate(vals, start=1):
        c = P.cell(i, j, v); c.font = Font(name=F)
    P.cell(i, 1).number_format = "yyyy-mm-dd"
    for j in range(8, 16): P.cell(i, j).number_format = "#,##0"
    for j in (20, 21, 22): P.cell(i, j).number_format = "0"
    P.cell(i, 19).hyperlink = r["link"]; P.cell(i, 19).font = Font(name=F, color="1155CC", underline="single")
N = len(rows) + 1
P.freeze_panes = "B2"
for col, w in {"A": 11, "B": 6, "C": 8, "D": 9, "E": 30, "F": 9, "G": 50, "S": 42}.items():
    P.column_dimensions[col].width = w
for col in "HIJKLMNOPQRTUV":
    P.column_dimensions[col].width = 11
P.auto_filter.ref = f"A1:Y{N}"
for col in "WXY": P.column_dimensions[col].width = 26

def R(col):  # absolute range on Posts
    return f"Posts!${col}$2:${col}${N}"
FEED = f'{R("D")},"<>Reel"'
REEL = f'{R("D")},"Reel",{R("F")},"Yes"'

def per1k(numcol, crit):
    return f'=IF(SUMIFS({R("H")},{crit})=0,"",1000*SUMIFS({R(numcol)},{crit})/SUMIFS({R("H")},{crit}))'
def median(ws, cell, col, cond):
    ws[cell] = ArrayFormula(cell, f'=IFERROR(MEDIAN(IF({cond},{R(col)})),"")')

NAMES = ["Season trend index (Stop Calling Everything a Trend)", "Single-show catwalk decode", "Colour story",
         "Weekly 5 shifts", "Brand & business analysis", "Personal / career (Behind DFB)",
         "Wearable trend / what to buy", "Pop culture & celebrity", "History"]
NAMES[-1] = "Fashion history"

def fmt_row(ws, r, c0, c1, f="0"):
    for c in range(c0, c1 + 1):
        ws.cell(r, c).number_format = f; ws.cell(r, c).font = Font(name=F)

# ---------------- Content types ----------------
title(ct, "Which content types grow the account",
      "Feed posts (carousels and images) since 1 Jun 2026. Every number is a formula over the Posts tab.")
hdr(ct, 4, ["Content type", "Posts", "Median reach", "Median follows", "Total follows", "% of all follows",
            "Follows per 1,000 reached", "Saves per 1,000 reached", "Shares per 1,000 reached",
            "Likes per 1,000 reached", "Comments per 1,000 reached"])
r0 = 5
for k, name in enumerate(NAMES):
    r = r0 + k
    crit = f'{R("E")},$A{r},{FEED}'
    ct.cell(r, 1, name).font = Font(name=F)
    ct.cell(r, 2, f"=COUNTIFS({crit})")
    median(ct, f"C{r}", "H", f'({R("E")}=$A{r})*({R("D")}<>"Reel")')
    median(ct, f"D{r}", "N", f'({R("E")}=$A{r})*({R("D")}<>"Reel")')
    ct.cell(r, 5, f"=SUMIFS({R('N')},{crit})")
    ct.cell(r, 6, f"=IF(SUM($E${r0}:$E${r0+len(NAMES)-1})=0,\"\",E{r}/SUM($E${r0}:$E${r0+len(NAMES)-1}))")
    for c, col in zip(range(7, 12), "NLMJK"):
        ct.cell(r, c, per1k(col, crit))
    fmt_row(ct, r, 2, 11); ct.cell(r, 3).number_format = "#,##0"; ct.cell(r, 5).number_format = "#,##0"
    ct.cell(r, 6).number_format = "0%"
rT = r0 + len(NAMES)
ct.cell(rT, 1, "All feed posts").font = Font(name=F, bold=True)
ct.cell(rT, 2, f"=SUM(B{r0}:B{rT-1})")
median(ct, f"C{rT}", "H", f'{R("D")}<>"Reel"')
median(ct, f"D{rT}", "N", f'{R("D")}<>"Reel"')
ct.cell(rT, 5, f"=SUM(E{r0}:E{rT-1})")
for c, col in zip(range(7, 12), "NLMJK"):
    ct.cell(rT, c, per1k(col, FEED))
fmt_row(ct, rT, 2, 11); ct.cell(rT, 3).number_format = "#,##0"; ct.cell(rT, 5).number_format = "#,##0"
for c in range(1, 12): ct.cell(rT, c).font = Font(name=F, bold=True)
note(ct, rT + 1, "Medians, not averages: one viral post (the Paris Colour Index, 178,266 reach) would distort an average. "
     "Groups under 5 posts are an early signal, not a finding.")
note(ct, rT + 2, "Content types are Claude's reading of each caption. Change column E on the Posts tab to relabel a post.")

rr = rT + 4
sect(ct, rr, "Reels by content type (the API reports no follows for Reels; Reels under 300 reach left out)")
hdr(ct, rr + 1, ["Content type", "Reels", "Median reach", "Median watch time (s)", "Saves per 1,000 reached",
                 "Shares per 1,000 reached", "Likes per 1,000 reached", "Comments per 1,000 reached"])
for k, name in enumerate(NAMES):
    r = rr + 2 + k
    crit = f'{R("E")},$A{r},{REEL}'
    cond = f'({R("E")}=$A{r})*({R("D")}="Reel")*({R("F")}="Yes")'
    ct.cell(r, 1, name).font = Font(name=F)
    ct.cell(r, 2, f"=COUNTIFS({crit})")
    median(ct, f"C{r}", "H", cond)
    median(ct, f"D{r}", "P", cond)
    for c, col in zip(range(5, 9), "LMJK"):
        ct.cell(r, c, per1k(col, crit))
    fmt_row(ct, r, 2, 8); ct.cell(r, 3).number_format = "#,##0"
ct.column_dimensions["A"].width = 48
for c in "BCDEFGHIJK": ct.column_dimensions[c].width = 13
ct.row_dimensions[4].height = 45; ct.row_dimensions[rr + 1].height = 45

# ---------------- Formats and design ----------------
title(fm, "Formats and design: what gets reach, saves and reactions",
      "Every number is a formula over the Posts tab. Reels under 300 reach are left out.")
hdr(fm, 4, ["Format", "Posts", "Median reach", "Follows per 1,000 reached", "Saves per 1,000 reached",
            "Shares per 1,000 reached", "Likes per 1,000 reached", "Comments per 1,000 reached", "Median watch time (s)"])
for k, (lab, crit, cond) in enumerate([
        ("Carousel", f'{R("D")},"Carousel"', f'{R("D")}="Carousel"'),
        ("Reel", REEL, f'({R("D")}="Reel")*({R("F")}="Yes")')]):
    r = 5 + k
    fm.cell(r, 1, lab).font = Font(name=F)
    fm.cell(r, 2, f"=COUNTIFS({crit})")
    median(fm, f"C{r}", "H", cond)
    fm.cell(r, 4, per1k("N", crit) if lab == "Carousel" else "n/a (API)")
    for c, col in zip(range(5, 9), "LMJK"):
        fm.cell(r, c, per1k(col, crit))
    if lab == "Reel": median(fm, f"I{r}", "P", cond)
    else: fm.cell(r, 9, "n/a")
    fmt_row(fm, r, 2, 9); fm.cell(r, 3).number_format = "#,##0"

sect(fm, 8, "Carousels by number of slides (slide count from the Instagram API)")
hdr(fm, 9, ["Slides", "From", "To", "Carousels", "Median reach", "Follows per 1,000 reached",
            "Saves per 1,000 reached", "Shares per 1,000 reached", "Likes per 1,000 reached", "Comments per 1,000 reached"])
for k, (a, b) in enumerate([(2, 4), (5, 6), (7, 8)]):
    r = 10 + k
    fm.cell(r, 1, f'=B{r}&" to "&C{r}&" slides"')
    fm.cell(r, 2, a).font = Font(name=F, color="0000FF"); fm.cell(r, 3, b).font = Font(name=F, color="0000FF")
    crit = f'{R("D")},"Carousel",{R("Q")},">="&$B{r},{R("Q")},"<="&$C{r}'
    fm.cell(r, 4, f"=COUNTIFS({crit})")
    median(fm, f"E{r}", "H", f'({R("D")}="Carousel")*({R("Q")}>=$B{r})*({R("Q")}<=$C{r})')
    for c, col in zip(range(6, 11), "NLMJK"):
        fm.cell(r, c, per1k(col, crit))
    fmt_row(fm, r, 4, 10); fm.cell(r, 5).number_format = "#,##0"
note(fm, 13, "Blue cells are the slide bands: change them to regroup. Slide count is tangled up with content type "
     "(decodes and indexes tend to run longer), so compare within a content type before changing a habit.")

sect(fm, 15, "Carousels with a video slide vs images only")
hdr(fm, 16, ["Carousel type", "Carousels", "Median reach", "Follows per 1,000 reached", "Saves per 1,000 reached",
             "Shares per 1,000 reached", "Likes per 1,000 reached", "Comments per 1,000 reached"])
for k, (lab, op, cop) in enumerate([("At least one video slide", '">0"', ">0"), ("Images only", '"=0"', "=0")]):
    r = 17 + k
    fm.cell(r, 1, lab).font = Font(name=F)
    crit = f'{R("D")},"Carousel",{R("R")},{op}'
    fm.cell(r, 2, f"=COUNTIFS({crit})")
    median(fm, f"C{r}", "H", f'({R("D")}="Carousel")*({R("R")}{cop})')
    for c, col in zip(range(4, 9), "NLMJK"):
        fm.cell(r, c, per1k(col, crit))
    fmt_row(fm, r, 2, 8); fm.cell(r, 3).number_format = "#,##0"
note(fm, 20, "Not in this tab yet: cover design (runway photo, chart, text only, your own photo), colours and fonts. "
     "The API gives each slide's image, so covers can be tagged by eye and added as a column on the Posts tab.")
fm.column_dimensions["A"].width = 30
for c in "BCDEFGHIJ": fm.column_dimensions[c].width = 13
fm.row_dimensions[4].height = 45; fm.row_dimensions[9].height = 45; fm.row_dimensions[16].height = 45

# ---------------- Cover design ----------------
title(cd, "Cover design: which covers bring followers",
      "Each post's cover tagged by Claude from the image (columns W to Y on Posts). Every number is a formula over the Posts tab.")
def cover_table(r, label, col, values, reel=False):
    sect(cd, r, label)
    if reel:
        hdr(cd, r + 1, ["Cover", "Reels", "Median reach", "Median watch time (s)", "Likes per 1,000 reached",
                        "Shares per 1,000 reached", "Saves per 1,000 reached", "Comments per 1,000 reached"])
    else:
        hdr(cd, r + 1, ["Cover", "Feed posts", "Median reach", "Follows per 1,000 reached", "Saves per 1,000 reached",
                        "Shares per 1,000 reached", "Likes per 1,000 reached", "Comments per 1,000 reached"])
    cd.row_dimensions[r + 1].height = 45
    for k, v in enumerate(values):
        rr = r + 2 + k
        cd.cell(rr, 1, v).font = Font(name=F)
        base = REEL if reel else FEED
        cond = (f'({R("D")}="Reel")*({R("F")}="Yes")' if reel else f'({R("D")}<>"Reel")')
        crit = f'{R(col)},$A{rr},{base}'
        cnd = f'({R(col)}=$A{rr})*{cond}'
        cd.cell(rr, 2, f"=COUNTIFS({crit})")
        median(cd, f"C{rr}", "H", cnd)
        if reel:
            median(cd, f"D{rr}", "P", cnd)
            cols_ = "JMLK"
        else:
            cols_ = "NLMJK"
        start = 5 if reel else 4
        for j, cc in enumerate(cols_):
            cd.cell(rr, start + j, per1k(cc, crit))
        fmt_row(cd, rr, 2, 8); cd.cell(rr, 3).number_format = "#,##0"
    return r + 2 + len(values) + 1
r = 4
r = cover_table(r, "Feed posts by cover image", "W", list(IMG.values()))
r = cover_table(r, "Feed posts by cover text", "X", list(TXT.values()))
r = cover_table(r, "Feed posts with a statistic or chart on the cover", "Y", ["Yes", "No"])
r = cover_table(r, "Reels by cover image", "W", ["Carmen on camera", "Photo collage", "Celebrity, sport or street photo", "Other image or graphic"], reel=True)
r = cover_table(r, "Reels by cover text", "X", list(TXT.values()), reel=True)
sect(cd, r, "Season trend indexes only, by cover image (same content type, so the cover is the main difference)")
hdr(cd, r + 1, ["Cover", "Feed posts", "Median reach", "Follows per 1,000 reached", "Saves per 1,000 reached",
                "Shares per 1,000 reached", "Likes per 1,000 reached", "Comments per 1,000 reached"])
cd.row_dimensions[r + 1].height = 45
TI = NAMES[0]
for k, v in enumerate(["Cutout collage", "Chart or colour palette", "Photo collage", "White page with icons", "Other image or graphic", "Runway photos"]):
    rr = r + 2 + k
    cd.cell(rr, 1, v).font = Font(name=F)
    crit = f'{R("W")},$A{rr},{R("E")},"{TI}",{FEED}'
    cnd = f'({R("W")}=$A{rr})*({R("E")}="{TI}")*({R("D")}<>"Reel")'
    cd.cell(rr, 2, f"=COUNTIFS({crit})")
    median(cd, f"C{rr}", "H", cnd)
    for j, cc in enumerate("NLMJK"):
        cd.cell(rr, 4 + j, per1k(cc, crit))
    fmt_row(cd, rr, 2, 8); cd.cell(rr, 3).number_format = "#,##0"
r = r + 9
for line in [
    "Cover tags are Claude's reading of each cover image: change columns W to Y on Posts to correct one and every table recalculates.",
    "Cover text is tangled up with content type: decodes almost always use the small serif title, so compare within one content type before changing a habit.",
    "Groups under 5 posts are an early signal, not a finding.",
]:
    note(cd, r, line); r += 1
cd.column_dimensions["A"].width = 34
for c in "BCDEFGH": cd.column_dimensions[c].width = 13

# ---------------- Top posts ----------------
title(tp, "Top and bottom posts", "Rows link to the Posts tab, so relabelling there updates these lists. "
      "The ranking itself was sorted on 30 Nov 2026.")
feed = [r for r in rows if r["format"] != "Reel"]
def rate(r, k):
    return 1000 * (num(r[k]) or 0) / int(r["reach"]) if int(r["reach"]) else 0
lists = [
    ("Top 10 feed posts by follows", sorted(feed, key=lambda r: -(num(r["follows"]) or 0))[:10]),
    ("Top 10 feed posts by follow rate (reach 5,000 or more)",
     sorted([r for r in feed if int(r["reach"]) >= 5000], key=lambda r: -rate(r, "follows"))[:10]),
    ("Bottom 5 feed posts by follow rate (reach 5,000 or more): reach posts, not growth posts",
     sorted([r for r in feed if int(r["reach"]) >= 5000], key=lambda r: rate(r, "follows"))[:5]),
    ("Top 10 feed posts by likes per 1,000 reached (reach 5,000 or more)",
     sorted([r for r in feed if int(r["reach"]) >= 5000], key=lambda r: -rate(r, "likes"))[:10]),
    ("Top 10 feed posts by comments per 1,000 reached (reach 5,000 or more)",
     sorted([r for r in feed if int(r["reach"]) >= 5000], key=lambda r: -rate(r, "comments"))[:10]),
    ("Top 10 Reels by reach", sorted([r for r in rows if r["format"] == "Reel"], key=lambda r: -int(r["reach"]))[:10]),
]
r = 4
tcols = [("Date", "A", "yyyy-mm-dd"), ("Format", "D", None), ("Content type", "E", None), ("First line", "G", None),
         ("Reach", "H", "#,##0"), ("Follows", "N", "#,##0"), ("Follows per 1,000", "T", "0"),
         ("Likes per 1,000", "U", "0"), ("Comments per 1,000", "V", "0"), ("Shares", "M", "#,##0"),
         ("Avg watch (s)", "P", "0"), ("Link", "S", None)]
for name, items in lists:
    sect(tp, r, name); r += 1
    hdr(tp, r, [c[0] for c in tcols]); r += 1
    for it in items:
        pr = rowof[it["id"]]
        for j, (_, col, nf) in enumerate(tcols, start=1):
            c = tp.cell(r, j, f'=IF(Posts!{col}{pr}="","",Posts!{col}{pr})')
            c.font = Font(name=F)
            if nf: c.number_format = nf
        tp.cell(r, 12).hyperlink = it["link"]; tp.cell(r, 12).font = Font(name=F, color="1155CC", underline="single")
        r += 1
    r += 1
for col, w in {"A": 11, "B": 9, "C": 30, "D": 50, "L": 42}.items(): tp.column_dimensions[col].width = w
for col in "EFGHIJK": tp.column_dimensions[col].width = 11

# ---------------- When to post ----------------
title(wt, "When to post", "Feed posts since 1 Jun 2026, UK time. Every number is a formula over the Posts tab.")
mcols = ["Posts", "Median reach", "Median follows", "Follows per 1,000 reached", "Likes per 1,000 reached",
         "Comments per 1,000 reached", "Saves per 1,000 reached"]
def when_row(ws, r, crit, cond):
    ws.cell(r, 2 if ws.cell(r, 2).value is None else 4, None)
def fill(ws, r, c0, crit, cond):
    ws.cell(r, c0, f"=COUNTIFS({crit})")
    median(ws, ws.cell(r, c0 + 1).coordinate, "H", cond)
    median(ws, ws.cell(r, c0 + 2).coordinate, "N", cond)
    for k, col in enumerate("NJKL"):
        ws.cell(r, c0 + 3 + k, per1k(col, crit))
    fmt_row(ws, r, c0, c0 + 6); ws.cell(r, c0 + 1).number_format = "#,##0"
sect(wt, 4, "By day")
hdr(wt, 5, ["Day"] + mcols)
for k, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]):
    r = 6 + k
    wt.cell(r, 1, d).font = Font(name=F)
    fill(wt, r, 2, f'{R("B")},$A{r},{FEED}', f'({R("B")}=$A{r})*({R("D")}<>"Reel")')
sect(wt, 14, "By UK time band (blue cells: from hour, up to but not including the to hour)")
hdr(wt, 15, ["Time band", "From", "To"] + mcols)
for k, (a, b) in enumerate([(0, 9), (9, 13), (13, 17), (17, 21), (21, 24)]):
    r = 16 + k
    wt.cell(r, 1, f'=TEXT(B{r},"00")&":00 to "&TEXT(C{r},"00")&":00"')
    wt.cell(r, 2, a).font = Font(name=F, color="0000FF"); wt.cell(r, 3, b).font = Font(name=F, color="0000FF")
    fill(wt, r, 4, f'{R("C")},">="&$B{r},{R("C")},"<"&$C{r},{FEED}',
         f'({R("C")}>=$B{r})*({R("C")}<$C{r})*({R("D")}<>"Reel")')
sect(wt, 22, "By month (seasonality: fashion weeks drive the big months)")
hdr(wt, 23, ["Month", "Total follows"] + mcols)
for k, m in enumerate([6, 7, 8, 9, 10, 11]):
    r = 24 + k
    c = wt.cell(r, 1, date(2026, m, 1)); c.number_format = "mmm yyyy"; c.font = Font(name=F)
    crit = f'{R("A")},">="&$A{r},{R("A")},"<"&EDATE($A{r},1),{FEED}'
    wt.cell(r, 2, f"=SUMIFS({R('N')},{crit})").number_format = "#,##0"
    fill(wt, r, 3, crit, f'({R("A")}>=$A{r})*({R("A")}<EDATE($A{r},1))*({R("D")}<>"Reel")')
note(wt, 31, "Timing and content overlap: decodes go up the day after a show and shows cluster midweek, "
     "so a strong day can be a strong content type in disguise.")
note(wt, 32, "Instagram's 'when your followers are online' data came back empty from the API on 30 Nov 2026.")
wt.column_dimensions["A"].width = 18
for c in "BCDEFGHIJ": wt.column_dimensions[c].width = 13
for rr_ in (5, 15, 23): wt.row_dimensions[rr_].height = 45

# ---------------- Summary ----------------
title(summ, "DFB Analyst report, 30 Nov 2026",
      "Instagram, posts since 1 Jun 2026. Substack and Reel follows are missing: Grok's sheets were not in DFB > Inbox.")
hdr(summ, 4, ["Key figure", "Value"])
CTr = {n: 5 + i for i, n in enumerate(NAMES)}
kf = [
    ("Followers at the pull (30 Nov 2026)", 35270, "#,##0"),
    ("Feed posts in the window", f"=COUNTIFS({FEED})", "#,##0"),
    ("Reels in the analysis", f"=COUNTIFS({REEL})", "#,##0"),
    ("Reels left out (under 300 reach)", f'=COUNTIFS({R("D")},"Reel",{R("F")},"No")', "#,##0"),
    ("New followers from feed posts", f"=SUMIFS({R('N')},{FEED})", "#,##0"),
    ("Of which from trend indexes and single-show decodes",
     f"='Content types'!E{CTr[NAMES[0]]}+'Content types'!E{CTr[NAMES[1]]}", "#,##0"),
    ("Share of follows from trend indexes and decodes", "=IF(B9=0,\"\",B10/B9)", "0%"),
    ("Carousel median reach", "='Formats and design'!C5", "#,##0"),
    ("Reel median reach", "='Formats and design'!C6", "#,##0"),
    ("Brand and business follows per 1,000 reached", f"='Content types'!G{CTr[NAMES[4]]}", "0"),
    ("Personal saves per 1,000 reached", f"='Content types'!H{CTr[NAMES[5]]}", "0"),
    ("November follows", "='When to post'!B29", "#,##0"),
]
for k, (lab, v, nf) in enumerate(kf):
    r = 5 + k
    summ.cell(r, 1, lab).font = Font(name=F)
    c = summ.cell(r, 2, v); c.number_format = nf; c.font = Font(name=F)
summ["B5"].font = Font(name=F, color="0000FF")
summ["B5"].comment = Comment("Source: Instagram Graph API, /me followers_count, pulled 30 Nov 2026.", "Claude")
r = 5 + len(kf) + 1
sect(summ, r, "Headline"); r += 1
for line in [
    "Season data grew the account: trend indexes and single-show decodes brought most new followers and convert at 14 to 16 follows per 1,000 reached.",
    "Brand and business carousels reach well but convert at about 1 per 1,000, and personal posts get saved the most but bring few followers.",
    "Carousels reach about twice as many accounts as Reels at the median, and get more saves, shares and likes per 1,000 reached.",
    "Growth follows the fashion calendar (August to October), so the strategy needs an off-season grower: the FW27 forecast indexes did that job in November.",
]:
    c = summ.cell(r, 1, line); c.font = Font(name=F); c.alignment = Alignment(wrap_text=True)
    summ.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2); summ.row_dimensions[r].height = 32; r += 1
r += 1
sect(summ, r, "How to read this workbook"); r += 1
for line in [
    "Posts holds one row per post with its API numbers. Every other tab is formulas over it.",
    "Content types are Claude's reading of each caption: change column E on Posts and every tab recalculates.",
    "Blue cells are inputs you can change (followers count, slide bands, time bands).",
    "Missing this run: Substack post by post and Reels follows (Grok's sheets were not in DFB > Inbox). Nothing was estimated in their place.",
]:
    c = summ.cell(r, 1, line); c.font = Font(name=F); c.alignment = Alignment(wrap_text=True)
    summ.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2); summ.row_dimensions[r].height = 32; r += 1
summ.column_dimensions["A"].width = 62; summ.column_dimensions["B"].width = 40

# ---------------- Strategy ----------------
title(st, "Weekly mix and next tests", "Data-backed means it follows from the tables in this workbook. Suggestion means Claude's read, to be tested.")
hdr(st, 4, ["Slot", "Format and timing", "What", "Why", "Basis"])
strat = [
    ("New followers (1 or 2 a week)", "Carousel, Tue or Thu evening",
     "Season trend index or single-show decode. Off-season: Resort and Pre-Fall decodes, forecast-based Stop Calling Everything a Trend editions",
     "Most of all follows come from these two types. In November the three FW27 forecast indexes brought 608 of the month's 974 follows.", "Data-backed"),
    ("Trend of the week", "Carousel plus a Reel of the same finding", "One wearable trend with data behind it, the jean model",
     "The jean carousel brought 873 follows and the jean Reel is the best Reel by reach, but the jacket follow-up converted at about 1 per 1,000 and the group has only 8 posts.", "Data-backed for one post, suggestion as a slot"),
    ("Recurring followers", "Carousel, Monday", "Weekly 5 shifts",
     "Converts at about 11 per 1,000 and keeps working outside fashion weeks.", "Data-backed"),
    ("Fashion calendar", "Carousel within 24 hours of the show", "Decodes during fashion weeks, daily if possible",
     "Eight of the ten best converters are single-show decodes.", "Data-backed"),
    ("Brand strategy", "Reel or carousel, at most once a week", "Brand and business analysis with a number or chart up front",
     "The current version converts at about 1 per 1,000 across 12 feed posts.", "Data-backed that it doesn't convert, suggestion for the fix"),
    ("Personal life as a fashion data analyst", "Carousel, weekend", "Behind DFB, career, diary",
     "Highest saves per 1,000 reached, low follows: a loyalty slot, not a growth slot.", "Data-backed"),
    ("History", "Carousel", "Fashion history explainers",
     "The one history carousel converted as well as a decode, but it is one post.", "Suggestion"),
    ("Cover design, growth posts", "Carousel cover", "Runway photos, a cutout collage or the season chart, not a white page with icons or a photo grid",
     "Runway, cutout and chart covers convert at 15 to 16 follows per 1,000; white-page and photo-collage covers at 5. Within trend indexes alone, cutout and chart covers did 17 to 19 against 7 to 8.", "Data-backed (trend-index split is 4 or 5 posts each)"),
    ("Cover design, reach posts", "Carousel cover", "Put a statistic or chart on the cover when the post is meant to travel",
     "Covers with a statistic or chart reach more (median 11,417 vs 7,252) and get more shares and comments, at the same follow rate.", "Data-backed, 13 posts"),
    ("Reel covers", "Reel", "Open on a collage of the looks rather than only on camera",
     "Collage-cover Reels: median reach 7,832 and 14 seconds watched, against 3,141 and 8 seconds for on-camera covers, but only 6 Reels.", "Early signal"),
]
for k, row in enumerate(strat):
    for j, v in enumerate(row, start=1):
        c = st.cell(5 + k, j, v); c.font = Font(name=F); c.alignment = Alignment(wrap_text=True, vertical="top")
r = 5 + len(strat) + 1
sect(st, r, "Next tests (December)"); r += 1
hdr(st, r, ["Test", "What to do", "It worked if", "", ""]); r += 1
tests = [
    ("Off-season grower", "Two Resort or Pre-Fall decodes posted within 24 hours of the show",
     "They convert at 10 or more follows per 1,000 reached"),
    ("Same finding, two formats", "A carousel and a Reel on the same wearable trend in the same week",
     "The carousel beats 10 follows per 1,000 and the Reel beats the Reel median reach"),
    ("Sunday", "Move two posts a month from Sunday to Friday evening", "Their median follows beat Sunday's"),
    ("Design", "Tag every carousel cover (runway photo, chart, text only, your own photo) and compare",
     "One cover style beats the others on follows per 1,000 within the same content type"),
]
for row in tests:
    for j, v in enumerate(row, start=1):
        c = st.cell(r, j, v); c.font = Font(name=F); c.alignment = Alignment(wrap_text=True, vertical="top")
    r += 1
for col, w in {"A": 26, "B": 30, "C": 42, "D": 60, "E": 26}.items(): st.column_dimensions[col].width = w

# ---------------- Data Sources ----------------
hdr(ds, 1, ["Written to", "Source", "Object", "Obtained via", "Query or request", "Parameters", "Run at",
            "Requested by", "Row count", "Changes after retrieval", "Notes"])
ds_rows = [
    [f"Posts!A1:Y{N}", "Instagram Graph API", "/me/media and /{media-id}/insights, @thedatafashionbrief",
     "Run by Claude, dfb-analyst scripts/pull_instagram.py", "Pull every post and its insights",
     "Feed: reach, views, saved, shares, likes, comments, follows, profile_visits. Reels: reach, views, saved, shares, likes, comments, ig_reels_avg_watch_time",
     "30 Nov 2026", "Carmen (DFB Analyst run)", len(rows),
     "Kept posts since 1 Jun 2026; added content type (Claude's labels, labels.json) and slide counts; Reels under 300 reach marked No in column F",
     "The API reports no follows for Reels"],
    ["Posts!Q:R", "Instagram Graph API", "/{media-id}/children", "Run by Claude", "Count slides and video slides per carousel",
     "fields=id,media_type", "30 Nov 2026", "Carmen", sum(1 for r in rows if r["format"] == "Carousel"), "Counted per carousel", ""],
    ["Summary!B5", "Instagram Graph API", "/me followers_count", "Run by Claude", "Account profile", "", "30 Nov 2026", "Carmen", 1, "none", ""],
]
for k, row in enumerate(ds_rows):
    for j, v in enumerate(row, start=1):
        c = ds.cell(2 + k, j, v); c.font = Font(name=F); c.alignment = Alignment(wrap_text=True, vertical="top")
for col in "ABCDEFGHIJK": ds.column_dimensions[col].width = 22

for ws in wb.worksheets:
    ws.sheet_view.showGridLines = ws.title in ("Posts", "Data Sources")
wb.save(f"{S}/dfb_analyst.xlsx")
print("saved", N)
