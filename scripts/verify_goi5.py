#!/usr/bin/env python3
"""Audit Gói 5 and render an evidence sheet from the Altium source libraries.

Requires altium-designer-mcp on PATH, Pillow, and OCP (cadquery-ocp).
"""
import argparse
from collections import Counter
import math
from pathlib import Path
import re
import tempfile

from PIL import Image, ImageDraw

from verify_goi4 import (
    PALETTE, altium_color, check_description, font, footprint_drawing, inspect_step, mcp, transform,
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path("/home/khuend/content_engine/library/3d/proof_altium_goi5_2026.jpg")
BEFORE = (1864, 863, 847)
PARTS = {
    "IC": (
        "ISO1050DUBR", "ADM2483BRWZ", "ADUM1201ARZ", "ISO7741DWR", "ULN2803ADWR",
        "TLP281-4", "TMC2209-LA", "DRV8833PWPR", "DRV8871DDAR", "UCC27524DR",
        "SY8089AAAC", "AP2112K-3.3TRG1", "TLV75533PDBVR", "TPS63020DSJR",
        "BQ7692003PWR", "W25Q128JVSIQ", "AT24C256C-SSHL-T", "DS3231SN", "PCF8563T", "RP2350A",
    ),
    "Module": ("HLK-PM01", "HLK-10M05"),
}
FEATURED = (
    "ISO1050DUBR", "ADM2483BRWZ", "ISO7741DWR", "TLP281-4",
    "TMC2209-LA", "DRV8833PWPR", "DRV8871DDAR", "TPS63020DSJR",
    "BQ7692003PWR", "W25Q128JVSIQ", "RP2350A", "HLK-10M05",
)
TOLERANCE = 0.000004


def package_check(footprint, library):
    name = footprint["name"]
    pattern = (
        r"Converter_ACDC_HiLink_HLK-[A-Z0-9]+_\d+(?:\.\d+)?x\d+(?:\.\d+)?mm"
        if library == "Module" else
        r"(?:Texas_|Toshiba_)?(?:SOP|SOIC|SOT|VSON|HTSSOP|TSSOP|QFN)-"
        r"\d+W?(?:-\d+|-1EP)?_\d+(?:\.\d+)?x\d+(?:\.\d+)?mm_P\d+(?:\.\d+)?mm(?:_.+)?"
    )
    if not re.fullmatch(pattern, name):
        raise ValueError(f"{name} does not match the package naming convention")
    tracks = footprint["tracks"]
    assembly = [t for t in tracks if t["layer"] == "Top Assembly"]
    silk = [t for t in tracks if t["layer"] == "Top Overlay"]
    courtyard = [t for t in tracks if t["layer"] == "Top Courtyard"]
    reference = [t for t in footprint["text"]
                 if t["layer"] == "Top Overlay" and t["text"] == ".Designator"]
    if len(courtyard) != 4 or not (assembly and silk and reference):
        raise ValueError(f"{name} lacks assembly, silkscreen, courtyard or reference")
    for track in courtyard:
        values = [track[f"{axis}{end}"] for axis in ("x", "y") for end in (1, 2)]
        if (abs(track["width"] - .05) > TOLERANCE or
                any(abs(v - round(v * 20) / 20) > TOLERANCE for v in values)):
            raise ValueError(f"{name} has a courtyard off the 0.05 mm grid")
    for axis, size in (("x", "width"), ("y", "height")):
        edge = max(t[f"{axis}{i}"] for t in courtyard for i in (1, 2))
        physical = max(abs(t[f"{axis}{i}"]) for t in assembly for i in (1, 2))
        copper = max(abs(p[axis]) + p[size] / 2 for p in footprint["pads"])
        margin = .50 if library == "Module" else .25
        if edge + TOLERANCE < max(physical, copper) + margin:
            raise ValueError(f"{name} has insufficient courtyard clearance")
    for track in silk:
        x0, x1 = sorted((track["x1"], track["x2"]))
        y0, y1 = sorted((track["y1"], track["y2"]))
        for pad in footprint["pads"]:
            x, y = pad["x"], pad["y"]
            gap_x = max(x0 - x - pad["width"]/2, x - pad["width"]/2 - x1, 0)
            gap_y = max(y0 - y - pad["height"]/2, y - pad["height"]/2 - y1, 0)
            if math.hypot(gap_x, gap_y) + TOLERANCE < .20 + track["width"]/2:
                raise ValueError(f"{name} silkscreen clearance to pad {pad['designator']} is under 0.20 mm")


def audit(root):
    components, validations, models = {}, {}, {}
    totals = [0, 0, 0]
    with tempfile.TemporaryDirectory(prefix="altium-goi5-audit-") as folder:
        temp = Path(folder)
        with mcp(root, temp) as call:
            paths = sorted((*root.glob("*.SchLib"), *root.glob("*.PcbLib")))
            counts = Counter(path.suffix for path in paths)
            if counts != {".SchLib": 19, ".PcbLib": 13}:
                raise ValueError(f"Expected 19 SchLib and 13 PcbLib files, found {counts}")
            for path in paths:
                pcb = path.suffix == ".PcbLib"
                entries = call("list_components", filepath=str(path), include_metadata=pcb)
                totals[int(pcb)] += entries["total_count"]
                if pcb:
                    totals[2] += sum(entry["has_3d_model"] for entry in entries["components"])
                if path.stem in PARTS:
                    report = call("validate_library", filepath=str(path))
                    if report["error_count"]:
                        raise ValueError(f"{path.name}: {report['issues']}")
                    validations[path.name] = report
            footprints = {}
            for library, names in PARTS.items():
                sch = root / f"{library}.SchLib"
                pcb = root / f"{library}.PcbLib"
                for name in names:
                    symbol = call("get_component", filepath=str(sch), component_name=name)["component"]
                    check_description(symbol)
                    params = {p["name"]: p["value"] for p in symbol["parameters"]}
                    if params.get("Manufacturer Part Number") != name or not params.get("Datasheet", "").startswith("https://"):
                        raise ValueError(f"{name} has an invalid manufacturer part number or datasheet")
                    links = symbol["footprints"]
                    if len(links) != 1 or links[0].get("library_path") != pcb.name or not links[0]["is_current"]:
                        raise ValueError(f"{name} has an invalid footprint link")
                    check_description(links[0])
                    footprint_name = links[0]["name"]
                    key = (library, footprint_name)
                    if key not in footprints:
                        footprint = call("get_component", filepath=str(pcb), component_name=footprint_name)["component"]
                        check_description(footprint)
                        package_check(footprint, library)
                        bodies = footprint["component_bodies"]
                        if len(bodies) != 1 or not bodies[0]["embedded"] or bodies[0]["model_type"] != 1:
                            raise ValueError(f"{footprint_name} lacks an embedded STEP body")
                        body = bodies[0]
                        destination = temp / f"{len(models):02d}.step"
                        call("extract_step_model", filepath=str(pcb), model=body["model_id"],
                             mode="auto", output_path=str(destination))
                        zmin, colors = inspect_step(destination, body, footprint)
                        if zmin < 0 or destination.read_bytes().count(b"STYLED_ITEM(") < 2:
                            raise ValueError(f"{footprint_name} has negative Zmin or missing STEP styles")
                        models[key] = (zmin, colors)
                        footprints[key] = footprint
                    footprint = footprints[key]
                    pins = Counter(p["designator"] for p in symbol["pins"])
                    pads = Counter(p["designator"] for p in footprint["pads"])
                    if pins != pads or any(count != 1 for count in pins.values()):
                        raise ValueError(f"Pin/pad mismatch on {name}")
                    components[name] = (symbol, footprint)
                    print(f"{name:22} {len(pins):3d} pins/pads · STEP Zmin {models[key][0]:.6f} mm", flush=True)
            new_names = set(components) | {name for _, name in footprints}
            for filename, report in validations.items():
                warnings = [i for i in report["issues"] or [] if i.get("component") in new_names]
                if warnings:
                    raise ValueError(f"{filename} has warnings on Gói 5 components: {warnings}")
                print(f"{filename:14} {report['error_count']} errors, {report['warning_count']} inherited warnings")
    if len(models) != 17:
        raise ValueError(f"Expected 17 STEP placements, found {len(models)}")
    return components, totals, validations, models


def draw_symbol(draw, symbol, bounds):
    body = symbol["rectangles"][0]
    x0, y0, x1, y1 = (body[key] for key in ("x1", "y1", "x2", "y2"))
    pins = symbol["pins"]
    reach = max(pin["length"] for pin in pins) + 2
    xy = transform([(x0-reach, y0-3), (x1+reach, y1+3)], bounds, False)
    draw.rectangle([xy(x0, y1), xy(x1, y0)], fill=altium_color(body["fill_color"]),
                   outline=altium_color(body["line_color"]), width=2)
    pitch_pixels = abs(xy(0, 10)[1] - xy(0, 0)[1])
    size = min(15, max(5, math.floor(pitch_pixels * .8)))
    face = font(size, mono=True)
    number_face = font(max(5, size-2), mono=True)
    for pin in pins:
        side = -1 if pin["orientation"] == "left" else 1
        start = xy(pin["x"], pin["y"])
        tip = xy(pin["x"]+side*pin["length"], pin["y"])
        draw.line([start, tip], fill="#f4a9aa", width=1)
        radius = 1.4 if size > 8 else .75
        draw.ellipse((tip[0]-radius, tip[1]-radius, tip[0]+radius, tip[1]+radius), fill="#f4a9aa")
        label = pin["name"].replace("\\", "")
        inside = start[0] - side * 4
        px = inside if side < 0 else inside-draw.textlength(label, font=face)
        draw.text((px, start[1]), label, font=face, fill="#191f2b", anchor="lm")
        marked = re.match(r"((?:.\\)+)", pin["name"])
        if marked:
            width = draw.textlength(marked[1].replace("\\", ""), font=face)
            y = start[1]-size/2
            draw.line((px, y, px+width, y), fill="#191f2b")
        draw.text(((start[0]+tip[0])/2, start[1]-1), pin["designator"], font=number_face,
                  fill=PALETTE["muted"], anchor="ms")


def render(output, components, totals, validations, models):
    image = Image.new("RGB", (2560, 1440), PALETTE["bg"])
    draw = ImageDraw.Draw(image)

    def label(x, y, value, size, color="ink", bold=False, mono=False, anchor=None):
        draw.text((x, y), value, font=font(size, bold, mono), fill=PALETTE[color], anchor=anchor)

    label(48, 32, "THƯ VIỆN ALTIUM  /  KHUE NGUYEN CREATOR", 22, "accent", True)
    label(48, 67, "Gói 5 · Cách ly, động cơ, BMS và bộ nhớ", 49, "ink", True)
    label(50, 131, "12 linh kiện tiêu biểu đọc từ SchLib và PcbLib", 23, "muted")
    for i, (title, before, after) in enumerate(zip(("Symbol", "Footprint", "Footprint có STEP"), BEFORE, totals)):
        x = 48 + i * 824
        draw.rounded_rectangle((x, 176, x+800, 251), radius=13, fill=PALETTE["surface"],
                               outline=PALETTE["border"], width=2)
        label(x+21, 196, title, 23, "muted", True)
        label(x+283, 187, f"{before:,}  →  {after:,}", 34, "ink", True)
        label(x+778, 188, f"{after-before:+d}", 32, "accent", True, anchor="ra")
    for i, name in enumerate(FEATURED):
        x, y = 48 + (i % 4) * 620, 275 + (i // 4) * 359
        symbol, footprint = components[name]
        draw.rounded_rectangle((x, y, x+602, y+338), radius=15, fill=PALETTE["surface"],
                               outline=PALETTE["border"], width=2)
        label(x+19, y+13, name, 27, "ink", True)
        label(x+579, y+19, f"{len(symbol['pins'])} chân", 16, "accent", True, anchor="ra")
        size = 15 if len(footprint["name"]) < 59 else 13
        label(x+19, y+50, footprint["name"], size, "muted", mono=True)
        draw.line((x+19, y+76, x+583, y+76), fill=PALETTE["border"], width=1)
        label(x+20, y+85, "SYMBOL", 14, "muted", True)
        label(x+361, y+85, "FOOTPRINT · TOP", 14, "muted", True)
        draw.line((x+344, y+108, x+344, y+316), fill=PALETTE["border"], width=1)
        draw_symbol(draw, symbol, (x+23, y+114, x+326, y+315))
        footprint_drawing(draw, footprint, (x+364, y+112, x+579, y+312))
    for x, key, title in ((50, "pad", "Pad"), (152, "silk", "Silkscreen"),
                         (319, "courtyard", "Courtyard"), (488, "fab", "Assembly")):
        draw.rounded_rectangle((x, 1371, x+17, 1388), radius=4, fill=PALETTE[key])
        label(x+25, 1367, title, 18, "muted")
    summary = f"{len(validations)} thư viện · 0 lỗi · 0 cảnh báo mới · {len(models)} STEP màu, Z ≥ 0"
    label(2510, 1367, summary, 20, "accent", True, anchor="ra")
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, "JPEG", quality=96, subsampling=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=ROOT)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    report = audit(args.library.resolve())
    render(args.output, *report)
    symbols, footprints, with_step = report[1]
    print(f"Toàn thư viện: {symbols} symbol, {footprints} footprint, {with_step} footprint có STEP")
    print(args.output)


if __name__ == "__main__":
    main()
