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

root = Path(__file__).resolve().parent
png(root/"intro.png", 1200, 720)
png(root/"intro-highres.png", 2400, 1440)
