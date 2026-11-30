import os
import struct
import zlib
import math

W = 1024
H = 1024

buf = bytearray(W * H * 3)

def set_px(x, y, r, g, b):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = r
        buf[i + 1] = g
        buf[i + 2] = b

def blend_px(x, y, r, g, b, a):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = int(buf[i] * (1 - a) + r * a)
        buf[i + 1] = int(buf[i + 1] * (1 - a) + g * a)
        buf[i + 2] = int(buf[i + 2] * (1 - a) + b * a)

def fill_circle(cx, cy, rad, r, g, b):
    x0 = int(cx - rad)
    x1 = int(cx + rad)
    y0 = int(cy - rad)
    y1 = int(cy + rad)
    r2 = rad * rad
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            dx = x - cx
            dy = y - cy
            if dx * dx + dy * dy <= r2:
                set_px(x, y, r, g, b)

def fill_ellipse(cx, cy, rx, ry, r, g, b, alpha=1.0):
    x0 = int(cx - rx)
    x1 = int(cx + rx)
    y0 = int(cy - ry)
    y1 = int(cy + ry)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            dx = (x - cx) / rx
            dy = (y - cy) / ry
            if dx * dx + dy * dy <= 1.0:
                if alpha >= 1.0:
                    set_px(x, y, r, g, b)
                else:
                    blend_px(x, y, r, g, b, alpha)

def fill_triangle(x1, y1, x2, y2, x3, y3, r, g, b):
    minx = int(min(x1, x2, x3))
    maxx = int(max(x1, x2, x3))
    miny = int(min(y1, y2, y3))
    maxy = int(max(y1, y2, y3))
    denom = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
    if denom == 0:
        return
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            a = ((y2 - y3) * (x - x3) + (x3 - x2) * (y - y3)) / denom
            bb = ((y3 - y1) * (x - x3) + (x1 - x3) * (y - y3)) / denom
            c = 1 - a - bb
            if a >= 0 and bb >= 0 and c >= 0:
                set_px(x, y, r, g, b)

def thick_line(x1, y1, x2, y2, thick, r, g, b):
    dist = math.hypot(x2 - x1, y2 - y1)
    steps = int(dist) + 1
    if steps < 1:
        steps = 1
    for s in range(steps + 1):
        t = s / steps
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t
        fill_circle(x, y, thick / 2, r, g, b)

def heart(cx, cy, size, r, g, b):
    # two circles + triangle
    fill_circle(cx - size * 0.35, cy - size * 0.15, size * 0.38, r, g, b)
    fill_circle(cx + size * 0.35, cy - size * 0.15, size * 0.38, r, g, b)
    fill_triangle(cx - size * 0.68, cy - size * 0.05, cx + size * 0.68, cy - size * 0.05, cx, cy + size * 0.75, r, g, b)

def star(cx, cy, size, r, g, b):
    for y in range(int(cy - size), int(cy + size) + 1):
        for x in range(int(cx - size), int(cx + size) + 1):
            dx = abs(x - cx)
            dy = abs(y - cy)
            if dx + dy < size * 0.45 or (dx < size * 0.18 and dy < size) or (dy < size * 0.18 and dx < size):
                set_px(x, y, r, g, b)

# Background: warm vertical gradient
for y in range(H):
    t = y / H
    # top: peachy cream #FFE8D6 -> bottom: soft pink #FFD6E8
    r = int(255 * (1 - t) + 255 * t)
    g = int(232 * (1 - t) + 214 * t)
    b = int(214 * (1 - t) + 232 * t)
    for x in range(W):
        set_px(x, y, r, g, b)

# Soft glow behind head
fill_ellipse(512, 520, 380, 340, 255, 244, 224, alpha=0.55)

# Decorative hearts and stars
heart(140, 160, 46, 255, 150, 170)
heart(880, 190, 38, 255, 170, 190)
heart(850, 760, 32, 255, 150, 170)
heart(150, 800, 28, 255, 185, 200)
star(210, 340, 26, 255, 210, 110)
star(830, 400, 22, 255, 210, 110)
star(180, 620, 18, 255, 225, 140)
star(880, 620, 20, 255, 225, 140)

# Ears (behind face)
# Left ear
fill_triangle(270, 360, 330, 150, 470, 280, 255, 243, 214)
fill_triangle(300, 330, 335, 195, 430, 280, 255, 182, 193)
# Right ear
fill_triangle(754, 360, 694, 150, 554, 280, 255, 243, 214)
fill_triangle(724, 330, 689, 195, 594, 280, 255, 182, 193)

# Face: big round cream
fill_ellipse(512, 560, 330, 290, 255, 243, 214)
# Slight chin highlight
fill_ellipse(512, 660, 200, 130, 255, 250, 235, alpha=0.7)

# Forehead stripes (ginger hints)
fill_ellipse(462, 330, 16, 34, 244, 184, 120, alpha=0.85)
fill_ellipse(512, 318, 16, 38, 244, 184, 120, alpha=0.85)
fill_ellipse(562, 330, 16, 34, 244, 184, 120, alpha=0.85)

# Blush cheeks
fill_ellipse(300, 640, 68, 38, 255, 160, 180, alpha=0.75)
fill_ellipse(724, 640, 68, 38, 255, 160, 180, alpha=0.75)

# Eyes: big glossy dark
# Left eye
fill_ellipse(382, 545, 58, 74, 62, 42, 38)
fill_ellipse(382, 545, 58, 74, 62, 42, 38)
fill_circle(402, 515, 20, 255, 255, 255)
fill_circle(365, 565, 10, 255, 255, 255)
# Right eye
fill_ellipse(642, 545, 58, 74, 62, 42, 38)
fill_circle(662, 515, 20, 255, 255, 255)
fill_circle(625, 565, 10, 255, 255, 255)

# Eyelash flicks
thick_line(322, 500, 300, 478, 7, 62, 42, 38)
thick_line(702, 500, 724, 478, 7, 62, 42, 38)

# Nose: small pink triangle/heart-ish
fill_triangle(488, 628, 536, 628, 512, 652, 255, 120, 150)
fill_circle(512, 628, 13, 255, 120, 150)

# Mouth: w shape via two arcs approximated by thick lines
thick_line(512, 652, 512, 668, 5, 120, 70, 60)
thick_line(512, 668, 484, 682, 5, 120, 70, 60)
thick_line(484, 682, 462, 668, 5, 120, 70, 60)
thick_line(512, 668, 540, 682, 5, 120, 70, 60)
thick_line(540, 682, 562, 668, 5, 120, 70, 60)

# Whiskers
thick_line(330, 630, 180, 610, 4, 190, 160, 140)
thick_line(330, 650, 175, 650, 4, 190, 160, 140)
thick_line(330, 670, 185, 692, 4, 190, 160, 140)
thick_line(694, 630, 844, 610, 4, 190, 160, 140)
thick_line(694, 650, 849, 650, 4, 190, 160, 140)
thick_line(694, 670, 839, 692, 4, 190, 160, 140)

# Blue yarn ball beside face (bottom right)
fill_circle(815, 825, 78, 110, 170, 255)
# yarn wraps
for off in (-45, -20, 5, 30):
    thick_line(750, 825 + off, 880, 805 + off, 5, 80, 140, 230)
    thick_line(765, 770 + off // 2, 865, 880 + off // 2, 4, 80, 140, 230)
fill_circle(790, 795, 14, 200, 225, 255)
# loose yarn strand
thick_line(750, 880, 660, 920, 5, 110, 170, 255)
thick_line(660, 920, 600, 905, 5, 110, 170, 255)

# Tiny bow on right ear for extra cuteness
fill_triangle(700, 210, 760, 180, 760, 240, 255, 120, 160)
fill_triangle(700, 210, 640, 180, 640, 240, 255, 120, 160)
fill_circle(700, 210, 16, 240, 90, 135)

# Small paw peeking bottom left
fill_ellipse(240, 880, 70, 46, 255, 243, 214)
fill_circle(205, 855, 16, 255, 182, 193)
fill_circle(240, 845, 16, 255, 182, 193)
fill_circle(275, 855, 16, 255, 182, 193)

def chunk(ctype, data):
    c = struct.pack(">I", len(data)) + ctype + data
    crc = zlib.crc32(ctype + data) & 0xffffffff
    return c + struct.pack(">I", crc)

def encode_png(width, height, rgb):
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    raw = bytearray()
    stride = width * 3
    for y in range(height):
        raw.append(0)
        raw.extend(rgb[y * stride:(y + 1) * stride])
    idat = zlib.compress(bytes(raw), 9)
    return sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")

png = encode_png(W, H, bytes(buf))
os.makedirs("/output", exist_ok=True)
with open("/output/entry.png", "wb") as f:
    f.write(png)
print(len(png))
