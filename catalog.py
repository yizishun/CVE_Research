"""Rebuild a private, disposable SQLite index from the local reading notes."""
import os
import re
import sqlite3
import sys
import tempfile
import tomllib
from contextlib import closing
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".local"
SCHEMA = """
CREATE TABLE cases (
    id TEXT PRIMARY KEY, os TEXT, subsystem TEXT, title TEXT,
    tags TEXT, related TEXT, source TEXT, checked TEXT, record_state TEXT,
    stage TEXT, verification TEXT, path TEXT, notes TEXT, poc_status TEXT
);
CREATE TABLE revisions (
    id TEXT REFERENCES cases(id), branch TEXT, fixed TEXT,
    advisory_tip TEXT, fixes TEXT, tests TEXT
);
"""


def add_case(db, folder):
    data = tomllib.loads((folder / "meta.toml").read_text())
    notes = (folder / "notes.md").read_text()
    key = data["id"]
    if not re.fullmatch(r"CVE-\d{4}-\d{4,}", key) or (
        folder.name != key or folder.parent.name != key.split("-")[1]
    ):
        raise ValueError("编号、目录或年份不一致")
    for name, allowed in {
        "os": ("linux", "freebsd"),
        "stage": ("queued", "reading", "reviewed"),
        "record_state": ("unknown", "PUBLISHED", "REJECTED"),
        "poc_status": ("not_started", "in_progress", "paused", "written"),
        "verification": ("not_run", "passed", "failed", "inconclusive"),
    }.items():
        if data[name] not in allowed:
            raise ValueError(f"{name} 应为 {allowed} 中的一项")
    if not all(data[k].strip() for k in ("title", "source", "subsystem")):
        raise ValueError("请填写标题、来源和子系统")
    if data["verification"] != "not_run" and not any((folder / "runs").glob("*.md")):
        raise ValueError("请在 runs/ 中添加验证记录")
    db.execute("INSERT INTO cases VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
        key, data["os"], data["subsystem"], data["title"],
        " ".join(data["tags"]), " ".join(data["related"]), data["source"],
        date.fromisoformat(str(data["checked"])).isoformat(), data["record_state"],
        data["stage"], data["verification"], str(folder.relative_to(ROOT)), notes,
        data["poc_status"],
    ))
    for rev in data.get("revisions", []):
        db.execute("INSERT INTO revisions VALUES (?,?,?,?,?,?)", (
            key, rev["branch"], rev.get("fixed"), rev.get("advisory_tip"),
            " ".join(rev.get("fixes", [])), " ".join(rev.get("tests", [])),
        ))


def main(terms):
    CACHE.mkdir(mode=0o700, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=CACHE)
    os.close(fd)
    try:
        with closing(sqlite3.connect(name)) as db, db:
            db.executescript(SCHEMA)
            for folder in sorted((ROOT / "cases").glob("*/*")):
                if folder.is_dir() and not folder.name.startswith("."):
                    try:
                        add_case(db, folder)
                    except (KeyError, OSError, TypeError, ValueError, sqlite3.Error) as e:
                        raise SystemExit(f"{folder}: {e}") from e
            rows = db.execute("SELECT * FROM cases ORDER BY id").fetchall()
        os.replace(name, CACHE / "catalog.sqlite")
    finally:
        Path(name).unlink(missing_ok=True)

    for row in rows:
        # Search the case's own fields and notes, excluding its related IDs.
        body = " ".join(row[:5] + row[6:]).casefold()
        if all(term.casefold() in body for term in terms):
            print(f"{row[0]}  {row[1]:7}  {row[2]:8}  {row[9]:8}  "
                  f"PoC={row[13]:11}  {row[10]:12}  {row[3]}")


if __name__ == "__main__":
    main(sys.argv[1:])
