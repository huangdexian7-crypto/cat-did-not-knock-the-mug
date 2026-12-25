"""Cat Did Not Knock the Mug: draw entry.png (1024x1024)."""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

S = 1024
OUT = pathlib.Path("/output/entry.png")


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (S, S), (250, 238, 214))
    d = ImageDraw.Draw(img, "RGBA")
    # wall stripes and floor table
    for x in range(0, S, 128):
        d.rectangle([x, 0, x + 64, 700], fill=(244, 224, 188))
    d.rectangle([0, 700, S, S], fill=(146, 96, 58))
    d.rectangle([0, 700, S, 728], fill=(178, 124, 78))
    # coffee spill puddle, mug clearly tipped over
    d.ellipse([560, 760, 940, 860], fill=(92, 52, 28, 220))
    d.ellipse([640, 790, 980, 850], fill=(110, 64, 34, 200))
    d.polygon([(700, 700), (860, 760), (820, 850), (660, 790)],
              fill=(214, 64, 64), outline=(120, 30, 30))
    d.ellipse([820, 740, 900, 860], outline=(120, 30, 30), width=18)
    d.ellipse([655, 685, 725, 815], fill=(92, 52, 28),
              outline=(120, 30, 30), width=10)
    # cat body sitting left, paw still raised toward the mug
    d.ellipse([120, 430, 520, 820], fill=(245, 150, 60),
              outline=(160, 90, 30), width=8)
    d.ellipse([170, 210, 470, 510], fill=(250, 165, 75),
              outline=(160, 90, 30), width=8)
    d.polygon([(205, 255), (235, 120), (320, 215)], fill=(250, 165, 75),
              outline=(160, 90, 30))
    d.polygon([(435, 255), (405, 120), (320, 215)], fill=(250, 165, 75),
              outline=(160, 90, 30))
    d.polygon([(228, 232), (242, 162), (292, 212)], fill=(250, 190, 190))
    d.polygon([(412, 232), (398, 162), (348, 212)], fill=(250, 190, 190))
    # innocent wide eyes looking away from the mug
    for cx in (255, 385):
        d.ellipse([cx - 42, 315, cx + 42, 405], fill=(255, 255, 255))
        d.ellipse([cx - 38, 345, cx - 2, 390], fill=(30, 30, 30))
        d.ellipse([cx - 30, 350, cx - 16, 366], fill=(255, 255, 255))
    d.polygon([(305, 425), (335, 425), (320, 445)], fill=(220, 90, 110))
    d.arc([275, 430, 320, 475], 20, 160, fill=(120, 60, 30), width=6)
    d.arc([320, 430, 365, 475], 20, 160, fill=(120, 60, 30), width=6)
    for i, y in enumerate((410, 440, 470)):
        d.line([180, y, 285, y - 12 + i * 10], fill=(120, 80, 50), width=5)
        d.line([460, y, 355, y - 12 + i * 10], fill=(120, 80, 50), width=5)
    # stripes
    for x in (250, 320, 390):
        d.line([x, 225, x - 12, 285], fill=(200, 110, 40), width=14)
    # raised paw reaching right, the smoking gun
    d.line([470, 620, 660, 690], fill=(245, 150, 60), width=78)
    d.ellipse([625, 645, 720, 735], fill=(250, 175, 95),
              outline=(160, 90, 30), width=7)
    for dx in (-28, 0, 28):
        d.line([672 + dx, 655, 672 + dx, 690], fill=(160, 90, 30), width=6)
    # tail curling up behind
    pts = [(170 - 70 * math.sin(t / 28), 790 - t * 3) for t in range(80)]
    d.line(pts, fill=(245, 150, 60), width=52)
    # caption
    d.rounded_rectangle([92, 884, 932, 972], 28, fill=(255, 252, 244))
    d.text((512, 928), "I DID NOT KNOCK IT OVER.", font=font(52),
           fill=(70, 45, 30), anchor="mm")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT)
    print(OUT, img.size)


if __name__ == "__main__":
    main()
