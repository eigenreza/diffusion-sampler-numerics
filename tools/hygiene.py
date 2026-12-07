"""Checks that the published tree is clean and consistent.

The checks cover typography (dash characters), reproducibility (no dates,
timestamps, local paths, addresses or secrets in text files or in the
metadata of images and PDFs) and prose length. Word lists and exceptions are
read from an optional local configuration directory; when it is absent the
checks that need them are skipped.

A file is checked when the ignore file of the repository does not exclude it.
"""

from __future__ import annotations

import fnmatch
import json
import re
import struct
import tomllib
from dataclasses import dataclass
from pathlib import Path

TEXT_SUFFIXES = {
    ".py", ".md", ".txt", ".toml", ".json", ".csv", ".cfg", ".ini", ".yml",
    ".yaml", ".tex", ".bib", ".html", ".css", ".js", ".svg", "",
}
PROSE_SUFFIXES = {".md", ".tex"}
BINARY_CHECKED = {".png", ".pdf", ".gif"}
LOCAL_CONFIG_DIR = "_admin"
ALWAYS_SKIPPED_DIRS = {".git"}

MAX_SENTENCE_WORDS = 35
MAX_PARAGRAPH_SENTENCES = 8

EM_DASH = "\u2014"
EN_DASH = "\u2013"

MONTH = (
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|"
    r"Dec(?:ember)?)"
)
DATE_PATTERNS = [
    re.compile(r"(?<![\d.])(?:19|20)\d{2}-\d{2}-\d{2}(?![\d.])"),
    re.compile(MONTH + r"\.?\s+\d{1,2}(?:st|nd|rd|th)?\b(?!\s*[=<>*/+)\]])"),
    re.compile(r"\b\d{1,2}(?:st|nd|rd|th)?\s+" + MONTH + r"\b"),
    re.compile(MONTH + r"\.?,?\s+(?:19|20)\d{2}\b"),
]
PATH_PATTERNS = [
    re.compile(r"(?<![A-Za-z])[A-Z]:\\{1,2}[A-Za-z_.]"),
    re.compile(r"/(?:home|Users|sessions)/"),
]
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
ALLOWED_EMAIL_SUFFIX = "@users.noreply.github.com"
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"\bhf_[A-Za-z0-9]{30,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
]


@dataclass
class Finding:
    level: str  # "fail" or "warn"
    path: str
    line: int
    rule: str
    message: str

    def format(self) -> str:
        where = f"{self.path}:{self.line}" if self.line else self.path
        return f"[{self.level}] {where}: {self.rule}: {self.message}"


def word_pattern(term: str) -> re.Pattern:
    """Whole-word, case-insensitive pattern; underscores count as separators."""
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", re.IGNORECASE)


class IgnoreRules:
    """A small reader for the subset of ignore-file syntax used in this repository."""

    def __init__(self, lines: list[str]):
        self.rules: list[tuple[str, bool, bool]] = []
        for raw in lines:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            directory_only = line.endswith("/")
            line = line.rstrip("/")
            anchored = "/" in line
            self.rules.append((line.lstrip("/"), directory_only, anchored))

    def excludes(self, relative: str, is_dir: bool) -> bool:
        parts = relative.split("/")
        for pattern, directory_only, anchored in self.rules:
            if anchored:
                if fnmatch.fnmatch(relative, pattern) and (is_dir or not directory_only):
                    return True
                continue
            if directory_only and not is_dir:
                continue
            if fnmatch.fnmatch(parts[-1], pattern):
                return True
        return False


def load_local_config(root: Path) -> dict:
    """Word lists and exceptions from the local configuration directory, if present."""
    config: dict = {}
    for name in ("scan-terms.json", "scan-allow.json"):
        path = root / LOCAL_CONFIG_DIR / name
        if path.exists():
            config[name] = json.loads(path.read_text(encoding="utf-8"))
    return config


def published_files(root: Path, config: dict) -> list[Path]:
    """All files that the ignore file does not exclude, in sorted order."""
    ignore_path = root / ".gitignore"
    lines = ignore_path.read_text(encoding="utf-8").splitlines() if ignore_path.exists() else []
    lines += config.get("scan-terms.json", {}).get("private_paths", [])
    rules = IgnoreRules(lines)
    found: list[Path] = []

    def walk(directory: Path) -> None:
        for entry in sorted(directory.iterdir()):
            relative = entry.relative_to(root).as_posix()
            if entry.is_dir():
                if entry.name in ALWAYS_SKIPPED_DIRS or rules.excludes(relative, True):
                    continue
                walk(entry)
            elif not rules.excludes(relative, False):
                found.append(entry)

    walk(root)
    return found


def reference_line_flags(lines: list[str], suffix: str) -> list[bool]:
    """Mark the lines that belong to a reference list.

    In Markdown a reference list runs from a heading named "References" to the
    next heading of the same or a higher level. In text extracted from a PDF,
    and in LaTeX and BibTeX sources, it runs from that heading to the end.
    """
    flags = [False] * len(lines)
    if suffix == ".bib":
        return [True] * len(lines)
    inside = False
    level = 0
    for index, line in enumerate(lines):
        stripped = line.strip()
        heading = re.match(r"^(#+)\s+(.*)$", stripped) if suffix == ".md" else None
        if suffix == ".md":
            if heading:
                if inside and len(heading.group(1)) <= level:
                    inside = False
                if heading.group(2).strip().lower() in {"references", "bibliography"}:
                    inside = True
                    level = len(heading.group(1))
        elif stripped.lower() in {"references", "bibliography"} or "\\begin{thebibliography}" in stripped:
            inside = True
        flags[index] = inside
    return flags


def check_text(relative: str, text: str, suffix: str, config: dict) -> list[Finding]:
    findings: list[Finding] = []
    terms = config.get("scan-terms.json", {})
    allow = config.get("scan-allow.json", {}).get("allowed", [])
    lines = text.splitlines()
    in_references = reference_line_flags(lines, suffix)

    fail_terms = [(t, word_pattern(t)) for key in ("story_terms", "tool_terms", "usernames") for t in terms.get(key, [])]
    date_terms = [(t, word_pattern(t)) for t in terms.get("date_terms", [])]
    listed_terms = [(t, word_pattern(t)) for t in terms.get("allow_listed_terms", [])]
    surnames = [(t, word_pattern(t)) for t in terms.get("surnames", [])]
    style_terms = [(t, word_pattern(t)) for t in terms.get("style_terms", [])]
    restricted = terms.get("restricted_names", [])

    for number, line in enumerate(lines, start=1):
        refs = in_references[number - 1]
        if EM_DASH in line:
            findings.append(Finding("fail", relative, number, "dash", "em dash (U+2014)"))
        if EN_DASH in line:
            stripped = re.sub(r"\d" + EN_DASH + r"\d", "", line)
            if not refs or EN_DASH in stripped:
                findings.append(Finding("fail", relative, number, "dash", "en dash (U+2013) outside a page range in a reference list"))
        if not refs:
            for pattern in DATE_PATTERNS:
                match = pattern.search(line)
                if match:
                    findings.append(Finding("fail", relative, number, "date", f"date-like text '{match.group(0)}'"))
            for term, pattern in date_terms:
                if pattern.search(line):
                    findings.append(Finding("fail", relative, number, "date", f"listed word '{term}'"))
        for pattern in PATH_PATTERNS:
            match = pattern.search(line)
            if match:
                findings.append(Finding("fail", relative, number, "path", f"local path '{match.group(0)}'"))
        for match in EMAIL_PATTERN.finditer(line):
            if not match.group(0).endswith(ALLOWED_EMAIL_SUFFIX):
                findings.append(Finding("fail", relative, number, "address", f"e-mail address '{match.group(0)}'"))
        for pattern in SECRET_PATTERNS:
            if pattern.search(line):
                findings.append(Finding("fail", relative, number, "secret", "text that looks like a key, token or network address"))
        for term, pattern in fail_terms:
            if pattern.search(line):
                findings.append(Finding("fail", relative, number, "term", f"listed term '{term}'"))
        for term, pattern in listed_terms:
            if pattern.search(line):
                permitted = any(
                    entry.get("file") == relative and entry.get("phrase", "\0") in line for entry in allow
                )
                if not permitted:
                    findings.append(Finding("fail", relative, number, "term", f"listed term '{term}' without an exception entry"))
        for term, pattern in surnames:
            if pattern.search(line) and not refs:
                findings.append(Finding("fail", relative, number, "name", f"listed name '{term}' outside a reference list"))
        for entry in restricted:
            if word_pattern(entry["name"]).search(line):
                permitted = any(
                    fnmatch.fnmatch(relative, rule["path"]) and re.search(rule.get("line", ""), line)
                    for rule in entry.get("allowed", [])
                )
                if not permitted:
                    findings.append(Finding("fail", relative, number, "name", f"restricted name '{entry['name']}' in a place that is not permitted"))
        if suffix in PROSE_SUFFIXES or suffix == ".pdf":
            for term, pattern in style_terms:
                if pattern.search(line):
                    findings.append(Finding("warn", relative, number, "style", f"listed word or phrase '{term}'"))
    return findings


def prose_paragraphs(text: str, suffix: str) -> list[tuple[int, str]]:
    """Paragraphs of running prose with their first line number.

    Code blocks, tables, headings, list items, display mathematics and LaTeX
    commands on their own line are left out.
    """
    paragraphs: list[tuple[int, str]] = []
    current: list[str] = []
    start = 0
    fenced = False
    display = False
    for number, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line.startswith("```"):
            fenced = not fenced
            line = ""
        if suffix == ".tex":
            if re.match(r"\\begin\{(equation|align|gather|multline|table|figure|tabular|thebibliography)", line):
                display = True
            if re.match(r"\\end\{(equation|align|gather|multline|table|figure|tabular|thebibliography)", line):
                display = False
                line = ""
        skip = (
            fenced or display or not line or line.startswith(("#", "|", "<!--", "%", "\\", "- ", "* ", "$$"))
            or re.match(r"^\d+\.\s", line) is not None
        )
        if skip:
            if current:
                paragraphs.append((start, " ".join(current)))
                current = []
            continue
        if not current:
            start = number
        current.append(line)
    if current:
        paragraphs.append((start, " ".join(current)))
    return paragraphs


def split_sentences(paragraph: str) -> list[str]:
    cleaned = re.sub(r"\$[^$]*\$", "X", paragraph)
    cleaned = re.sub(r"`[^`]*`", "X", cleaned)
    cleaned = re.sub(r"\b(e\.g|i\.e|cf|Eq|Fig|Sec|vs|et al)\.", r"\1", cleaned)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\\(])", cleaned)
    return [part for part in parts if part.strip()]


def check_prose(relative: str, text: str, suffix: str) -> list[Finding]:
    findings: list[Finding] = []
    for start, paragraph in prose_paragraphs(text, suffix):
        sentences = split_sentences(paragraph)
        if len(sentences) > MAX_PARAGRAPH_SENTENCES:
            findings.append(Finding("warn", relative, start, "length", f"paragraph of {len(sentences)} sentences"))
        for sentence in sentences:
            count = len(sentence.split())
            if count > MAX_SENTENCE_WORDS:
                findings.append(Finding("warn", relative, start, "length", f"sentence of {count} words: '{sentence[:60]}...'"))
    return findings


def check_png(relative: str, data: bytes) -> list[Finding]:
    findings: list[Finding] = []
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return [Finding("fail", relative, 0, "metadata", "not a PNG file")]
    position = 8
    while position + 8 <= len(data):
        (length,) = struct.unpack(">I", data[position:position + 4])
        kind = data[position + 4:position + 8].decode("latin-1")
        if kind in {"tIME", "tEXt", "zTXt", "iTXt", "eXIf"}:
            findings.append(Finding("fail", relative, 0, "metadata", f"PNG chunk {kind} present"))
        position += 12 + length
    return findings


def check_gif(relative: str, data: bytes) -> list[Finding]:
    findings: list[Finding] = []
    if b"\x21\xfe" in data:
        findings.append(Finding("fail", relative, 0, "metadata", "GIF comment block present"))
    if b"XMP DataXMP" in data:
        findings.append(Finding("fail", relative, 0, "metadata", "GIF XMP block present"))
    return findings


def expected_author(root: Path) -> str | None:
    project = root / "pyproject.toml"
    if not project.exists():
        return None
    authors = tomllib.loads(project.read_text(encoding="utf-8")).get("project", {}).get("authors", [])
    return authors[0].get("name") if authors else None


def check_pdf(relative: str, path: Path, root: Path, config: dict) -> list[Finding]:
    from pypdf import PdfReader

    findings: list[Finding] = []
    reader = PdfReader(str(path))
    info = reader.metadata or {}
    for key in ("/CreationDate", "/ModDate"):
        if key in info:
            findings.append(Finding("fail", relative, 0, "metadata", f"PDF information entry {key} present"))
    if reader.trailer["/Root"].get("/Metadata") is not None:
        findings.append(Finding("fail", relative, 0, "metadata", "PDF XMP metadata stream present"))
    # A paper names its author. A figure saved as a PDF file carries no author entry.
    author = expected_author(root)
    allowed = (author,) if relative.startswith("paper/") else (author, None)
    if author is not None and info.get("/Author") not in allowed:
        findings.append(Finding("fail", relative, 0, "metadata", "PDF author entry differs from the package author"))
    for key in ("/Creator", "/Producer"):
        value = str(info.get(key, ""))
        if value and not re.search(r"tex|latex", value, re.IGNORECASE):
            findings.append(Finding("fail", relative, 0, "metadata", f"PDF entry {key} names something other than LaTeX"))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    findings.extend(check_text(relative, text, ".pdf", config))
    return findings


def run_checks(root: Path) -> list[Finding]:
    """Run every check on the published tree and return the findings."""
    config = load_local_config(root)
    findings: list[Finding] = []
    for path in published_files(root, config):
        relative = path.relative_to(root).as_posix()
        suffix = path.suffix.lower()
        findings.extend(
            Finding(f.level, relative, 0, f.rule, "in the file name: " + f.message)
            for f in check_text(relative, relative, "", config)
            if f.rule in {"term", "name", "dash"}
        )
        if suffix in BINARY_CHECKED:
            data = path.read_bytes()
            if suffix == ".png":
                findings.extend(check_png(relative, data))
            elif suffix == ".gif":
                findings.extend(check_gif(relative, data))
            else:
                findings.extend(check_pdf(relative, path, root, config))
            continue
        if suffix not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            findings.append(Finding("fail", relative, 0, "encoding", "not valid UTF-8"))
            continue
        findings.extend(check_text(relative, text, suffix, config))
        if suffix in PROSE_SUFFIXES:
            findings.extend(check_prose(relative, text, suffix))
    findings.extend(check_private_prose_sources(root, config))
    findings.extend(check_readme_findings(root))
    return findings


def check_readme_findings(root: Path) -> list[Finding]:
    """The block of findings in the README must be what the stored findings give."""
    readme = root / "README.md"
    stored = root / "results" / "findings" / "order.json"
    if not readme.exists() or not stored.exists():
        return []
    from sampler_numerics.experiments import findings as generator

    text = readme.read_text(encoding="utf-8")
    if generator.README_BEGIN not in text or generator.README_END not in text:
        return [Finding("fail", "README.md", 0, "numbers", "the markers of the block of findings are missing")]
    found = []
    block = generator.readme_block(json.loads(stored.read_text(encoding="utf-8"))["numbers"])
    if generator.with_readme_block(text, block) != text:
        message = "the block of findings differs from results/findings/order.json; run `python tasks.py findings`"
        found.append(Finding("fail", "README.md", 0, "numbers", message))
    found.extend(check_readme_findings_grids(root, text))
    return found


def check_readme_findings_grids(root: Path, text: str) -> list[Finding]:
    """The block of findings on time grids in the README must be what the stored findings give."""
    stored = root / "results" / "findings" / "grids.json"
    if not stored.exists():
        return []
    from sampler_numerics.experiments import findings_grids as generator

    block = generator.readme_block(json.loads(stored.read_text(encoding="utf-8"))["numbers"])
    if block is None:
        return []
    if generator.README_BEGIN not in text or generator.README_END not in text:
        return [Finding("fail", "README.md", 0, "numbers", "the markers of the block of findings on time grids are missing")]
    if generator.with_readme_block(text, block) != text:
        message = "the block of findings on time grids differs from results/findings/grids.json; run `python tasks.py findings`"
        return [Finding("fail", "README.md", 0, "numbers", message)]
    return []


def check_private_prose_sources(root: Path, config: dict) -> list[Finding]:
    """Check the LaTeX sources of the PDFs, which are kept out of the repository.

    Their text ends up in the published PDFs, so the same rules apply to them.
    """
    findings: list[Finding] = []
    for folder in sorted((root / "paper").glob("*/")) if (root / "paper").exists() else []:
        for path in sorted(folder.rglob("*.tex")) + sorted(folder.rglob("*.bib")):
            relative = path.relative_to(root).as_posix()
            text = path.read_text(encoding="utf-8")
            findings.extend(check_text(relative, text, path.suffix.lower(), config))
            if path.suffix.lower() == ".tex":
                findings.extend(check_prose(relative, text, ".tex"))
    return findings
