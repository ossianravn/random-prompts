# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools==4.69.1", "brotli==1.2.1", "skia-pathops==0.9.2"]
# ///
"""Build a Regular TTF and WOFF2 from the flat SVG proof format in svg-to-family.md."""

import argparse
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont


EM = 1000


def outline(data, baseline, even_odd=False):
    path = pathops.Path()
    parse_path(data, path.getPen())
    if even_odd:
        path.fillType = pathops.FillType.EVEN_ODD
    path = pathops.simplify(path.transform(1, 0, 0, -1, 0, baseline), clockwise=True)
    pen = TTGlyphPen(None)
    path.draw(Cu2QuPen(pen, max_err=0.5, reverse_direction=False))
    glyph = pen.glyph()
    glyph.recalcBounds(None)
    return glyph


def read_drawings(file, baseline):
    root = ET.parse(file).getroot()
    defs = root.find("{*}defs")
    if defs is None or not len(defs):
        raise ValueError("Supply one compound path per glyph in a direct SVG defs element.")
    if any(attr in element.attrib for element in (root, defs) for attr in ("transform", "style", "fill-rule")):
        raise ValueError("Flatten inherited styles and transforms, and put fill-rule on each path.")
    fallback = outline("M60 150H540V800H60Z M130 220V730H470V220Z", 800)
    drawings = {".notdef": fallback}
    metrics = {".notdef": (600, fallback.xMin)}
    cmap = {}
    for element in defs:
        if element.tag.split("}")[-1] != "path" or set(element.attrib) - {
            "id", "data-char", "data-advance", "d", "fill-rule"
        }:
            raise ValueError("Use flat paths with data-char, data-advance, d and optional fill-rule or id.")
        char = element.get("data-char", "")
        if len(char) != 1 or ord(char) in cmap:
            raise ValueError(f"Expected one unique Unicode character, got {char!r}.")
        advance = int(element.attrib["data-advance"])
        rule = element.get("fill-rule", "nonzero")
        if not 0 <= advance <= 65535 or rule not in {"nonzero", "evenodd"}:
            raise ValueError(f"Invalid advance or fill rule for {char!r}.")
        code = ord(char)
        name = "space" if char == " " else (f"uni{code:04X}" if code <= 0xFFFF else f"u{code:X}")
        glyph = outline(element.get("d", ""), baseline, rule == "evenodd")
        if not glyph.numberOfContours and not char.isspace():
            raise ValueError(f"Empty outline for {char!r}.")
        cmap[code] = name
        drawings[name] = glyph
        metrics[name] = (advance, glyph.xMin)
    if 32 not in cmap or not any(g.numberOfContours for name, g in drawings.items() if name != ".notdef"):
        raise ValueError("Draw at least one visible character and provide a space with its own advance.")
    return cmap, drawings, metrics


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("svg", type=Path)
    cli.add_argument("--family", required=True)
    cli.add_argument("--baseline", type=int, default=800, help="SVG y at the baseline on a 1000-unit em grid")
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    if not 0 < args.baseline < EM:
        cli.error("--baseline must lie inside the 1000-unit em grid")
    stem = re.sub("[^A-Za-z0-9-]", "", args.family)
    if not stem or len(stem) > 55:
        cli.error("Use a proof family name that yields 1 to 55 ASCII letters, digits or hyphens")
    ps = stem + "-Regular"
    cmap, glyphs, metrics = read_drawings(args.svg, args.baseline)
    fb = FontBuilder(EM, isTTF=True)
    fb.setupGlyphOrder(list(glyphs))
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    ascent, descent = args.baseline, args.baseline - EM
    fb.setupHorizontalHeader(ascent=ascent, descent=descent, lineGap=0)
    fb.setupNameTable({
        "familyName": args.family, "styleName": "Regular", "fullName": args.family + " Regular",
        "psName": ps, "uniqueFontIdentifier": ps + "-0.001", "version": "Version 0.001",
    })
    fb.setupOS2(
        version=4, usWeightClass=400, fsSelection=0xC0, fsType=0,
        sTypoAscender=ascent, sTypoDescender=descent, sTypoLineGap=0,
        usWinAscent=max(ascent, max(g.yMax for g in glyphs.values())),
        usWinDescent=max(-descent, -min(g.yMin for g in glyphs.values())),
    )
    fb.setupPost()
    fb.font["head"].fontRevision = 0.001
    args.out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=args.out) as folder:
        ttf = Path(folder) / (ps + ".ttf")
        web = ttf.with_suffix(".woff2")
        fb.save(ttf)
        with TTFont(ttf, recalcTimestamp=False) as font:
            font.flavor = "woff2"
            font.save(web)
        for file in (ttf, web):
            with TTFont(file) as font:
                if font.getBestCmap() != cmap:
                    raise ValueError(f"Character map changed in {file.name}.")
        for file in (ttf, web):
            file.replace(args.out / file.name)
    print(f"Built {ps}.ttf and {ps}.woff2 with {len(cmap)} mapped characters in {args.out}.")


if __name__ == "__main__":
    main()
