#!/usr/bin/env python3
"""Audit the installed Gói 4 Altium libraries and render their proof sheet.

Requires altium-designer-mcp on PATH, Pillow, and OCP (cadquery-ocp).
Pass --library and --output to use another checkout or destination.
"""
import argparse
from collections import Counter
from contextlib import contextmanager
from functools import lru_cache
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata

from PIL import Image, ImageDraw, ImageFont
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_Reader


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path("/home/khuend/content_engine/library/3d/proof_altium_goi4_2026.jpg")
PARTS = {
    "IC": (
        "CH32V003F4P6", "CH32V003J4M6", "CH32X035G8U6", "STM32G431CBU6",
        "STM32H743VIT6", "CH224K", "IP5306", "TP5100", "MP1584EN", "TPS5430DDA",
        "INA219AIDCNR", "INA226AIDGSR", "MAX98357AETE+T", "INMP441",
        "ICM-42688-P", "VL53L0X", "AHT20", "ADS1115IDGSR", "HX711",
    ),
    "Module": ("ESP32-C6-WROOM-1-N8", "ESP32-C3-MINI-1", "ESP32-S3-MINI-1"),
    "LED": ("WS2812B-2020",),
}
FEATURED = (
    "CH32V003F4P6", "CH32X035G8U6", "ESP32-C6-WROOM-1-N8", "STM32G431CBU6",
    "CH224K", "IP5306", "TPS5430DDA", "INA226AIDGSR",
    "MAX98357AETE+T", "INMP441", "ICM-42688-P", "WS2812B-2020",
)
BEFORE = (1841, 841, 825)
PALETTE = {
    "bg": "#0b1525", "surface": "#142237", "border": "#2a3d53", "ink": "#f1f6fb",
    "muted": "#b9c9dc", "accent": "#7ce4d5", "pad": "#f4b65b", "silk": "#f4f6f9",
    "courtyard": "#73e0c5", "fab": "#839db9", "wire": "#a71e35",
}
FONTS = Path("/usr/share/fonts/truetype/dejavu")


@contextmanager
def mcp(root, temporary):
    binary = shutil.which("altium-designer-mcp")
    if not binary:
        raise RuntimeError("altium-designer-mcp must be on PATH")
    process = subprocess.Popen(
        [binary, "--allow", str(root), "--allow", str(temporary)],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
    )
    sequence = 0

    def send(message):
        process.stdin.write(json.dumps({"jsonrpc": "2.0", **message}) + "\n")
        process.stdin.flush()

    def rpc(method, params):
        nonlocal sequence
        sequence += 1
        send({"id": sequence, "method": method, "params": params})
        response = json.loads(process.stdout.readline())
        if "error" in response:
            raise RuntimeError(response["error"])
        return response["result"]

    def call(tool, **arguments):
        result = rpc("tools/call", {"name": tool, "arguments": arguments})
        if result.get("isError"):
            raise RuntimeError(result["content"])
        data = json.loads(result["content"][0]["text"])
        if data.get("status") == "error":
            raise RuntimeError(data)
        return data

    try:
        rpc("initialize", {
            "protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "verify_goi4", "version": "1"},
        })
        send({"method": "notifications/initialized"})
        yield call
    finally:
        process.stdin.close()
        process.wait(timeout=15)


def without_accents(value):
    value = unicodedata.normalize("NFD", value.replace("đ", "d").replace("Đ", "D"))
    return "".join(character for character in value if not unicodedata.combining(character))


def check_description(component):
    description = component["description"]
    match = re.fullmatch(r"(.+) — (.+) \[(.+)\]", description)
    if (len(description) > 256 or not match or
            match[2] == match[3] or without_accents(match[2]) != match[3]):
        raise ValueError(f"{component['name']} has an invalid EN/VI/ASCII description")


def inspect_step(path, body, footprint):
    colors = set(re.findall(rb"COLOUR_RGB\s*\([^,]*,\s*([^)]*)\)", path.read_bytes()))
    if len(colors) < 2:
        raise ValueError(f"{path.name} has fewer than two STEP color definitions")
    reader = STEPControl_Reader()
    if reader.ReadFile(str(path)) != IFSelect_RetDone or reader.TransferRoots() == 0:
        raise ValueError(f"Invalid STEP geometry in {path}")
    if abs(body["rotation_x"]) > 1e-6 or abs(body["rotation_y"]) > 1e-6:
        raise ValueError(f"Unexpected tilt on {path.name}")
    box = Bnd_Box()
    BRepBndLib.AddOptimal_s(reader.OneShape(), box, False, False)
    xmin, ymin, zmin, xmax, ymax, _ = box.Get()
    z_min = zmin + body["standoff_height"] + body["z_offset"]
    courtyard = [item for item in footprint["tracks"] if item["layer"] == "Top Courtyard"]
    xs = [item[f"x{end}"] for item in courtyard for end in (1, 2)]
    ys = [item[f"y{end}"] for item in courtyard for end in (1, 2)]
    if abs(body["rotation_z"]) < 1e-6:
        dx, dy = body["model_2d_x"], body["model_2d_y"]
        if not (min(xs) - 0.05 <= xmin + dx <= xmax + dx <= max(xs) + 0.05
                and min(ys) - 0.05 <= ymin + dy <= ymax + dy <= max(ys) + 0.05):
            raise ValueError(f"{path.name} is outside its footprint courtyard")
    if z_min < -0.000002:
        raise ValueError(f"{path.name} extends below seating plane ({z_min:.6f} mm)")
    return z_min, len(colors)


def audit(root):
    components, validated, inspected = {}, {}, {}
    totals = [0, 0, 0]
    with tempfile.TemporaryDirectory(prefix="altium-goi4-") as folder:
        temp = Path(folder)
        with mcp(root, temp) as call:
            library_paths = sorted((*root.glob("*.SchLib"), *root.glob("*.PcbLib")))
            counts = Counter(path.suffix for path in library_paths)
            if counts != {".SchLib": 19, ".PcbLib": 13}:
                raise ValueError(f"Expected 19 SchLib and 13 PcbLib files, found {counts}")
            for path in library_paths:
                pcb = path.suffix == ".PcbLib"
                listing = call("list_components", filepath=str(path), include_metadata=pcb)
                totals[int(pcb)] += listing["total_count"]
                if pcb:
                    totals[2] += sum(entry["has_3d_model"] for entry in listing["components"])
                if path.stem in PARTS:
                    report = call("validate_library", filepath=str(path))
                    if report["error_count"]:
                        raise ValueError(f"{path.name}: {report['issues']}")
                    validated[path.name] = report
            for library, names in PARTS.items():
                symbol_file = root / (library + ".SchLib")
                pcb_file = root / (library + ".PcbLib")
                for name in names:
                    symbol = call("get_component", filepath=str(symbol_file), component_name=name)["component"]
                    check_description(symbol)
                    links = symbol["footprints"]
                    if len(links) != 1 or links[0].get("library_path") != pcb_file.name:
                        raise ValueError(f"{name} has an invalid footprint link")
                    footprint_name = links[0]["name"]
                    footprint = call("get_component", filepath=str(pcb_file), component_name=footprint_name)["component"]
                    check_description(footprint)
                    pins = [pin["designator"] for pin in symbol["pins"]]
                    pads = Counter(pad["designator"] for pad in footprint["pads"])
                    if len(pins) != len(set(pins)) or set(pads) != set(pins):
                        raise ValueError(f"Pin/pad designator mismatch on {name}")
                    for designator, count in pads.items():
                        if count > 1:
                            pin = next(pin for pin in symbol["pins"] if pin["designator"] == designator)
                            if library != "Module" or pin["name"] != "GND":
                                raise ValueError(f"Unexpected repeated pad {name} {designator}")
                    layers = {item["layer"] for kind in ("tracks", "arcs") for item in footprint.get(kind, [])}
                    if not {"Top Overlay", "Top Courtyard", "Top Assembly"} <= layers:
                        raise ValueError(f"{footprint_name} lacks a drawing layer")
                    if library == "Module" and not any(
                        fill["layer"] == "Keep-Out Layer" and fill.get("keepout_restrictions") == 31
                        for fill in footprint.get("fills", [])
                    ):
                        raise ValueError(f"{footprint_name} lacks an antenna keepout")
                    bodies = footprint["component_bodies"]
                    if len(bodies) != 1 or not bodies[0]["embedded"] or bodies[0]["model_type"] != 1:
                        raise ValueError(f"{footprint_name} lacks one embedded STEP body")
                    body = bodies[0]
                    key = (library, body["model_id"], body["standoff_height"], body["z_offset"])
                    if key not in inspected:
                        destination = temp / f"{len(inspected):02d}.step"
                        call("extract_step_model", filepath=str(pcb_file), model=body["model_id"],
                             mode="auto", output_path=str(destination))
                        inspected[key] = inspect_step(destination, body, footprint)
                    components[name] = (symbol, footprint)
                    print(f"{name:22} {len(pins):3d} pins  {sum(pads.values()):3d} pads  "
                          f"Zmin {inspected[key][0]:.6f} mm", flush=True)
    if len(inspected) != 22:
        raise ValueError(f"Expected 22 unique STEP placements, found {len(inspected)}")
    for filename, report in validated.items():
        print(f"{filename:14} {report['error_count']} errors, {report['warning_count']} warnings")
    return components, totals, validated, inspected


@lru_cache(maxsize=128)
def font(size, bold=False, mono=False):
    family = "DejaVuSansMono" if mono else "DejaVuSans"
    return ImageFont.truetype(str(FONTS / (family + ("-Bold" if bold else "") + ".ttf")), size)


def transform(points, bounds, preserve_aspect=True):
    x0, y0, x1, y1 = bounds
    xs, ys = zip(*points)
    center_x, center_y = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    sx = (x1 - x0) / max(max(xs) - min(xs), 1e-6)
    sy = (y1 - y0) / max(max(ys) - min(ys), 1e-6)
    if preserve_aspect:
        sx = sy = min(sx, sy)
    return lambda x, y: ((x0+x1)/2 + (x-center_x)*sx, (y0+y1)/2 - (y-center_y)*sy)


def altium_color(value):
    return tuple((value >> shift) & 255 for shift in (0, 8, 16))


def symbol_drawing(draw, symbol, bounds):
    body = symbol["rectangles"][0]
    x0, y0, x1, y1 = body["x1"], body["y1"], body["x2"], body["y2"]
    points = [(x0-17,y0-4),(x1+17,y1+4)]
    xy = transform(points, bounds, False)
    draw.rectangle([xy(x0,y1),xy(x1,y0)], fill=altium_color(body["fill_color"]),
                   outline=altium_color(body["line_color"]), width=2)
    rows = max(Counter(p["orientation"] for p in symbol["pins"]).values())
    size = min(15, max(7, 279//max(rows+1, 1)))
    face = font(size, mono=True)
    for pin in symbol["pins"]:
        x, y, length = pin["x"], pin["y"], pin["length"]
        side = -1 if pin["orientation"] == "left" else 1
        start, tip = xy(x, y), xy(x+side*length,y)
        draw.line([start, tip], fill="#f4a9aa", width=1)
        draw.ellipse((tip[0]-1.5,tip[1]-1.5,tip[0]+1.5,tip[1]+1.5),fill="#f4a9aa")
        label = pin["name"].replace("\\","")
        max_width = (bounds[2]-bounds[0])/2-23
        if draw.textlength(label,font=face)>max_width:
            while draw.textlength(label+"…",font=face)>max_width:
                label = label[:-1]
            label += "…"
        inner_x = start[0]-side*4
        draw.text((inner_x,start[1]),label,font=face,fill="#191f2b",anchor="lm" if side<0 else "rm")
        if "\\" in pin["name"]:
            label_width=draw.textlength(label,font=face)
            draw.line((inner_x,start[1]-size/2,inner_x-side*label_width,start[1]-size/2),fill="#191f2b")
        draw.text(((start[0]+tip[0])/2,start[1]-2),pin["designator"],font=font(max(7,size-2),mono=True),
                  fill=PALETTE["muted"],anchor="ms")


def footprint_drawing(draw, footprint, bounds):
    tracks = footprint.get("tracks", [])
    arcs = footprint.get("arcs", [])
    pads = footprint["pads"]
    courtyard = [t for t in tracks if t["layer"]=="Top Courtyard"]
    xy = transform([(t[f"x{i}"],t[f"y{i}"]) for t in courtyard for i in (1,2)], bounds)
    scale = xy(1,0)[0]-xy(0,0)[0]
    for fill in footprint.get("fills",[]):
        if fill["layer"]=="Keep-Out Layer":
            x0,y0=xy(fill["x1"],fill["y2"])
            x1,y1=xy(fill["x2"],fill["y1"])
            draw.rectangle((x0,y0,x1,y1),fill="#272c46",outline="#867aab",width=1)
    style = {"Top Assembly": ("fab", 1), "Top Courtyard": ("courtyard", 2), "Top Overlay": ("silk", 2)}
    for layer, (color, width) in style.items():
        for t in tracks:
            if t["layer"]==layer:
                draw.line([xy(t["x1"],t["y1"]),xy(t["x2"],t["y2"])],fill=PALETTE[color],width=width)
        for arc in arcs:
            if arc["layer"]!=layer:
                continue
            start,end=arc["start_angle"],arc["end_angle"]
            if end<=start:
                end+=360
            angles=(math.radians(start+(end-start)*i/48) for i in range(49))
            points=[xy(arc["x"]+arc["radius"]*math.cos(a),arc["y"]+arc["radius"]*math.sin(a)) for a in angles]
            draw.line(points,fill=PALETTE[color],width=width)
    for p in pads:
        x,y=p["x"],p["y"]
        w,h=p["width"]/2,p["height"]/2
        angle=math.radians(p["rotation"])
        co,si=math.cos(angle),math.sin(angle)
        if p["shape"] in ("round","circle"):
            draw.ellipse([xy(x-w,y+h),xy(x+w,y-h)],fill=PALETTE["pad"])
        else:
            corners = [(-w, -h), (w, -h), (w, h), (-w, h)]
            if p["shape"] in ("rounded_rectangle", "oval"):
                fraction = p.get("corner_radius_percent", 50 if p["shape"] == "oval" else 0)
                radius = min(w, h, 2 * min(w, h) * fraction / 100)
                if radius:
                    corners = [
                        (cx + radius * math.cos(math.radians(start + step)),
                         cy + radius * math.sin(math.radians(start + step)))
                        for cx, cy, start in ((-w+radius,-h+radius,180), (w-radius,-h+radius,270),
                                              (w-radius,h-radius,0), (-w+radius,h-radius,90))
                        for step in range(0, 91, 15)
                    ]
            points = [xy(x + a*co - b*si, y + a*si + b*co) for a, b in corners]
            draw.polygon(points, fill=PALETTE["pad"])
        if p.get("hole_size"):
            radius=p["hole_size"]/2
            draw.ellipse([xy(x-radius,y+radius),xy(x+radius,y-radius)],fill=PALETTE["surface"])
        if len(pads)<=30 and 2*min(w,h)*scale>10:
            draw.text(xy(x,y),p["designator"],font=font(9,True,True),fill=PALETTE["bg"],anchor="mm")


def render(output, components, totals, validated, inspected):
    image=Image.new("RGB",(2560,1440),PALETTE["bg"])
    draw=ImageDraw.Draw(image)
    def label(x,y,value,size,color="ink",bold=False,mono=False,anchor=None):
        draw.text((x,y),value,font=font(size,bold,mono),fill=PALETTE[color],anchor=anchor)
    label(48,35,"THƯ VIỆN ALTIUM  /  KHUE NGUYEN CREATOR",22,"accent",True)
    label(48,67,"Gói 4 · Linh kiện nhúng, nguồn và cảm biến",50,"ink",True)
    label(50,129,"12 linh kiện tiêu biểu đọc trực tiếp từ SchLib và PcbLib",23,"muted")
    for i,(name,previous,current) in enumerate(zip(("Symbol","Footprint","Footprint có 3D"),BEFORE,totals)):
        x=48+i*824
        draw.rounded_rectangle((x,176,x+800,251),radius=13,fill=PALETTE["surface"],outline=PALETTE["border"],width=2)
        label(x+21,196,name,24,"muted",True)
        label(x+283,187,f"{previous:,}  →  {current:,}",34,"ink",True)
        label(x+778,188,f"{current-previous:+d}",32,"accent",True,anchor="ra")
    for i,name in enumerate(FEATURED):
        x,y=48+(i%4)*620,275+(i//4)*359
        symbol,footprint=components[name]
        draw.rounded_rectangle((x,y,x+602,y+338),radius=15,fill=PALETTE["surface"],outline=PALETTE["border"],width=2)
        label(x+19,y+13,name,27,"ink",True)
        label(x+579,y+19,f"{len(symbol['pins'])} chân",16,"accent",True,anchor="ra")
        label(x+19,y+50,footprint["name"],15,"muted",mono=True)
        draw.line((x+19,y+76,x+583,y+76),fill=PALETTE["border"],width=1)
        label(x+20,y+85,"SYMBOL",14,"muted",True)
        label(x+361,y+85,"FOOTPRINT · TOP",14,"muted",True)
        draw.line((x+344,y+108,x+344,y+316),fill=PALETTE["border"],width=1)
        symbol_drawing(draw,symbol,(x+23,y+109,x+326,y+317))
        footprint_drawing(draw,footprint,(x+364,y+112,x+579,y+312))
    for x,key,word in ((50,"pad","Pad"),(152,"silk","Silkscreen"),(319,"courtyard","Courtyard"),(488,"fab","Fab")):
        draw.rounded_rectangle((x,1371,x+17,1388),radius=4,fill=PALETTE[key])
        label(x+25,1367,word,18,"muted")
    warning_count=sum(r["warning_count"] for r in validated.values())
    label(2510,1367,f"6 thư viện · 0 lỗi · {warning_count} cảnh báo MCP · {len(inspected)} STEP màu, Z ≥ 0",20,"accent",True,anchor="ra")
    output.parent.mkdir(parents=True,exist_ok=True)
    image.save(output,"JPEG",quality=96,subsampling=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library",type=Path,default=ROOT)
    parser.add_argument("--output",type=Path,default=OUTPUT)
    args=parser.parse_args()
    report=audit(args.library.resolve())
    render(args.output,*report)
    print(f"Toàn thư viện: {report[1][0]} symbol, {report[1][1]} footprint, {report[1][2]} footprint có 3D")
    print(args.output)


if __name__=="__main__":
    main()
