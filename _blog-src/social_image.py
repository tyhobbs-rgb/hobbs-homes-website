"""Draws the 1080x1350 Instagram/Facebook image for a blog post.
Usage, from the repo root: python3 -I _blog-src/social_image.py spec.json out.png
spec: {"label","title":[lines],"lead":[lines],"bullets":[...],"source"}
Stops with an error if any text is too wide or too long to fit."""
import json, sys
from PIL import Image, ImageDraw, ImageFont
F = "/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf"
font = lambda s: ImageFont.truetype(F, s)
s = json.load(open(sys.argv[1], encoding="utf-8"))
W, H = 1080, 1350
im = Image.new("RGB", (W, H), "#1A1A1A"); d = ImageDraw.Draw(im)
d.rectangle((0, 0, 20, H), fill="#70002E")
def put(x, y, t, size, fill="#FCFBF4"):
    if x + d.textlength(t, font=font(size)) > W - 70: sys.exit("TOO WIDE: " + t)
    d.text((x, y), t, font=font(size), fill=fill)
put(90, 100, s["label"], 40, "#C9A0AF"); y = 180
for l in s["title"]: put(90, y, l, 96); y += 114
y += 30
for l in s["lead"]: put(90, y, l, 46); y += 60
y += 35
for l in s["bullets"]:
    d.rectangle((92, y + 20, 108, y + 36), fill="#70002E"); put(140, y, l, 46); y += 70
put(90, y + 24, s["source"], 26, "#B8B4AC")
if y + 60 > 1150: sys.exit("TOO LONG: cut a line")
a = Image.open("assets/hobbs-logo-footer.png").convert("RGBA"); b = Image.open("assets/kw-logo-footer.png").convert("RGBA")
b = b.resize((290, round(b.height * 290 / b.width)))
im.paste(a, (90, 1225 - a.height // 2), a); im.paste(b, (W - 90 - b.width, 1225 - b.height // 2), b)
im.save(sys.argv[2])
