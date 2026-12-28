"""Exercise an unpacked PointNote without an installed Sloposkop or network."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

with tempfile.TemporaryDirectory() as d:
    work = Path(d)
    with ZipFile(sys.argv[1]) as z:
        z.extractall(work)
    pt = work / "pointnote"
    assert list(work.rglob("SKILL.md")) == [pt / "SKILL.md"]
    base = pt / "references/sloposkop"
    scripts = base / "scripts"
    assert (pt / "references/visual-review.md").is_file()
    assert "references/visual-review.md" in (pt / "SKILL.md").read_text()
    for module in ("create", "design-only", "quality-review", "review", "design-stoplist"):
        assert "(visual-review.md)" in (pt / "references" / (module + ".md")).read_text()

    def run(name, *args):
        return json.loads(subprocess.check_output(
            [sys.executable, "-IB", str(scripts / name), *args], cwd=work, timeout=30))

    rows = [json.loads(row) for row in (base / "references/cards.jsonl").read_text().splitlines()]
    codes = sorted({code for row in rows for code in row["rules"]})
    for code in codes:
        result = run("lookup.py", code, "--limit", "1")
        assert result["total"] == sum(code in row["rules"] for row in rows)
        assert code in result["cards"][0]["rules"]
    # A model of the PPTX parts inspected by compare.py; slide order differs from file order.
    for name, value in (("draft", "42%"), ("fixed", "24%")):
        with ZipFile(work / (name + ".pptx"), "w") as deck:
            deck.writestr("ppt/_rels/presentation.xml.rels",
                          '<Relationships><Relationship Id="b" Target="slides/slide2.xml"/>'
                          '<Relationship Id="a" Target="slides/slide1.xml"/></Relationships>')
            deck.writestr("ppt/presentation.xml",
                          '<presentation xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
                          '<sldId r:id="b"/><sldId r:id="a"/></presentation>')
            for i, text in enumerate(["7 days, one location", value], 1):
                deck.writestr(f"ppt/slides/slide{i}.xml", f"<sld><sp><p><t>{text}</t></p></sp></sld>")
        (work / (name + ".svg")).write_text(f'<svg><text x="5">{value}</text></svg>')
    for ext in ("svg", "pptx"):
        a, b = "draft." + ext, "fixed." + ext
        assert run("compare.py", a, a)["differences"] == []
        diff = run("compare.py", a, b)["differences"]
        assert len(diff) == 1 and "42%" in str(diff[0]["before"]) and "24%" in str(diff[0]["after"])
        if ext == "pptx":
            assert diff[0]["where"].startswith("1/")
    contrast = pt / "references/scripts/contrast.py"
    for foreground, expected in (("#000000", "pass"), ("#767676", "pass"), ("#777777", "fail")):
        result = subprocess.check_output(
            [sys.executable, "-IB", str(contrast), foreground, "#FFFFFF"], cwd=work, text=True, timeout=30
        )
        assert f"normal text (4.5:1): {expected}" in result
    bad_color = subprocess.run(
        [sys.executable, "-IB", str(contrast), "#FFFF", "#FFFFFF"], cwd=work, capture_output=True, timeout=30
    )
    assert bad_color.returncode == 2

    if (scripts / "find.py").is_file():
        result = run("find.py", "B01-O005", "--base", "observation", "--limit", "1")
        assert result["results"][0]["record"]["id"] == "B01-O005"
        image = pt / "assets/spacing.png"
        original = image.read_bytes()
        notes = work / "notes.json"
        notes.write_text(json.dumps([{
            "box": [10, 25, 30, 12], "kind": "keep", "title": "Keep the caveat",
            "why": "The limitation qualifies the conclusion.", "keep": "Source and period.",
            "test": "Read both on the same slide."
        }]))
        markup = work / "review.html"
        subprocess.run(
            [sys.executable, "-IB", str(scripts / "mark.py"), str(image), str(notes), str(markup)],
            cwd=work, timeout=30, check=True
        )
        assert image.read_bytes() == original
        assert 'href="#n1"' in markup.read_text() and 'id="n1"' in markup.read_text()
    print(f"One skill; {len(codes)} lookups; PPTX and SVG change and control passed")
