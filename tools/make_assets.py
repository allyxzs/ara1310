#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark gallery, ivory-neon accents, framed pieces on a wall.
"""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
IVORY = (255, 243, 196); GOLD = (201, 169, 97)
PIECES = [("Portrait of the", "Archivist", "90.2", (58, 44, 26)),
          ("Bronze", "Cartographer", "89.0", (44, 52, 40)),
          ("Illuminated", "Tide Tables", "82.2", (52, 38, 54)),
          ("Silver Gelatin", "Street", "72.9", (36, 44, 58)),
          ("Second Harbor", "Study", "80.1", (30, 52, 56))]

def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()

def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (16, 13, 8)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(16 + int(10 * y / H), 13 + int(8 * y / H), 8 + int(4 * y / H)))
    d.ellipse([380, -360, 820, 60], fill=IVORY + (30,))  # spotlight wash
    d.rounded_rectangle([48, 34, 560, 90], 28, fill=(255, 247, 224, 16), outline=IVORY + (70,))
    d.text((72, 48), "ARA 1310 · Museum Curator", font=font(25, True), fill=(255, 247, 224))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28, fill=IVORY if i == 0 else (255, 247, 224, 20))
        d.text((x + 15, 50), lab, font=font(20, True), fill=(43, 31, 5) if i == 0 else (243, 229, 195))
    d.text((52, 112), "Gallery wall", font=font(32, True), fill=(255, 247, 224))
    # gallery wall panel
    d.rounded_rectangle([48, 168, 1152, 540], 28, fill=(255, 247, 224, 12), outline=IVORY + (55,), width=2)
    for i, (l1, l2, sc, col) in enumerate(PIECES):
        x = 84 + i * 212; y = 208 + (18 if i % 2 else 0)
        lift = int(6 * t) if i == int(t * 5) % 5 else 0
        d.polygon([(x + 86, 178), (x + 20, y - lift), (x + 152, y - lift)], fill=IVORY + (26,))  # spotlight cone
        d.rounded_rectangle([x, y - lift, x + 172, y + 252 - lift], 6, fill=GOLD, outline=IVORY if lift else (138, 109, 47), width=3 if lift else 2)
        d.rectangle([x + 12, y + 12 - lift, x + 160, y + 168 - lift], fill=col)
        d.ellipse([x + 42, y + 36 - lift, x + 130, y + 124 - lift], fill=IVORY + (200,))
        d.text((x + 18, y + 180 - lift), l1, font=font(15, True), fill=(43, 31, 5))
        d.text((x + 18, y + 200 - lift), l2, font=font(15, True), fill=(43, 31, 5))
        d.text((x + 112, y + 222 - lift), sc, font=font(17, True), fill=(107, 87, 38))
    cards = [("SELECTED", "5/5"), ("THEMES", "83.3%"), ("PERIODS", "100%"), ("EXCLUDED", "1")]
    for i, (lab, val) in enumerate(cards):
        x = 48 + i * 282
        d.rounded_rectangle([x, 572, x + 258, 704], 26, fill=(255, 247, 224, 16), outline=IVORY + (45,))
        d.text((x + 26, 592), lab, font=font(18, True), fill=IVORY)
        d.text((x + 26, 622), val, font=font(38, True), fill=(255, 255, 255))
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
