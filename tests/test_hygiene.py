import json
import struct
import zlib

from tools.hygiene import run_checks

BACKSLASH = chr(92)
LONG_DASH = chr(0x2014)
SHORT_DASH = chr(0x2013)


def make_tree(tmp_path, files, terms=None):
    (tmp_path / ".gitignore").write_text("_admin/\nignored/\n*.tmp\n", encoding="utf-8")
    if terms is not None:
        (tmp_path / "_admin").mkdir()
        (tmp_path / "_admin" / "scan-terms.json").write_text(json.dumps(terms), encoding="utf-8")
    for name, content in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
    return tmp_path


def rules_found(root, level="fail"):
    return sorted({f.rule for f in run_checks(root) if f.level == level})


def png_bytes(extra_chunk=None):
    def chunk(kind, data):
        body = kind + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0))
    pixels = chunk(b"IDAT", zlib.compress(b"\x00\x00"))
    middle = chunk(*extra_chunk) if extra_chunk else b""
    return b"\x89PNG\r\n\x1a\n" + header + middle + pixels + chunk(b"IEND", b"")


def test_clean_tree_passes(tmp_path):
    root = make_tree(tmp_path, {"notes.md": "A short clean sentence.\n", "plot.png": png_bytes()})
    assert run_checks(root) == []


def test_dashes_are_found(tmp_path):
    root = make_tree(tmp_path, {"a.md": f"one {LONG_DASH} two\n", "b.md": f"pages 3{SHORT_DASH}5 here\n"})
    assert rules_found(root) == ["dash"]
    assert len([f for f in run_checks(root) if f.rule == "dash"]) == 2


def test_page_range_in_a_reference_list_is_allowed(tmp_path):
    text = f"# Title\n\nBody.\n\n## References\n\nA. Author, Journal 1, 3{SHORT_DASH}5.\n"
    assert run_checks(make_tree(tmp_path, {"a.md": text})) == []


def test_dates_paths_addresses_and_secrets_are_found(tmp_path):
    files = {
        "a.md": "Run finished 2031-02-03.\n",
        "b.md": "Written on 4 " + "March" + " in the evening.\n",
        "c.py": "ROOT = '" + "D:" + BACKSLASH + "work'\n",
        "d.py": "HOME = '/" + "home" + "/someone'\n",
        "e.md": "Write to someone" + "@" + "example.org today.\n",
        "f.py": "KEY = 'ghp_" + "a" * 36 + "'\n",
    }
    root = make_tree(tmp_path, files)
    assert rules_found(root) == ["address", "date", "path", "secret"]


def test_listed_terms_names_and_exceptions(tmp_path):
    terms = {
        "story_terms": ["zebra"],
        "allow_listed_terms": ["walrus"],
        "surnames": ["Quixote"],
        "restricted_names": [{"name": "Panza", "allowed": [{"path": "LICENSE", "line": "Copyright"}]}],
        "style_terms": ["splendid"],
    }
    files = {
        "a.py": "zebra_count = 1\n",
        "b.md": "The walrus is here.\n",
        "c.md": "Quixote said so.\n\n## References\n\nQuixote, A. Title.\n",
        "LICENSE": "Copyright (c) S. Panza\n",
        "d.md": "Panza wrote this. A splendid day.\n",
        "ignored/e.md": "zebra\n",
        "f.tmp": "zebra\n",
    }
    root = make_tree(tmp_path, files, terms)
    failures = [f for f in run_checks(root) if f.level == "fail"]
    assert sorted((f.path, f.rule) for f in failures) == [
        ("a.py", "term"), ("b.md", "term"), ("c.md", "name"), ("d.md", "name"),
    ]
    assert rules_found(root, "warn") == ["style"]

    allow = {"allowed": [{"file": "b.md", "phrase": "The walrus is here", "reason": "test"}]}
    (root / "_admin" / "scan-allow.json").write_text(json.dumps(allow), encoding="utf-8")
    assert ("b.md", "term") not in {(f.path, f.rule) for f in run_checks(root)}


def test_image_metadata_is_found(tmp_path):
    root = make_tree(tmp_path, {"plot.png": png_bytes((b"tIME", b"\x07\xe9\x01\x01\x00\x00\x00"))})
    assert rules_found(root) == ["metadata"]


def test_long_sentences_and_paragraphs_warn(tmp_path):
    long_sentence = " ".join(["word"] * 40) + "."
    many = " ".join(f"Sentence number {i} is short." for i in range(10))
    root = make_tree(tmp_path, {"a.md": long_sentence + "\n\n" + many + "\n"})
    assert rules_found(root, "warn") == ["length"]
    assert len([f for f in run_checks(root) if f.rule == "length"]) == 2
