"""Checks for the independent project: Introduction to R.

Run from the repository folder:  python tests/check_results.py
Python 3 standard library only. It reads the files you commit; it does not run R
and does not judge your science. It checks that the project is complete: a plan,
documented data, changed scripts, at least three figures, a full report and a
ticked checklist, with no secrets or personal data.
"""

import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Fingerprints of the untouched starter files, so the check can tell whether
# you have started work on them.
STARTER = {
    "scripts/01_data.R": "4317b7385449481237786b68387c640b630f241902371859778dd30538f91546",
    "scripts/02_analysis.R": "6226a07fd3eb716c8857d06517d3cf838a55db67bc3f112c75ddb9db36b30814",
    "scripts/03_figures.R": "6f11eec100acc70c7ed038ea8cf7e7f899e5ff75f5c07713a393a2874cf5b4db",
}
STARTER_README = "09079a0bb258c79874c4ec4c95f6ade5b289789e9a2b15bbd931df21eee0ce03"

PLAN_HEADINGS = ["Route", "Question", "Why it matters", "Data", "Methods", "Expected figures", "Risks"]
REPORT_HEADINGS = ["Summary", "Question", "Data", "Methods", "Results", "Discussion and limitations",
                   "Reproducibility", "AI use", "References"]
MIN_WORDS_PLAN = 5        # per heading, except Route
MIN_WORDS_REPORT = 25     # per heading, except AI use and References
MIN_WORDS_AI = 5
WORDS_LOW, WORDS_HIGH = 1500, 2500
MIN_REFERENCES = 3
MIN_FIGURES = 3
MIN_FIGURE_BYTES = 5 * 1024
MAX_FILE_BYTES = 50 * 1024 * 1024
IMAGE_EXT = {".png", ".svg", ".pdf", ".jpg", ".jpeg"}
SCRIPT_EXT = {".r", ".qmd", ".rmd", ".py", ".sh"}
TEXT_EXT = {".r", ".qmd", ".rmd", ".md", ".txt", ".csv", ".tsv", ".py", ".sh", ".yml", ".yaml",
            ".json", ".toml", ".cfg", ".ini", ".env", ".rprofile", ".renviron", ""}
SKIP_DIRS = {".git", "data/downloaded", ".Rproj.user", "renv/library", ".quarto"}

RUN_COMMAND = re.compile(r"(\bRscript\s+\S+|\bsource\(\s*['\"]|\bquarto\s+render\b|\btargets::tar_make\(|\bbash\s+\S+\.sh)", re.I | re.M)

SECRETS = [
    ("an AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("a GitHub token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}")),
    ("an API key (sk-...)", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("a Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("a Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("a password, key or token written into the code",
     re.compile(r"\b(api[_\-]?key|secret|token|password|passwd)\b\s*(=|<-|:)\s*['\"][^'\"\s]{12,}['\"]", re.I)),
]

PERSONAL_COLUMNS = {
    "name", "first_name", "firstname", "last_name", "lastname", "surname", "full_name", "fullname",
    "patient_name", "email", "e_mail", "email_address", "address", "home_address", "street_address",
    "postcode", "post_code", "zip", "zipcode", "zip_code", "date_of_birth", "dateofbirth", "birth_date",
    "birthdate", "dob", "nhs", "nhs_number", "nhs_no", "nhsnumber", "phone", "phone_number",
    "telephone", "mobile", "mobile_number",
}


class Fail(Exception):
    pass


# ---------------------------------------------------------------- helpers

def fingerprint(path):
    text = path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    text = "\n".join(line.rstrip() for line in text.split("\n")).strip()
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read(rel):
    path = ROOT / rel
    if not path.is_file():
        raise Fail(f"{rel} is missing; keep the file from the template and write in it")
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def strip_comments(text):
    return re.sub(r"<!--.*?-->", " ", text, flags=re.S)


def strip_code(text):
    return re.sub(r"^(```|~~~).*?^\1[^\n]*$", " ", text, flags=re.S | re.M)


def words(text):
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)      # images: keep the alt text
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)       # links: keep the link text
    return re.findall(r"[A-Za-z0-9À-ɏ]+(?:['’.\-][A-Za-z0-9À-ɏ]+)*", text)


def sections(text):
    """Level-2 headings (## ...) and the text under each, comments removed."""
    out = {}
    parts = re.split(r"^##\s+(.+?)\s*#*\s*$", strip_comments(text), flags=re.M)
    for i in range(1, len(parts), 2):
        name = parts[i].strip().rstrip(":").strip()
        out[name.lower()] = parts[i + 1]
    return out


def find_section(secs, name):
    return secs.get(name.lower())


def placeholder(body):
    return re.search(r"\bTODO\b|write (here|your)|lorem ipsum|\[your|<your", body, re.I)


def walk():
    for path in sorted(ROOT.rglob("*")):
        rel = path.relative_to(ROOT).as_posix()
        if any(rel == d or rel.startswith(d + "/") for d in SKIP_DIRS):
            continue
        if path.is_file():
            yield rel, path


def fmt(n):
    return f"{n:,}"


# ---------------------------------------------------------------- checks

def check_plan():
    text = read("plan.md")
    secs = sections(text)
    missing = [h for h in PLAN_HEADINGS if find_section(secs, h) is None]
    if missing:
        raise Fail(f"plan.md is missing the heading(s) {', '.join('## ' + h for h in missing)}; keep the template headings")
    route = re.sub(r"[*_`>#]", "", find_section(secs, "Route")).strip()
    first = re.match(r"(?:route[ \t]*[:\-\u2013\u2014]?[ \t]*)?([ABC])(?![A-Za-z0-9'\u2019])", route, re.I)
    letters = set()
    if first and (first.group(1).isupper() or route[:5].lower() == "route"):
        letters = {first.group(1).upper()}
    if not letters:
        letters = {m.upper() for m in re.findall(r"\broute[ \t]+([ABC])\b", route, re.I)}
    if not letters:
        raise Fail("plan.md: start the text under ## Route with the route you chose: A, B or C")
    if len(letters) > 1:
        raise Fail(f"plan.md: choose one route under ## Route; found {', '.join(sorted(letters))}")
    empty = []
    for h in PLAN_HEADINGS[1:]:
        body = find_section(secs, h)
        if len(words(body)) < MIN_WORDS_PLAN or placeholder(body):
            empty.append(h)
    if empty:
        raise Fail(f"plan.md: fill in {', '.join(empty)} in your own words (at least {MIN_WORDS_PLAN} words each)")
    return f"route {letters.pop()}"


def report_sections():
    text = read("report.md")
    secs = sections(text)
    missing = [h for h in REPORT_HEADINGS if find_section(secs, h) is None]
    if missing:
        raise Fail(f"report.md is missing the heading(s) {', '.join('## ' + h for h in missing)}; keep the template headings exactly")
    return text, secs


def check_report_headings():
    _, secs = report_sections()
    empty = []
    for h in REPORT_HEADINGS:
        if h in ("AI use", "References"):
            continue
        body = find_section(secs, h)
        if len(words(strip_code(body))) < MIN_WORDS_REPORT or placeholder(body):
            empty.append(h)
    if empty:
        raise Fail(f"report.md: write under {', '.join(empty)} (at least {MIN_WORDS_REPORT} words each, no TODOs left)")


def check_report_length():
    _, secs = report_sections()
    total = 0
    for name, body in secs.items():
        if name == "references":
            continue
        total += len(words(strip_code(body)))
    if total < WORDS_LOW:
        raise Fail(f"report.md has {fmt(total)} words (not counting References or code); aim for {fmt(WORDS_LOW)} to {fmt(WORDS_HIGH)}")
    if total > WORDS_HIGH:
        raise Fail(f"report.md has {fmt(total)} words (not counting References or code); cut it to {fmt(WORDS_HIGH)} or fewer, keeping what answers the question")
    return f"{fmt(total)} words"


def check_ai_use():
    _, secs = report_sections()
    body = find_section(secs, "AI use")
    if len(words(body)) < MIN_WORDS_AI or placeholder(body):
        raise Fail("report.md: say under ## AI use whether you used AI tools, and if so which, for what and how you checked the output")


def check_references():
    _, secs = report_sections()
    body = find_section(secs, "References")
    items = [line for line in body.split("\n")
             if re.match(r"\s*([-*+]|\d+[.)]|\[\d+\])\s+\S", line) and len(words(line)) >= 3]
    if len(items) < MIN_REFERENCES:
        raise Fail(f"report.md: list at least {MIN_REFERENCES} references or data citations under ## References, one per list item; found {len(items)}")
    return f"{len(items)} references"


def check_figures():
    folder = ROOT / "figures"
    images = sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in IMAGE_EXT) if folder.is_dir() else []
    big = [p for p in images if p.stat().st_size > MIN_FIGURE_BYTES]
    if len(big) < MIN_FIGURES:
        small = len(images) - len(big)
        extra = f" ({small} more are 5 KB or smaller; save at a readable size and resolution)" if small else ""
        raise Fail(f"figures/ needs at least {MIN_FIGURES} figures (PNG, SVG, PDF or JPG) over 5 KB; found {len(big)}{extra}. Save them from scripts/03_figures.R")
    report = strip_comments(read("report.md"))
    unused = [p.relative_to(ROOT).as_posix() for p in images
              if p.relative_to(ROOT).as_posix() not in report and p.name not in report]
    if unused:
        raise Fail(f"every figure in figures/ should be used in report.md; not yet referenced: {', '.join(unused)}")
    return f"{len(big)} figures"


def check_scripts():
    folder = ROOT / "scripts"
    scripts = sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix.lower() in SCRIPT_EXT) if folder.is_dir() else []
    if not scripts:
        raise Fail("scripts/ holds no scripts; keep your R scripts there")
    changed = [p for p in scripts if STARTER.get(p.relative_to(ROOT).as_posix()) != fingerprint(p)]
    if not changed:
        raise Fail("the scripts in scripts/ are still the untouched starters; write your code under the TODO comments")
    return f"{len(changed)} of {len(scripts)} changed"


def check_run_command():
    report = strip_comments(read("report.md"))
    if RUN_COMMAND.search(report):
        return
    readme = ROOT / "README.md"
    if readme.is_file() and fingerprint(readme) != STARTER_README and RUN_COMMAND.search(readme.read_text(encoding="utf-8", errors="replace")):
        return
    raise Fail("give the one-line command that reruns your analysis (for example Rscript scripts/01_data.R && ...) under ## Reproducibility in report.md")


def check_data_sources():
    text = strip_comments(read("data/README.md"))
    blocks = re.split(r"^###\s+", text, flags=re.M)[1:]
    good, half = 0, []
    for block in blocks:
        title = block.split("\n", 1)[0].strip()

        def field(name):
            m = re.search(rf"^[ \t]*[-*]?[ \t]*\**{name}\**[ \t]*:?\**[ \t]*:?[ \t]*(.*)$", block, re.I | re.M)
            return m.group(1).strip() if m else ""
        link, licence = field("Link"), field(r"Licen[cs]e")
        has_link = re.search(r"https?://\S+|\b(doi:|10\.\d{4,}/)\S+", link, re.I)
        if has_link and len(licence) >= 2:
            good += 1
        elif link or licence:
            half.append(title)
    if not good:
        hint = f" ({', '.join(half)} needs both)" if half else ""
        raise Fail(f"data/README.md: record at least one source with a web link and its licence{hint}")
    if re.search(r"^\s*[-*]\s*\[\s\]\s*I confirm", text, re.M | re.I):
        raise Fail("data/README.md: tick the personal-data statement once you have checked your data ([x])")
    return f"{good} source{'s' if good != 1 else ''}"


def check_large_files():
    big = [(rel, path.stat().st_size) for rel, path in walk() if path.stat().st_size > MAX_FILE_BYTES]
    if big:
        names = ", ".join(f"{rel} ({size / 1024 / 1024:.0f} MB)" for rel, size in big)
        raise Fail(f"files over 50 MB must not be committed: {names}. Download them with scripts/01_data.R into data/downloaded/ instead")


def check_secrets():
    found = []
    for rel, path in walk():
        if rel == "tests/check_results.py" or path.suffix.lower() not in TEXT_EXT or path.stat().st_size > 5 * 1024 * 1024:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in SECRETS:
            if pattern.search(text):
                found.append(f"{rel} (looks like {label})")
                break
    if found:
        raise Fail("remove secrets from your files, and change them where they were issued: " + "; ".join(found))


def check_personal_columns():
    found = []
    for rel, path in walk():
        if path.suffix.lower() not in {".csv", ".tsv"}:
            continue
        with path.open(encoding="utf-8-sig", errors="replace") as handle:
            header = handle.readline()
        sep = "\t" if path.suffix.lower() == ".tsv" or header.count("\t") > header.count(",") else ","
        cols = [re.sub(r"[\s\-.]+", "_", c.strip().strip('"\'').lower()) for c in header.split(sep)]
        hits = [c for c in cols if c in PERSONAL_COLUMNS]
        if hits:
            found.append(f"{rel}: {', '.join(hits)}")
    if found:
        raise Fail("these CSV columns look like personal data: " + "; ".join(found)
                   + ". Remove them; if a column is not personal (a gene or species name), rename it, for example gene_name")


def check_checklist():
    text = read("CHECKLIST.md")
    boxes = re.findall(r"^\s*[-*]\s*\[( |x|X)\]\s*(.+)$", text, re.M)
    if not boxes:
        raise Fail("CHECKLIST.md has no checklist; keep the template list")
    if not any(re.search(r"ready to share", item, re.I) for _, item in boxes):
        raise Fail("CHECKLIST.md: keep the last item, '- [ ] Ready to share'")
    open_items = [item.strip() for mark, item in boxes if mark == " "]
    if open_items:
        raise Fail(f"CHECKLIST.md: {len(open_items)} of {len(boxes)} boxes are not ticked yet, starting with '{open_items[0]}'")


CHECKS = [
    ("Plan · route and headings", check_plan),
    ("Report · headings filled", check_report_headings),
    ("Report · length", check_report_length),
    ("Report · AI use", check_ai_use),
    ("Report · references", check_references),
    ("Figures · three or more, used in the report", check_figures),
    ("Scripts · changed from the starter", check_scripts),
    ("Scripts · one-line run command", check_run_command),
    ("Data · sources with link and licence", check_data_sources),
    ("Data · no file over 50 MB", check_large_files),
    ("Safety · no secrets", check_secrets),
    ("Safety · no personal-data columns", check_personal_columns),
    ("Checklist · every box ticked", check_checklist),
]


def main():
    failed = 0
    for name, func in CHECKS:
        try:
            note = func()
            print(f"PASS  {name}" + (f" ({note})" if note else ""))
        except Fail as err:
            failed += 1
            print(f"FAIL  {name}: {err}")
    print()
    if failed:
        print(f"{failed} of {len(CHECKS)} checks failed. Read the message, fix that item, then push again.")
        sys.exit(1)
    print("All checks passed. Your project is complete: well done.")


if __name__ == "__main__":
    main()
