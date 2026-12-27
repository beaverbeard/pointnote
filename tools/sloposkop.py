"""Import the published Sloposkop runtime or build a self-contained PointNote ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "references/sloposkop"
UPSTREAM = "https://github.com/beaverbeard/sloposkop.git"
PREFIX = ".claude/skills/sloposkop/"
MODULES = "style slides scene type data ui series review".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory(folder):
    result = {}
    for p in sorted(folder.rglob("*")):
        require(not p.is_symlink(), f"Unexpected symlink: {p}")
        if p.is_file() and "__pycache__" not in p.parts:
            result[p.relative_to(folder).as_posix()] = digest(p.read_bytes())
    return result


def verify(folder):
    lock = json.loads((folder / "source.json").read_text())
    actual = inventory(folder)
    actual.pop("source.json")
    require(actual == lock["files"], "Embedded files changed outside sync")
    require(lock["repository"] == UPSTREAM and re.fullmatch("[a-f0-9]{40}", lock["commit"]), "Bad source")
    refs = folder / "references"
    cards = [json.loads(row) for row in (refs / "cards.jsonl").read_text().splitlines()]
    require(len(cards) == len({row["id"] for row in cards}) >= 576, "Missing or duplicate cards")
    for row in cards:
        require(row["rules"] and row["sources"] and row["check"], row["id"])
    codes = {code for row in cards for code in row["rules"]}
    modules = [p for p in refs.glob("*.md") if p.stem != "english"]
    ru = re.findall(r"^### ([A-Z]\d+) ·", "\n".join(p.read_text() for p in modules), re.M)
    en = re.findall(r"^- \*\*([A-Z]\d+)\*\*", (refs / "english.md").read_text(), re.M)
    require(len(ru) == len(en) == len(codes) >= 40 and set(ru) == set(en) == codes,
            "Russian, English and evidence indexes disagree")
    for name in MODULES + ["examples", "tools", "evidence"]:
        require((refs / (name + ".md")).stat().st_size, name)
    for name in ["lookup.py", "compare.py", "probe.js"]:
        require((folder / "scripts" / name).stat().st_size, name)
    require((folder / "guide.md").read_text().strip() and not list(folder.rglob("SKILL.md")),
            "Only PointNote may register as a skill")
    require((folder / "LICENSE").read_text().startswith("MIT License"), "Review upstream license")
    print(f"{len(codes)} checks, {len(cards)} cards, {lock['commit'][:12]}")
    return lock


def sync(source, revision):
    """Read Git blobs, never execute upstream code or follow upstream symlinks."""
    require(revision == "main" or re.fullmatch("[a-f0-9]{40}", revision), "Expected main or a commit")
    old = verify(DEST) if DEST.exists() else None
    with tempfile.TemporaryDirectory(dir=DEST.parent) as temp:
        tmp = Path(temp)
        repo = tmp / "source"
        stage = tmp / "staged"
        stage.mkdir()
        subprocess.run(["git", "init", "-q", "--bare", str(repo)], check=True)

        def git(*args):
            return subprocess.check_output(["git", "-C", str(repo), *args], timeout=120)

        git("fetch", "--quiet", "--depth=1", "--no-tags", source, revision)
        commit = git("rev-parse", "FETCH_HEAD").decode().strip()
        for item in git("ls-tree", "-r", "-z", commit, "--", PREFIX, "LICENSE").split(b"\0"):
            if not item:
                continue
            info, path = item.decode().split("\t", 1)
            mode, kind, oid = info.split()
            require(kind == "blob" and mode in ("100644", "100755"), path)
            key = path.removeprefix(PREFIX)
            if key.startswith("agents/"):
                continue
            require(key in ("SKILL.md", "LICENSE") or key.startswith(("references/", "scripts/", "assets/")),
                    f"New runtime path requires review: {path}")
            require(re.fullmatch(r"[a-zA-Z0-9./_-]+", key) and ".." not in key and not key.startswith("/"), path)
            content = git("cat-file", "blob", oid)
            if key == "SKILL.md":
                header, sep, body = content.partition(b"\n---\n")
                require(sep and header.startswith(b"---\nname: sloposkop\n"), "Unknown entry point")
                key, content = "guide.md", body.lstrip()
            target = stage / key
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        files = inventory(stage)
        if old:
            require(set(old["files"]) <= files.keys(), "Upstream removed a runtime file; review migration")
            require(files["LICENSE"] == old["files"]["LICENSE"], "License changed; review migration")
            if files == old["files"]:
                print("Runtime unchanged")
                return
        lock = dict(repository=UPSTREAM, commit=commit, files=files)
        (stage / "source.json").write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n")
        verify(stage)
        backup = tmp / "previous"
        if old:
            DEST.rename(backup)
        try:
            stage.rename(DEST)
        except BaseException:
            if old:
                backup.rename(DEST)
            raise


def build(out):
    verify(DEST)
    paths = [ROOT / key for key in ["SKILL.md", "NOTICE.md", "LICENSE"]]
    for base in ["assets", "references"]:
        paths += [ROOT / base / name for name in inventory(ROOT / base)]
    require([p for p in paths if p.name == "SKILL.md"] == [ROOT / "SKILL.md"], "Nested skill")
    for p in paths:
        if p.suffix == ".md":
            for href in re.findall(r"\]\(([^)]+)\)", p.read_text()):
                u = urlsplit(href)
                if not u.scheme and u.path:
                    target = (p.parent / unquote(u.path)).resolve()
                    require(target in paths or (target.is_dir() and ROOT in target.parents), f"{p}: {href}")
    out.mkdir(parents=True, exist_ok=True)
    file = out / "pointnote.zip"
    with ZipFile(file, "w") as archive:
        for path in sorted(paths):
            info = ZipInfo("pointnote/" + path.relative_to(ROOT).as_posix())
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(file) as archive:
        require(archive.testzip() is None, "Bad ZIP")
    checksum = digest(file.read_bytes())
    (out / "SHA256SUMS").write_text(checksum + "  pointnote.zip\n")
    print(checksum)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("command", choices=["sync", "verify", "build"])
    cli.add_argument("--source", default=UPSTREAM)
    cli.add_argument("--revision", default="main")
    cli.add_argument("--out", type=Path, default=ROOT / "dist")
    args = cli.parse_args()
    if args.command == "sync":
        sync(args.source, args.revision)
    elif args.command == "verify":
        verify(DEST)
    else:
        build(args.out)
