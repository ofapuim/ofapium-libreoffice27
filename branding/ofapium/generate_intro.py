#!/usr/bin/env python3
"""Generate Ofapium Office splash PNGs using only the Python standard library."""
from math import hypot
from pathlib import Path
import struct
import zlib

FONT = {
    "A": ("01110","10001","10001","11111","10001","10001","10001"),
    "C": ("01111","10000","10000","10000","10000","10000","01111"),
    "E": ("11111","10000","10000","11110","10000","10000","11111"),
    "F": ("11111","10000","10000","11110","10000","10000","10000"),
    "I": ("11111","00100","00100","00100","00100","00100","11111"),
    "M": ("10001","11011","10101","10101","10001","10001","10001"),
    "O": ("01110","10001","10001","10001","10001","10001","01110"),
    "P": ("11110","10001","10001","11110","10000","10000","10000"),
    "U": ("10001","10001","10001","10001","10001","10001","01110"),
    " ": ("00000",)*7,
}

def blend(a, b, t):
    return tuple(round(x + (y-x)*t) for x, y in zip(a, b))

def png(path, width, height):
    rows = []
    cx, cy = width // 2, int(height * .39)
    radius = int(width * .135)
    scale = max(1, width // 48)
    pixels = bytearray(width * 3)
    for y in range(height):
        row = bytearray([0])
        for x in range(width):
            t = min(1.0, max(0.0, (x / width * .62 + y / height * .38)))
            bg = blend((15, 23, 42), (44, 30, 82), t)
            # A subtle radial blue-violet glow behind the mark.
            d = hypot(x-cx, y-cy) / (width*.72)
            glow = max(0.0, 1.0-d) * .22
            col = blend(bg, (59, 92, 190), glow)
            dx, dy = x-cx, y-cy
            if dx*dx + dy*dy <= radius*radius:
                q = min(1.0, max(0.0, (dx+radius)/(2*radius)*.55 + (dy+radius)/(2*radius)*.45))
                col = blend((69, 119, 246), (135, 80, 225), q)
            row.extend(col)
        # White geometric "OF" inside the round mark.
        gs = max(2, width // 48)
        gy = cy - 3*gs
        if gy <= y < gy + 7*gs:
            glyph_y = (y-gy)//gs
            for letter_index, letter in enumerate(("O", "F")):
                gx = cx - 6*gs + letter_index*6*gs
                for xx, bit in enumerate(FONT[letter][glyph_y]):
                    if bit == "1":
                        for px in range(gx+xx*gs, gx+(xx+1)*gs):
                            if 0 <= px < width:
                                at = 1 + px*3
                                row[at:at+3] = bytes((255,255,255))
        rows.append(bytes(row))
    def text_rows(label, y0, size, color):
        glyph_w = 6*size
        total = len(label)*glyph_w-size
        x0 = (width-total)//2
        for yi in range(7):
            for xi, ch in enumerate(label):
                for xx, bit in enumerate(FONT[ch][yi]):
                    if bit == "1":
                        for py in range(y0+yi*size, y0+(yi+1)*size):
                            if py >= height: continue
                            row = bytearray(rows[py])
                            for px in range(x0+(xi*glyph_w)+xx*size, x0+(xi*glyph_w)+(xx+1)*size):
                                if 0 <= px < width:
                                    at = 1+px*3
                                    row[at:at+3] = bytes(color)
                            rows[py] = bytes(row)
    text_rows("OFAPIUM", int(height*.69), max(2,width//120), (245,247,255))
    text_rows("OFFICE", int(height*.82), max(2,width//190), (177,190,224))
    raw = b"".join(rows)
    def chunk(kind, data):
        return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
    data = b"\x89PNG\r\n\x1a\n"
    data += chunk(b"IHDR",struct.pack(">IIBBBBB",width,height,8,2,0,0,0))
    data += chunk(b"IDAT",zlib.compress(raw,9))
    data += chunk(b"IEND",b"")
    Path(path).write_bytes(data)

def icon_png(path, size):
    rows = []
    radius = size * .23
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            edge_x = max(0, radius-x, x-(size-1-radius))
            edge_y = max(0, radius-y, y-(size-1-radius))
            inside = edge_x*edge_x + edge_y*edge_y <= radius*radius
            t = (x+y)/(2*max(1,size-1))
            col = blend((69,119,246),(135,80,225),t) if inside else (0,0,0)
            row.extend((*col,255) if inside else (0,0,0,0))
        rows.append(row)
    gs = max(1, size//16)
    for letter_index, letter in enumerate(("O","F")):
        gx = (size-12*gs)//2 + letter_index*6*gs
        gy = (size-7*gs)//2
        for yy,line in enumerate(FONT[letter]):
            for xx,bit in enumerate(line):
                if bit == "1":
                    for py in range(gy+yy*gs, min(size,gy+(yy+1)*gs)):
                        row = rows[py]
                        for px in range(gx+xx*gs, min(size,gx+(xx+1)*gs)):
                            if 0 <= px < size:
                                at=1+px*4
                                row[at:at+4]=bytes((255,255,255,255))
    raw=b"".join(bytes(r) for r in rows)
    def chunk(kind,data):
        return struct.pack(">I",len(data))+kind+data+struct.pack(">I",zlib.crc32(kind+data)&0xffffffff)
    data=b"\x89PNG\r\n\x1a\n"
    data+=chunk(b"IHDR",struct.pack(">IIBBBBB",size,size,8,6,0,0,0))
    data+=chunk(b"IDAT",zlib.compress(raw,9))
    data+=chunk(b"IEND",b"")
    Path(path).write_bytes(data)

root = Path(__file__).resolve().parent
repo_root = root.parents[1]
png(root/"intro.png", 1200, 720)
png(root/"intro-highres.png", 2400, 1440)
for theme in ("colibre", "colibre_dark"):
    for name, size in (("mainapp_16.png",16),("mainapp_16_8.png",16),
                       ("mainapp_32.png",32),("mainapp_32_8.png",32),
                       ("mainapp_48_8.png",48)):
        icon_png(repo_root/"icon-themes"/theme/"res"/name,size)
for theme in ("colibre_svg", "colibre_dark_svg"):
    for name in ("mainapp_16.svg","mainapp_16_8.svg","mainapp_32.svg",
                 "mainapp_32_8.svg","mainapp_48_8.svg"):
        size = int(name.split("_")[1].split(".")[0])
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="' + str(size) +
               '" height="' + str(size) + '" viewBox="0 0 64 64">'
               '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
               '<stop stop-color="#4776F5"/><stop offset="1" stop-color="#8655E8"/>'
               '</linearGradient></defs><rect width="64" height="64" rx="17" fill="url(#g)"/>'
               '<text x="32" y="45" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" '
               'font-size="39" font-weight="700" letter-spacing="-5" fill="#fff">of</text></svg>')
        (repo_root/"icon-themes"/theme/"res"/name).write_text(svg,encoding="utf-8")
# macOS application icon catalog (all required App Store sizes).
mac_icons = repo_root/"sysui/desktop/icons/macos/Assets.xcassets/AppIcon.appiconset"
for filename, size in (
    ("icon_16x16.png",16),("icon_16x16@2x.png",32),
    ("icon_32x32.png",32),("icon_32x32@2x.png",64),
    ("icon_128x128.png",128),("icon_128x128@2x.png",256),
    ("icon_256x256.png",256),("icon_256x256@2x.png",512),
    ("icon_512x512.png",512),("icon_512x512@2x.png",1024),
):
    icon_png(mac_icons/filename,size)

# Windows ICOs: one PNG-compressed 256px image per application icon.
tmp = root/"ofapium-icon-temp.png"
icon_png(tmp,256)
png_data = tmp.read_bytes()
tmp.unlink()
ico = (struct.pack("<HHH",0,1,1) +
       struct.pack("<BBBBHHII",0,0,0,0,1,32,len(png_data),22) +
       png_data)
win_icons = repo_root/"sysui/desktop/icons"
for filename in ("soffice.ico","writer_app.ico","calc_app.ico","impress_app.ico",
                 "draw_app.ico","base_app.ico","math_app.ico"):
    (win_icons/filename).write_bytes(ico)
# Linux desktop launchers and application menu icons.
linux_icon_sets = (
    ("16x16",16),("24x24",24),("32x32",32),("48x48",48),
    ("64x64",64),("128x128",128),("256x256",256),
    ("512x512",512),("512x512@2",1024),
)
linux_app_names = ("base","calc","chart","draw","impress","main","math","startcenter","writer")
for folder, size in linux_icon_sets:
    app_dir = repo_root/"sysui/desktop/icons/hicolor"/folder/"apps"
    if not app_dir.exists():
        continue
    for app in linux_app_names:
        png_path = app_dir/(app+".png")
        if png_path.exists():
            icon_png(png_path,size)
        svg_path = app_dir/(app+".svg")
        if svg_path.exists():
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="' + str(size) +
                   '" height="' + str(size) + '" viewBox="0 0 64 64">'
                   '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
                   '<stop stop-color="#4776F5"/><stop offset="1" stop-color="#8655E8"/>'
                   '</linearGradient></defs><rect width="64" height="64" rx="17" fill="url(#g)"/>'
                   '<text x="32" y="45" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" '
                   'font-size="39" font-weight="700" letter-spacing="-5" fill="#fff">of</text></svg>')
            svg_path.write_text(svg,encoding="utf-8")
