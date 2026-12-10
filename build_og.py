from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (13, 10, 26)
VIOLET = (124, 58, 237)
VIOLET_LIGHT = (167, 139, 250)
GOLD = (251, 191, 36)
WHITE = (255, 255, 255)
MUTED = (157, 148, 199)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

# soft violet blobs
d.ellipse([760, -160, 1240, 320], fill=(124, 58, 237, 60))
d.ellipse([-140, 380, 320, 780], fill=(124, 58, 237, 45))
d.ellipse([880, 420, 1180, 720], fill=(251, 191, 36, 22))

def font(name, size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/" + name, size)

f_title = font("DejaVuSans-Bold.ttf", 118)
f_sub = font("DejaVuSans-Bold.ttf", 46)
f_tag = font("DejaVuSans.ttf", 34)

# camera viewfinder frame on the right
x0, y0, x1, y1 = 830, 120, 1120, 400
d.rectangle([x0, y0, x1, y1], outline=VIOLET_LIGHT, width=6)
c = 42
for (cx, cy, dx, dy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
    d.line([(cx, cy + dy * c), (cx, cy), (cx + dx * c, cy)], fill=GOLD, width=8)
# lens circle inside the frame
d.ellipse([925, 215, 1025, 315], outline=VIOLET_LIGHT, width=6)
d.ellipse([960, 250, 990, 280], fill=GOLD)
d.text((975, 340), "REC", font=font("DejaVuSans-Bold.ttf", 28), fill=(239, 68, 68))

# title
d.text((70, 130), "PROVE IT!", font=f_title, fill=WHITE)
d.text((72, 268), "Built for poidh bounty #1584", font=f_sub, fill=GOLD)
d.text((72, 350), "Your camera is the controller.", font=f_tag, fill=MUTED)
d.text((72, 398), "Pics or it didn't happen.", font=f_tag, fill=MUTED)

# bottom bar
d.rectangle([0, 590, W, H], fill=(26, 19, 51))
d.text((72, 600), "5 challenges. 10 seconds each. 3 lives.", font=font("DejaVuSans-Bold.ttf", 28), fill=VIOLET_LIGHT)

img.save("/home/hatch/workspace/poidh-1584-prove-it/og-image.png")
print("saved og-image.png", img.size)
