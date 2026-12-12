#!/usr/bin/env python3
"""Check the review copy without running TeX or a proof assistant."""

from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import os
import re
import shutil
import subprocess
import sys
import zlib

ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
PDF = ROOT / "output" / "pdf"
AUX = TEX / ".aux"
JOBS = ("paper-en", "paper-zh", "significance-en", "significance-zh")
CHAPTERS = ("abstract", *(f"{n:02d}" for n in range(1, 11)), "significance")
DISPLAY = re.compile(
    r"\\\[.*?\\\]|\\begin\{(equation\*?|align\*?|gather\*?|multline\*?)\}.*?\\end\{\1\}",
    re.S,
)
INLINE = re.compile(r"\$([^$]+)\$")
SPACE = re.compile(r"\s+")
PRIVATE = re.compile(r"(?:file:/{2}|mailto:|/(?:Users|home|private|Volumes)/[^/\s]+/|"
                     r"[A-Za-z]:\\(?:Users|Documents)\\|[\w.+-]+@[\w.-]+\.\w+)", re.I)
REPOSITORY = re.compile(r"https?://github\.com/([^\s)}]+)", re.I)
PUBLIC_SOURCE = re.compile(
    r"(?:openai/math|anthropics/formal-math|google-deepmind/formal-papers)/"
    r"(?:tree|blob)/[0-9a-f]{40}/.+"
)
WARNING = re.compile(
    r"Warning:|Overfull \\[hv]box|Underfull \\[hv]box|Missing character|"
    r"Undefined control sequence|^! |multiply defined|undefined (?:citations|references)|"
    r"Rerun to get|LaTeX Error|Emergency stop", re.M
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_links(text, name):
    # Limit repository citations to the versioned public sources of this edition.
    for target in REPOSITORY.findall(text):
        require(PUBLIC_SOURCE.fullmatch(target), f"Inspect repository reference in {name}")


def manifest():
    """Admit only the explicit public file set, including hidden-file exclusions."""
    accepted = {"README.md", "MAP.md", "PRIOR.md", "NOTICE.md", "build.sh", "check.py",
                "license/OpenAI.txt", "output/pdf/SHA256SUMS"}
    accepted.update(f"output/pdf/{job}.pdf" for job in JOBS)
    accepted.update(f"tex/{job}.tex" for job in JOBS)
    accepted.update(f"tex/{file}.tex" for file in
                    ("notation", "paper", "reference", "significance", "style"))
    accepted.update(f"tex/{lang}/{name}.tex" for lang in ("en", "zh") for name in CHAPTERS)
    entries = {}
    for line in read(ROOT / "MANIFEST.sha256").splitlines():
        key, name = line.split("  ", 1)
        require(name in accepted and name not in entries, f"Unexpected manifest entry {name}")
        entries[name] = key
    require(entries.keys() == accepted, f"Missing entries {accepted - entries.keys()}")
    for name, key in entries.items():
        src = ROOT / name
        require(src.resolve() == src and src.is_file(), f"Expected an ordinary file at {name}")
        require(digest(src) == key, f"Changed file {name}")
    sums = [f"{digest(PDF / (job + '.pdf'))}  {job}.pdf" for job in JOBS]
    require(read(PDF / "SHA256SUMS").splitlines() == sums, "PDF checksums differ")
    for name in accepted:
        if name.endswith((".md", ".tex")):
            content = read(ROOT / name)
            require(not PRIVATE.search(content), f"Check personal or local data in {name}")
            check_links(content, name)
            require(not re.search(r"(?<![\w/])t1[a-z0-9]{2}\b|(?:^|\s)@[a-zA-Z][\w-]{2,}", content),
                    f"Review possible internal identifier in {name}")
            if name.endswith(".tex"):
                # Each typesetting input is a component of this article.
                for ref in re.findall(r"\\input\{([^}]+)\}", content):
                    paths = [ref.replace(r"\Lang", lang) for lang in ("en", "zh")]
                    require(all("tex/" + path in accepted for path in paths),
                            f"Unlisted TeX input in {name}: {ref}")
        if name.endswith(".md"):
            for link in re.findall(r"\]\(([^)]+)\)", read(ROOT / name)):
                if link.startswith(("https://", "#")):
                    continue
                ref = link.split("#", 1)[0]
                require(ref in accepted or ref == "MANIFEST.sha256", f"Unlisted link {ref} in {name}")
    print(f"Validated {len(entries)} files and the four delivered PDF checksums")
    return entries


def display_math(text):
    # Keep inline variables embedded in translated prose, for instance in cases.
    text = re.sub(r"\\text\{([^{}]*)\}", lambda m: "".join(INLINE.findall(m[1])), text)
    text = SPACE.sub("", text)
    return re.sub(r"[.。](?=\\(?:\]|end\{))", "", text)


def locators(text):
    """Retain theorem numbers and their ordering through translated citation notes."""
    return [
        (keys, re.findall(r"(?:[A-Z]\.)?\d+(?:\.[a-zA-Z0-9]+)*", note))
        for note, keys in re.findall(r"\\cite(?:\[([^]]*)\])?\{([^}]+)\}", text)
    ]


def split_article(text):
    blocks = [display_math(item[0]) for item in DISPLAY.finditer(text)]
    paragraphs = DISPLAY.sub("<display>", text).strip().split("\n\n")
    groups = []
    for paragraph in paragraphs:
        require(paragraph.count("$") % 2 == 0, "Unpaired inline math delimiter")
        groups.append(Counter(SPACE.sub("", x) for x in INLINE.findall(paragraph)))
    return blocks, groups


def parallel():
    total_blocks = total_inline = 0
    labels, refs, cites = [], [], []
    patterns = {
        "label": r"\\label\{([^}]+)\}",
        "reference": r"\\(?:eq)?ref\{([^}]+)\}",
        "citation": r"\\cite(?:\[[^]]*\])?\{([^}]+)\}",
        "structure": r"\\(begin|end)\{([^}]+)\}",
        "link": r"\\source(Diagonal|Semi|Paper)(?:\{([\w\-./]+)\})?",
    }
    for chapter in CHAPTERS:
        texts = [read(TEX / lang / f"{chapter}.tex") for lang in ("en", "zh")]
        require(locators(texts[0]) == locators(texts[1]), f"Citation numbers differ in {chapter}")
        (en, left), (zh, right) = map(split_article, texts)
        require(en == zh, f"Display mismatch in {chapter}")
        require(len(left) == len(right), f"Paragraph count mismatch in {chapter}")
        for i, (a, b) in enumerate(zip(left, right), 1):
            require(a == b, f"Inline math differs in {chapter}, paragraph {i}: {a-b} / {b-a}")
        total_blocks += len(en)
        total_inline += sum(sum(counter.values()) for counter in left)
        for kind, pattern in patterns.items():
            a, b = (re.findall(pattern, text) for text in texts)
            require(a == b, f"Bilingual {kind} mismatch in {chapter}")
            if kind == "label":
                labels.extend(a)
            elif kind == "reference":
                refs.extend(a)
            elif kind == "citation":
                cites.extend(k for seq in a for k in seq.split(","))
    keys = re.findall(r"\\bibitem\{([^}]+)\}", read(TEX / "reference.tex"))
    require(len(keys) == len(set(keys)) and set(keys) == set(cites), "Bibliography mismatch")
    require(len(labels) == len(set(labels)) and set(refs) <= set(labels), "Label mismatch")
    print(f"Matched {total_blocks} displays, {total_inline} inline expressions, "
          f"{len(labels)} labels and {len(keys)} bibliography entries per language")
    return set(labels), set(keys)


def poppler(*args):
    result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            encoding="utf-8", env={**os.environ, "LC_ALL": "C"})
    require(result.returncode == 0 and not result.stderr.strip(), result.stderr.strip() or str(args))
    return result.stdout


def check_chinese(file, kind):
    # The standard Fandol CID subsets can rely on the reader's CMap.
    # Check the explicit replacement text and the extracted Han characters as well.
    streams = re.findall(rb"stream\r?\n(.*?)\r?\n?endstream", file.read_bytes(), re.S)
    actual = 0
    for stream in streams:
        if stream.startswith(b"x"):
            try:
                stream = zlib.decompress(stream)
            except zlib.error:
                continue
        actual += stream.count(b"/ActualText")
    require(actual > 0, f"Missing replacement text in {file.name}")
    chapters = CHAPTERS[:-1] if kind == "paper" else ("significance",)
    source = "\n".join(read(TEX / "zh" / f"{ch}.tex") for ch in chapters)
    han = re.compile(r"[\u3400-\u9fff]")
    needed = han.findall(source)
    extracted = iter(han.findall(poppler("pdftotext", "-raw", str(file), "-")))
    for index, char in enumerate(needed):
        if char not in extracted:
            nearby = "".join(needed[max(index - 12, 0):index + 12])
            raise ValueError(f"Check Han text in {file.name} at {index}, near {nearby}")
    print(f"Recovered {len(needed)} Han characters in source order from {file.name}")


def check_pdf(folder):
    for tool in ("pdfinfo", "pdffonts", "pdftotext", "pdfdetach"):
        require(shutil.which(tool), f"Install Poppler to use {tool}")
    paired = {}
    for job in JOBS:
        file = folder / f"{job}.pdf"
        info = poppler("pdfinfo", str(file))
        fields = {k: v.strip() for k, v in re.findall(r"^([\w ]+):[ \t]*(.*)$", info, re.M)}
        for macro, key in (("DocumentTitle", "Title"), ("DocumentSubject", "Subject")):
            value = re.search(r"\\newcommand\{\\" + macro + r"\}\{([^}]+)\}", read(TEX / f"{job}.tex"))
            require(value and value[1] == fields.get(key), f"Unexpected {key} in {job}")
        require(not fields.get("Author") and fields.get("Creator") == "XeLaTeX",
                f"Unexpected author or creator in {job}")
        require(fields.get("Metadata Stream") == "no" and fields.get("Custom Metadata") == "no",
                f"Inspect extra metadata in {job}")
        require(fields.get("JavaScript") == "no" and fields.get("Encrypted") == "no"
                and fields.get("Form") == "none", f"Unexpected interactive content in {job}")
        require(poppler("pdfdetach", "-list", str(file)).startswith("0 embedded files"),
                f"Unexpected attachment in {job}")
        text = poppler("pdftotext", str(file), "-")
        links = poppler("pdfinfo", "-url", str(file))
        require(not PRIVATE.search(info + text + links), f"Inspect local or personal data in {job}")
        require("??" not in text and "\ufffd" not in text, f"Unresolved text in {job}")
        check_links(links, job)
        for word in ("OpenAI", "a722fedb", "候选证明" if job.endswith("zh") else "Proposed proof"):
            require(word in text, f"Missing status or attribution in {job}")
        urls = {line.split()[-1] for line in links.splitlines()[1:] if line.strip()}
        require(urls and all(url.startswith("https://") for url in urls), f"Inspect links in {job}")
        kind = job.split("-")[0]
        require(urls == paired.setdefault(kind, urls), f"Different reference links in {job}")
        if kind == "significance":
            require(fields.get("Pages") == "2", f"Check printed page count on {job}")
        if kind == "paper":
            title = "参考文献" if job.endswith("zh") else "References"
            pages = poppler("pdftotext", "-layout", str(file), "-")
            require(title in pages, f"Missing bibliography in {job}")
            refs = pages.rsplit(title, 1)[-1]
            numbers = [int(n) for n in re.findall(r"^\s*\[(\d+)\]", refs, re.M)]
            count = len(re.findall(r"\\bibitem\{", read(TEX / "reference.tex")))
            require(numbers == list(range(1, count + 1)), f"Check printed references in {job}")
        fonts = poppler("pdffonts", str(file)).splitlines()[2:]
        require(fonts and all(row.split()[-5:-3] == ["yes"] * 2 for row in fonts),
                f"Check embedded font subsets in {job}")
        require(all(row.split()[-3] == "yes" or "Fandol" in row for row in fonts),
                f"Check font mapping in {job}")
        if job.endswith("zh"):
            check_chinese(file, kind)
        print(f"{file.name}  {fields['Pages']} pages, {len(urls)} distinct links, {len(fonts)} embedded fonts")


def check_build(labels, keys):
    tables = []
    for job in JOBS:
        log = read(AUX / f"{job}.log")
        issue = WARNING.search(log)
        require(issue is None and "Output written on" in log, f"Inspect {job}.log for {issue}")
        if job.startswith("paper"):
            aux = read(AUX / f"{job}.aux")
            table = dict(re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]+)\}", aux))
            bib = dict(re.findall(r"\\bibcite\{([^}]*)\}\{([^}]+)\}", aux))
            require(table.keys() == labels and bib.keys() == keys, f"Incomplete auxiliary data for {job}")
            tables.append((table, bib))
    require(tables[0] == tables[1], "Bilingual numbering differs")
    print("Final logs clean, bilingual numbering agrees")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", action="store_true", help="inspect delivered PDFs with Poppler")
    parser.add_argument("--build", action="store_true", help="inspect new logs, numbering and PDFs in tex/.aux")
    parser.add_argument("--export", type=Path, metavar="DIRECTORY",
                        help="copy the listed files into a new directory after validation")
    parser.add_argument("--archive", type=Path, metavar="ZIP",
                        help="create a new anonymous ZIP with fixed file metadata")
    args = parser.parse_args()
    entries = manifest()
    labels, keys = parallel()
    if args.pdf:
        check_pdf(PDF)
    if args.build:
        check_build(labels, keys)
        check_pdf(AUX)
    names = sorted([*entries, "MANIFEST.sha256"])
    if args.export:
        dest = args.export.resolve()
        require(not args.export.is_symlink(), "Choose a new ordinary directory")
        dest.mkdir(parents=True, exist_ok=False)
        for name in names:
            target = dest / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
            if name == "build.sh":
                target.chmod(0o755)
        print(f"Copied {len(names)} files into a new review directory")
    if args.archive:
        # Fixed headers and uncompressed entries keep timestamps, IDs and host paths out.
        with ZipFile(args.archive, "x") as archive:
            for name in names:
                info = ZipInfo("nef-boundary/" + name, (2026, 12, 12, 0, 0, 0))
                info.create_system = 3
                info.external_attr = (0o100755 if name == "build.sh" else 0o100644) << 16
                archive.writestr(info, (ROOT / name).read_bytes())
        with ZipFile(args.archive, "r") as archive:
            require(archive.namelist() == ["nef-boundary/" + n for n in names], "Archive file list differs")
            for name in names:
                require(archive.read("nef-boundary/" + name) == (ROOT / name).read_bytes(),
                        f"Archive data differ for {name}")
        print(f"Archived and checked {len(names)} files, SHA-256 {digest(args.archive)}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
