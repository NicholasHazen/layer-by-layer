"""Offline Edition 7 preflight. Run with python quality/check_edition.py [path/to/layer-by-layer] [--browser].

The default root is the book repository. Only reads the deliverables.
All form edits and both save/reopen cycles are performed on in-memory copies.
Requires PyMuPDF and pypdf. Nonzero exit status signals a failed check.
Add --browser for an offline replay of search.csv with Playwright and Chromium.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from contextlib import ExitStack
from html import unescape
from io import BytesIO
from pathlib import Path
import re
from shutil import which
import sys
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

import fitz
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NullObject

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=ROOT)
    parser.add_argument("--browser", action="store_true", help="also check the HTML reader with Playwright")
    args = parser.parse_args()
    ROOT = args.root.resolve()
DOCS = ROOT / "docs"
ATLAS = [*range(57, 85), 11, 20, 5, 8, 25, 32]
SHEETS = (1, 3, 5, 11, 19, 25, 33, 43, 57, 59, 61, 67, 71, 73, 83, 85, 97, 101, 105, 115, 127)
PAGES = {"Layer-by-Layer": 128, "Workshop": 44, "Desk-index": 2, "Photo-Atlas": len(ATLAS),
         "Workshop-Logs": 3, "Bench-cards": 1}
LABELS = {94: ("A • 64 min", "B • 49 min", "C • 43 min"), 98: ("12 pixels × 60 mA",),
          122: ("0 ms", "5 ms", "12 ms")}
RESULTS = dict(zip(("55 " + letter + " Result" for letter in "ABCD"), ("smooth", "ridged", "thin", "best")))
COUNTS = {"56 Started": "4", "56 Accepted": "3"}
TOTAL = 0
ISSUES = []


def check(condition, message):
    global TOTAL
    TOTAL += 1
    if not condition:
        ISSUES.append(message)
    return condition


def run(label, task, *args):
    before = len(ISSUES)
    try:
        task(*args)
    except Exception as exc:
        check(False, f"{type(exc).__name__}: {exc}")
    problems = ISSUES[before:]
    print(f"{'FAIL' if problems else 'PASS'}  {label}", flush=True)
    for problem in problems[:16]:
        print("      " + str(problem))
    if len(problems) > 16:
        print(f"      … {len(problems)-16} additional issues")


def flat(text):
    return " ".join(unescape(text).replace("\u00ad", "").split())


def link_target(link):
    # PyMuPDF returns explicit destinations zero-based and ReportLab named ones one-based.
    if link["kind"] == fitz.LINK_GOTO:
        return link["page"] + 1
    if link["kind"] == fitz.LINK_NAMED and str(link.get("page", "")).isdigit():
        return int(link["page"])
    return None


def structural(name, doc):
    check(len(doc) == PAGES[name], f"{name}: {len(doc)} pages, expected {PAGES[name]}")
    if name in ("Layer-by-Layer", "Photo-Atlas", "Workshop"):
        toc = doc.get_toc()
        check([row[2] for row in toc] == list(range(1, len(doc)+1)), f"{name}: bookmarks missing or out of order")
        if name != "Photo-Atlas":
            check(any("240 mm/s" in title and n == (92 if len(doc) == 128 else 8)
                      for _, title, n in toc), f"{name}: S3 incorrect 240 mm/s bookmark")
    if name == "Layer-by-Layer":
        check("Edition 7" in doc.metadata["title"] and re.search(r"EDITION\s+0?7\b", doc[0].get_text()),
              "Edition 7 missing from cover or metadata")
    for pg in doc:
        label = f"{name} local p{pg.number+1}"
        check((pg.rect.width, pg.rect.height) == (612, 792), f"{label}: unexpected page size")
        text = flat(pg.get_text())
        check(text and "\ufffd" not in text, f"{label}: empty or damaged text")
        check(not re.search(r"LAYER BY LAYER\s*/\s*0[56]\b|EDITION\s+0[56]\b", text), f"{label}: old edition mark")
        for lnk in pg.get_links():
            target = link_target(lnk)
            if target is not None:
                check(1 <= target <= len(doc), f"{label}: bad destination {target}")
            else:
                uri = lnk.get("uri", "")
                check(lnk["kind"] == fitz.LINK_URI and uri.startswith(("https://", "http://")),
                      f"{label}: invalid action {lnk}")
                hit = re.search(r"/([^/#]+)\.pdf#page=(\d+)", uri)
                if hit and hit[1] in PAGES:
                    check(1 <= int(hit[2]) <= PAGES[hit[1]], f"{label}: invalid URL page {uri}")
        # Exercise embedded fonts / images on every page without writing thumbnails.
        pg.get_pixmap(matrix=fitz.Matrix(.25, .25), alpha=False)


def supplement_parity(docs):
    binder = docs["Layer-by-Layer"]
    for name, folios in (("Photo-Atlas", ATLAS), ("Workshop", range(85, 129)), ("Desk-index", (85, 86))):
        for pg, folio in zip(docs[name], folios):
            check(flat(pg.get_text()) == flat(binder[folio-1].get_text()),
                  f"{name} local p{pg.number+1} differs from binder p{folio}")
    for n in (54, 55, 56):
        a = [(w.field_name, tuple(w.rect)) for w in binder[n-1].widgets()]
        b = [(w.field_name, tuple(w.rect)) for w in docs["Workshop-Logs"][n-54].widgets()]
        check(a == b, f"p{n}: binder/log field positions or names differ")


def gallery(doc, folios):
    def local(n):
        return folios.index(n) + 1

    seen = []
    for number in (58, 59):
        pg = doc[local(number)-1]
        links = pg.get_links()
        check(any(link_target(k) == local(117-number) and k["from"].y0 < 120 for k in links),
              f"p{number}: missing top cross-link")
        for link in links:
            match = re.search(r"\bF(\d\d)\b", pg.get_textbox(link["from"]))
            if not match:
                continue
            code, idx = match[0], int(match[1])
            seen.append(code)
            dest = 11 if idx == 25 else 60 + (idx-1)//2
            target = link_target(link)
            if not check(number == (58 if idx <= 12 else 59) and target == local(dest),
                         f"{code}: p{number} linked to local p{target}, expected {local(dest)}"):
                continue
            detail = doc[target-1]
            check(re.search(r"\b"+code+r"\b", detail.get_text()), f"{code} absent on p{dest}")
            photos = [(flat(detail.get_textbox(k["from"])), link_target(k)) for k in detail.get_links()
                      if k["from"].y0 > 720 and "PHOTOS" in detail.get_textbox(k["from"])]
            check(photos == [(f"PHOTOS {number}", local(number))],
                  f"{code} p{dest}: expected PHOTOS {number} → local p{local(number)}, got {photos}")
    check(sorted(seen) == [f"F{i:02}" for i in range(1, 26)], f"Missing/duplicate gallery links: {seen}")

    # F06 already points to 25. Check the upper F05 card independently.
    for n, want in {5:{25}, 11:{67}, 25:{62,74}, 62:{5,25,74}, 67:{11}, 74:{25}}.items():
        links = doc[local(n)-1].get_links()
        got = {link_target(k) for k in links if n != 62 or k["from"].y0 < 410}
        missing = [p for p in sorted(want) if local(p) not in got]
        check(not missing, f"p{n}: missing link(s) to {missing}")


def headings(doc, offset):
    for page, labels in LABELS.items():
        # Search the actual banner. Correct wording elsewhere in the body must not count.
        pg = doc[page-offset-1]
        banner = flat(pg.get_text(clip=fitz.Rect(30, 145, 590, 234)))
        for text in labels:
            check(re.search(r"(?<!\d)"+re.escape(text)+r"\b", banner), f"p{page} banner missing {text!r}")
        check(not re.search(r"\b(?:MA|MS|MIN)\b", banner), f"p{page} capitalized unit: {banner}")
        if page == 122:
            for t, state, count in ((0,"LOW",0),(5,"HIGH",0),(12,"LOW",0),(31,"LOW",0),(32,"LOW",1),(52,"LOW",1)):
                check(f"{t} ms {state} • {count}" in banner, f"W4 p122: missing sample {t} ms {state} • {count}")


def form_structure(path, offset):
    with fitz.open(path) as doc:
        fields = []
        appearances = set()
        for pg in doc:
            names = []
            for w in pg.widgets():
                check(w.field_type == fitz.PDF_WIDGET_TYPE_TEXT and not w.field_flags & 1,
                      f"{w.field_name}: expected editable text widget")
                check(pg.rect.contains(w.rect) and not w.rect.is_empty, f"{w.field_name}: invalid box")
                check(not w.field_value, f"{w.field_name}: published with data")
                appearances.add(doc.xref_get_key(w.xref, "AP/N"))
                names.append(w.field_name)
            n = pg.number+1+offset
            check(len(names) == {54:15, 55:16, 56:15}.get(n, 0), f"p{n}: {len(names)} fields")
            check(all(k.startswith(f"{n} ") for k in names), f"p{n}: wrong field name prefix")
            fields.extend(names)
    check(len(appearances) == 46, f"{len(appearances)} distinct widget appearances. Blank streams may be shared.")
    dup = [k for k, n in Counter(fields).items() if n > 1]
    check(len(fields) == len(set(fields)) == 46, f"{len(fields)} widgets, {len(set(fields))} unique. Duplicates {dup}")
    required = set(RESULTS) | set(COUNTS)
    check(required.issubset(fields), f"Missing {sorted(required-set(fields))}")
    pdf = PdfReader(path)
    check("/AcroForm" in pdf.root_object, "Catalog lacks /AcroForm")
    keys = pdf.get_fields() or {}
    check(len(keys) == 46 and set(keys) == set(fields), f"pypdf found {len(keys)} keys, expected same 46 as PyMuPDF")


def roundtrip(path, offset, engine):
    raw = path.read_bytes()
    expected = {}
    # First isolate C, then fill all remaining trials and both counts without overwriting C.
    for changes in ({"55 C Result":"thin"}, {k:v for k,v in (RESULTS | COUNTS).items() if k != "55 C Result"}):
        expected.update(changes)
        if engine == "fitz":
            with fitz.open(stream=raw, filetype="pdf") as doc:
                for n in (55, 56):
                    page = doc[n-offset-1]
                    for w in page.widgets():
                        if w.field_name in changes:
                            w.field_value = changes[w.field_name]
                            w.update()
                raw = doc.tobytes()
        else:
            writer = PdfWriter(clone_from=BytesIO(raw))
            for n in (55, 56):
                updates = {k:v for k,v in changes.items() if k.startswith(str(n)+" ")}
                if updates:
                    writer.update_page_form_field_values(writer.pages[n-offset-1], updates, auto_regenerate=False)
            buf = BytesIO()
            writer.write(buf)
            raw = buf.getvalue()
            writer.close()
        fields = PdfReader(BytesIO(raw)).get_fields() or {}
        values = {k:str(v.get("/V")) for k,v in fields.items() if v.get("/V")}
        check(len(fields) == 46 and values == expected,
              f"pypdf reopen: {len(fields)} fields, got {values}, expected {expected}")
        with fitz.open(stream=raw, filetype="pdf") as saved:
            recovered = {}
            for n in (54,55,56):
                pg = saved[n-offset-1]
                for w in pg.widgets():
                    recovered[w.field_name] = w.field_value
                    display = flat(pg.get_textbox(w.rect + (-1,-1,1,1)))
                    if w.field_name in expected:
                        check(expected[w.field_name] in display,
                              f"{w.field_name}: expected {expected[w.field_name]!r}, saw {display!r}")
                    else:
                        check(not any(word in display.split() for word in RESULTS.values()),
                              f"{w.field_name}: unexpectedly shows {display!r}")
            vals = {k:v for k,v in recovered.items() if v}
            check(len(recovered) == 46 and vals == expected, f"fitz reopen: got {vals}, expected {expected}")


def archives():
    for name, folder in (("Workshop-kit", "kit"), ("Bench-tests", "tests"), ("Offline-reader", None)):
        expected = {f.relative_to(ROOT/folder).as_posix():f for f in (ROOT/folder).rglob("*") if f.is_file()} if folder else {"index.html":DOCS/"index.html"}
        if name == "Workshop-kit":
            expected["Workshop.pdf"] = DOCS / "Workshop.pdf"
        with ZipFile(DOCS/(name+".zip")) as z:
            members = [n for n in z.namelist() if not n.endswith("/")]
            check(len(members) == len(set(members)) and set(members) == set(expected),
                  f"{name}: duplicate entries or changed manifest {set(members)^set(expected)}")
            for member in set(members) & expected.keys():
                # ZipFile.read validates the member CRC.
                check(z.read(member) == expected[member].read_bytes(), f"{name}/{member} differs from {expected[member]}")


def markdown():
    for name in ("README.md","ATLAS.md","BOOKS.md","WORKSHOP.md","kit/README.md","tests/README.md"):
        path = ROOT/name
        body = path.read_text()
        if name in ("README.md","WORKSHOP.md"):
            check("Edition 7" in body[:200], f"{name}: missing Edition 7")
        links = re.findall(r'\]\(([^)]+)\)|<img\s+[^>]*src="([^"]+)"', body)
        for a,b in links:
            link = urlsplit(a or b)
            if link.scheme:
                m = re.search(r"/layer-by-layer/main/(docs/[^/]+)$", link.path)
                if m:
                    check((ROOT/m[1]).is_file(), f"{name}: {m[1]} absent")
                continue
            target = path.parent/unquote(link.path) if link.path else path
            if not check(target.exists(), f"{name}: missing local target {a or b}"):
                continue
            if link.fragment and target.suffix.lower() == ".md":
                source = target.read_text().lower()
                anchor = unquote(link.fragment).lower()
                check(f'name="{anchor}"' in source or f'id="{anchor}"' in source or
                      re.search(r"^#+ "+re.escape(anchor.replace("-"," "))+r"\s*$", source, re.M),
                      f"{name}: missing anchor {a}")


def routes(doc):
    for n,want in {1:{2,58,85,87,95,107}, 2:{3,58,59,85}, 33:{89}, 43:{5,11}, 56:{94},
                   85:{5,11,20,81}, 94:{56}, 95:{96,97}, 98:{96,106}, 115:{96},
                   126:{95,97,100}, 128:{5,11}}.items():
        pg = doc[n-1]
        links = [k for k in pg.get_links() if n != 2 or 70 < k["from"].y0 < 140]
        got = {link_target(k) for k in links}
        check(want <= got, f"p{n}: missing link(s) to {sorted(want-got)}")
    detail = doc[60]
    check([link_target(l) for l in detail.get_links() if "BINDER" in detail.get_textbox(l["from"])] == [9,9],
          "A1: both p61 cards must point to 9")
    pg = doc[84]
    tasks = [k for k in pg.get_links() if 185 < k["from"].y0 < 665 and link_target(k)]
    check(len(tasks) == 58, f"p85 has {len(tasks)} task targets, expected 58")
    for link in tasks:
        label = flat(pg.get_textbox(link["from"]))
        number = re.search(r"^\d+", label)
        check(number and int(number[0]) == link_target(link), f"p85 {label!r} → {link_target(link)}")


def review(doc):
    # Compare concrete examples and prerequisite order across PDF and source sections.
    texts = {p.number+1: flat(p.get_text()) for p in doc}
    md = {}
    for source, pattern in [("README.md",r"^## (\d+) · "),("ATLAS.md",r"^### ([FP]\d+)\s*$"),("WORKSHOP.md",r"^## P(\d+)\s*$")]:
        content = (ROOT/source).read_text()
        starts = list(re.finditer(pattern,content,re.M))
        for i,m in enumerate(starts):
            if m[1].startswith("F"):
                n = 11 if m[1] == "F25" else 60+(int(m[1][1:])-1)//2
            else:
                n = int(m[1].lstrip("P"))
            end = starts[i+1].start() if i+1 < len(starts) else len(content)
            md[n] = md.get(n,"")+" "+flat(content[m.end():end].replace("**","").replace("`",""))
    checkpoints = {
        2: ("N1", "symptom on 3", "58–59", "85"),
        9: ("A1", "straightedge", "F03", "F04"), 11: ("N3", "Move the seam", "F15", "F16"),
        43: ("N2", "Spaghetti"), 56: ("S4","batch failed","Started","Accepted"),
        57: ("N2", "Nests and support scars"), 59: ("N3","Holes down one edge"),
        61: ("A1","19.50 mm","19.92 mm","0.42 mm","0.21 mm","33"),
        62: ("N2","Cancel a loose print","first contact on 8","See 9","See 5"),
        67: ("N3","Holes down one edge","Move the seam","Porous walls"),
        73: ("S1","Extrusion multiplier 0.98","Flow 98%","Flow ratio 0.98","Flow ratio 0.98"),
        76: ("E3","downward", "top face"), 77: ("E3","0.6 mm","1.4 mm","0.8 mm"),
        78: ("E4","44%","30%","grip"),
        83: ("S2","Use custom project-specific settings","black row, white column","10 cm³","12.4 g"),
        84: ("A1","F04 user441767 / 3.0","5865"), 85: ("N2","Spaghetti"),
        86: ("S3","240 mm/s"), 87: ("E2","round locator", "rotation"),
        92: ("S3","240 mm/s","19.2 mm","155 mm/s"), 93: ("S3","both in mm","0.45 × 0.20","0.60 × 0.25"),
        94: ("S4","256 min","196 min","65.3 min","49 min","batch failed"),
        95: ("B1","breadboard","DC volts","2.5 V"),
        104: ("W4","now - then >= interval","unsigned long"),
        110: ("R3","approved","PVC","extraction","stay with the cut","Cut on the line"),
        114: ("W1","45 cm³","15 cm³","Cast the copy"),
        115: ("W2","optional switch","unsnapped","Close the switch","isolated","positive path"),
        120: ("W3","nine","22.5°","180°","30 mm"),
        122: ("W4","0 ms LOW","5 ms HIGH","12 ms LOW","31 ms LOW","32 ms LOW","52 ms LOW"),
        125: ("B3","CAD illustration","meter","breadboard","8 × 5 mm"),
        126: ("B1–3","breadboard","DC volts","Remove cells","solder","Shrink","Glue","Tug","ten times"),
        128: ("N2","Spaghetti"),
    }
    for n,(finding,*terms) in checkpoints.items():
        formats = {"PDF":texts[n]}
        if n not in (2,43,56,57,59,84):
            formats["Markdown"] = md[n]
        for fmt,body in formats.items():
            pos = 0
            for term in terms:
                hit = body.casefold().find(term.casefold(),pos)
                if check(hit != -1, f"{finding} p{n} {fmt}: missing or out of order {term!r}"):
                    pos = hit+len(term)
    for n, terms in {
        5: ("peg", "bridge", "L-shaped", "Support Top Distance"), 11: ("F25", "paper", "preview", "cool", "theMouse"),
        25: ("Cura", "Support Top Distance"), 62: ("25", "74"), 74: ("Support Top Distance", "For sag", "For sticking"),
        98: ("white", "controller"), 102: ("TCA9548A", "0x48", "0x01", "0x02", "channel", "warm"),
    }.items():
        for fmt, body in (("PDF", texts[n]), ("Markdown", md[n])):
            for term in terms:
                check(term.casefold() in body.casefold(), f"Bench trial p{n} {fmt}: missing {term!r}")
    for n,labels in LABELS.items():
        for label in labels:
            check(label in md[n], f"R1 p{n} Markdown missing {label!r}")
    check("155 mm/s" in doc[91].get_text().replace("\xa0"," "), "S3 p92: 155 mm/s should stay on one line")
    for n in (86,92):
        check("250 mm/s" not in texts[n]+md[n], f"S3 p{n}: old 250 mm/s target")
    kit = (ROOT/"kit/README.md").read_text()
    for phrase in ("breadboard","DC volts","2.5 V","three splices","cord","ten times"):
        check(phrase in kit.lower() if phrase.islower() else phrase in kit, f"Beacon kit lacks {phrase}")
    for image in ("assembled.jpg","wiring.png"):
        check((ROOT/"kit"/image).read_bytes() == (ROOT/"workshop"/image).read_bytes(), f"Kit and workshop {image} differ")
    # Check the actual embedded illustrations, not only their Markdown paths.
    for n,file in [(5,"images/bridge-peg.png"),(9,"images/footpair.jpg"),(11,"photos/10276.jpg"),
                   (33,"images/bore.jpg"),(50,"images/bore.jpg"),
                   (61,"photos/5865.jpg"),(76,"images/plate76.png"),(77,"images/plate77.png"),
                   (87,"workshop/locator.png"),(102,"workshop/i2c.png"),
                   (125,"workshop/assembled.jpg"),(126,"workshop/wiring.png")]:
        source = fitz.Pixmap(str(ROOT/file))
        if source.alpha:
            source = fitz.Pixmap(source, 0)  # RGB samples in the PDF exclude the alpha channel.
        check(file in md[n], f"p{n}: {file} not referenced in Markdown")
        check(any(img["digest"] == source.digest for img in doc[n-1].get_image_info(hashes=True)),
              f"p{n}: embedded image differs from {file}")
    from hashlib import sha256
    check(sha256((ROOT/"images/bore.jpg").read_bytes()).hexdigest() ==
          "e0c81a5d6d8f8ccedcab6c8d95581aa723d0b87e6f9e4c2890292a1528a7b4b0", "E1: recheck clearance after changing the bore drawing")


def replacement_sheets(book):
    folios = [page for odd in SHEETS for page in (odd, odd+1)]
    path = DOCS / "Edition-7-Update.pdf"
    # Start both renderings cold. A cached quarter-scale thumbnail of the F25
    # photo can alter MuPDF’s resampling of the same image at 0.65×.
    fitz.TOOLS.store_shrink(100)

    def destination(link, order):
        n = link_target(link)
        if n is not None and 1 <= n <= len(order):
            return order[n-1]
        uri = link.get("uri", "")
        target = re.search(r"/Layer-by-Layer\.pdf#page=(\d+)$", uri)
        return int(target[1]) if target else uri

    with fitz.open(path) as update:
        check(len(update) == len(folios), f"Expected {len(SHEETS)} duplex sheets")
        for page, number in zip(update, folios):
            source = book[number-1]
            check(page.get_label() == str(number), f"Missing page label {number}")
            check(flat(page.get_text()) == flat(source.get_text()), f"Text differs at {number}")
            check(page.get_pixmap(matrix=fitz.Matrix(.65,.65)).digest ==
                  source.get_pixmap(matrix=fitz.Matrix(.65,.65)).digest, f"Rendering differs at {number}")
            original = Counter(destination(link, range(1, len(book)+1)) for link in source.get_links())
            copied = Counter(destination(link, folios) for link in page.get_links())
            check(original == copied, f"Replacement links differ on page {number}")
            for link in page.get_links():
                target = link_target(link)
                check(1 <= target <= len(update) if target is not None else
                      link.get("uri", "").startswith(("https://","http://")), f"Bad link at {number}")
    # No log pages changed. A binder upgrade should leave all three completed sheets in place.
    pdf = PdfReader(path)
    form = pdf.root_object.get("/AcroForm")
    check(isinstance(form, (NullObject, type(None))) or not pdf.get_fields(),
          "Unexpected form fields in replacement sheets")


def reader():
    html = (DOCS/"index.html").read_text()
    check("EDITION 07" in html, "Reader edition label missing")
    check("normalize('NFKC')" in html or 'normalize("NFKC")' in html, "D1: no NFKC normalization")
    for alias in ("filament not sticking","stringy","pla temperature","bridging","led not working","i2c","starved restart"):
        check(alias in html, f"D1/D2 missing {alias!r}")
    ids = re.findall(r'<details\b[^>]*?\bid=["\x27]?(\w+)', html)
    for key in [f"p{n}" for n in (2,3,43,54,55,56,84,92,95,102,126)] + [f"F{n:02}" for n in range(1,26)]:
        check(ids.count(key) == 1, f"D3: card {key} count {ids.count(key)}")
    for labels in LABELS.values():
        for term in labels:
            check(term in html, f"Reader missing {term!r}")
    check("240 mm/s" in html and "250 mm/s" not in html, "Reader S3 speed target")


def browser_checks():
    from playwright.sync_api import sync_playwright

    with (HERE/"search.csv").open(encoding="utf-8-sig", newline="") as f:
        _, *cases = csv.reader(f)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page(viewport={"width": 375, "height": 812}, offline=True)
        page.on("pageerror", lambda err: check(False, f"Reader error: {err}"))
        # archives() already verifies the reader is byte-identical to the zipped copy.
        page.set_content((DOCS/"index.html").read_text(), timeout=90000)
        page.set_default_timeout(5000)
        search = page.locator("nav input")
        shown = page.locator("details:not([hidden])")
        check(len(cases) == len({row[0] for row in cases}) > 0, "Missing or duplicate queries")
        for phrase, count, first, second, third, target in cases:
            search.fill(phrase)
            ids = shown.evaluate_all("items => items.map(d => d.id)")
            recorded = [k for k in (first, second, third) if k]
            check(len(ids) == int(count) and ids[:3] == recorded,
                  f"{phrase!r}: got {len(ids)} {ids[:3]}, expected {count} {recorded}")
            if target:
                check(ids and ids[0].removeprefix("p") in target.split(" or "),
                      f"{phrase!r}: expected {target} first, got {ids[:1]}")
            if len(ids) == 1:
                check(shown.get_attribute("open") is not None, f"{phrase!r}: single hit did not open")
        for phrase in ("L-shaped", "sideways peg"):
            search.fill(phrase)
            check(shown.first.get_attribute("id") == "p5", f"{phrase} should open the peg comparison")
        for n, expected in [(57, 25), (58, 12), (59, 13)]:
            search.fill(str(n))
            check(shown.count() == expected, f"Atlas {n}: expected {expected} photos")
        search.fill("84")
        credit = page.locator("#credit-list p").filter(has_text="F25")
        check("theMouse" in credit.inner_text() and "10276" in credit.locator("a").first.get_attribute("href"),
              "F25: missing credit or source")
        credit.locator("button").click()
        check(shown.count() == 1 and shown.get_attribute("id") == "F25", "F25: credit opens wrong photo")
        for term in ("paper", "preview", "cool"):
            check(term in shown.inner_text().casefold(), f"F25: missing {term!r}")
        for card, number in (("F05", 25), ("F05", 74), ("33", 89), ("98", 106), ("115", 96)):
            search.fill(card)
            button = shown.locator("button").filter(has_text=re.compile(rf"\b{number}\b"))
            if check(button.count() == 1, f"{card}: ambiguous or missing jump to {number}"):
                button.click()
                check(shown.count() == 1 and shown.get_attribute("id") == f"p{number}",
                      f"{card}: jump to {number} failed")
        browser.close()


def main(browser=False):
    print(f"Preflight {ROOT}")
    with ExitStack() as stack:
        docs = {}
        for name in PAGES:
            path = DOCS/(name+".pdf")
            if not path.is_file():
                check(False,f"Missing {path}")
                print(f"FAIL  Missing {path}")
                continue
            docs[name] = stack.enter_context(fitz.open(path))
            run(f"Structure, rendering, links: {name} ({len(docs[name])} pages)", structural,name,docs[name])
        run("Supplement contents and log positions",supplement_parity,docs)
        for name,folios in (("Layer-by-Layer",range(1,129)),("Photo-Atlas",ATLAS)):
            if name in docs:
                run(f"A2 {name}: all 25 gallery round trips",gallery,docs[name],folios)
        for name,off in (("Layer-by-Layer",0),("Workshop",84)):
            if name in docs:
                run(f"R1/W4 {name}: seven unit labels and six timing samples",headings,docs[name],off)
        if "Layer-by-Layer" in docs:
            run("Index, diagnosis, calibration and wiring links",routes,docs["Layer-by-Layer"])
            run(f"{len(SHEETS)} duplex replacement sheets",replacement_sheets,docs["Layer-by-Layer"])
            run("Edition 5 and 6 reviews: examples, sequence, art and bench checks",review,docs["Layer-by-Layer"])
    run("Markdown local links, images and headings",markdown)
    run("Three ZIP manifests, CRC and exact content",archives)
    run("D1–D3 offline reader static checks",reader)
    for name,off in (("Layer-by-Layer",0),("Workshop-Logs",53)):
        path = DOCS/(name+".pdf")
        run(f"R2/S4 {name}: 46 fields, keys and catalog",form_structure,path,off)
        for engine in ("fitz","pypdf"):
            run(f"{name}: {engine} writes C then A/B/D and counts, both engines reopen",roundtrip,path,off,engine)
    if browser:
        run("Offline Chromium search results and card navigation", browser_checks)
    else:
        print("Skipped browser interactions. Add --browser to replay search.csv.")
    print("Skipped physical builds, human trials, iPhone and live websites.")
    print(f"{TOTAL} assertions, {len(ISSUES)} failures")
    return int(bool(ISSUES))


if __name__ == "__main__":
    sys.exit(main(args.browser))
