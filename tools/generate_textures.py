#!/usr/bin/env python3
"""Generate the Venom mod's custom player-suit and projectile textures.

Requires Pillow:
    python -m pip install Pillow
Run from the repository root:
    python tools/generate_textures.py

The three suit PNGs use the standard 64x64 Minecraft player-skin UV atlas.
The projectile PNGs are 64x32 model atlases consumed by ModelSymbioteProjectile.
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1] / "src/main/resources/assets/venom/textures"


def save(relative_path, image):
    destination = ROOT / relative_path
    destination.parent.mkdir(parents=True, exist_ok=True)
    image.save(destination, "PNG", optimize=True)


def make_logo():
    image = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.ellipse((4, 3, 27, 29), fill=(8, 10, 13, 255), outline=(80, 88, 98, 255))
    draw.polygon([(7, 12), (15, 9), (13, 17), (7, 20)], fill=(245, 248, 250, 255))
    draw.polygon([(25, 12), (17, 9), (19, 17), (25, 20)], fill=(245, 248, 250, 255))
    draw.polygon([(14, 20), (18, 20), (16, 25)], fill=(155, 20, 32, 255))
    return image


def skin_atlas(base, shadow, vein, eye, dark_eye=False):
    """Make a pixel-art Minecraft 64x64 player atlas for ModelPlayer."""
    image = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    # Standard 1.12 ModelPlayer UV rectangles: base and outer skin layers.
    regions = {
        "head": (0, 0, 31, 15),
        "headwear": (32, 0, 63, 15),
        "right_leg": (0, 16, 15, 31),
        "body": (16, 16, 39, 31),
        "right_arm": (40, 16, 55, 31),
        "right_legwear": (0, 32, 15, 47),
        "bodywear": (16, 32, 39, 47),
        "right_armwear": (40, 32, 55, 47),
        "left_leg": (16, 48, 31, 63),
        "left_legwear": (0, 48, 15, 63),
        "left_arm": (32, 48, 47, 63),
        "left_armwear": (48, 48, 63, 63),
    }

    # Opaque base suit surfaces; the second set creates a raised armour-like shell.
    for name, rect in regions.items():
        draw.rectangle(rect, fill=base if not name.endswith("wear") and name != "headwear" else shadow)
        x1, y1, x2, y2 = rect
        draw.line((x1, y1, x2, y1), fill=vein, width=1)
        draw.line((x1, y2, x2, y2), fill=shadow, width=1)
        for offset in range(2, max(3, x2 - x1), 5):
            x = x1 + offset
            draw.point((x, y1 + 2), fill=shadow)
            if (offset % 2) == 0:
                draw.point((x, y2 - 2), fill=vein)

    # Head: use the front-face UV area for angular, high-contrast eye patches.
    draw.polygon([(8, 9), (11, 8), (12, 11), (10, 13), (8, 12)], fill=eye)
    draw.polygon([(15, 9), (12, 8), (11, 11), (13, 13), (15, 12)], fill=eye)
    if dark_eye:
        draw.line((8, 13, 10, 12), fill=vein, width=1)
        draw.line((15, 13, 13, 12), fill=vein, width=1)
    else:
        draw.line((8, 9, 11, 8), fill=(255, 255, 255, 255), width=1)
        draw.line((12, 8, 15, 9), fill=(255, 255, 255, 255), width=1)

    # A recognisable symbiote rib/spider motif on the torso's front UV panel.
    draw.line((28, 20, 28, 29), fill=vein, width=2)
    draw.line((28, 22, 23, 24), fill=vein, width=1)
    draw.line((28, 22, 33, 24), fill=vein, width=1)
    draw.line((28, 25, 23, 28), fill=vein, width=1)
    draw.line((28, 25, 33, 28), fill=vein, width=1)
    draw.point((28, 20), fill=eye)

    # The outer chest panel is a raised plate with a bright central seam.
    draw.line((28, 34, 28, 44), fill=vein, width=2)
    draw.line((20, 37, 24, 40), fill=vein, width=1)
    draw.line((36, 37, 32, 40), fill=vein, width=1)
    draw.line((20, 43, 24, 41), fill=vein, width=1)
    draw.line((36, 43, 32, 41), fill=vein, width=1)

    # Long accents down forearms and shins, mirrored across left/right atlas zones.
    for rect_name in ("right_arm", "right_armwear", "left_arm", "left_armwear",
                      "right_leg", "right_legwear", "left_leg", "left_legwear"):
        x1, y1, x2, y2 = regions[rect_name]
        center = (x1 + x2) // 2
        draw.line((center, y1 + 3, center + 1, y2 - 3), fill=vein, width=1)
        draw.point((center - 2, y1 + 5), fill=shadow)
        draw.point((center + 2, y2 - 5), fill=shadow)

    # Fine shoulder/hip details on the outer UV shells.
    for x, y in ((42, 34), (52, 34), (3, 34), (12, 34),
                 (18, 50), (28, 50), (50, 50), (60, 50)):
        draw.line((x, y, x + 2, y + 3), fill=vein, width=1)

    return image


def projectile_atlas(kind):
    """Create a 64x32 UV atlas with glossy dark organic ridges."""
    if kind == "spike":
        base = (45, 7, 15, 255)
        shade = (18, 5, 10, 255)
        vein = (210, 35, 48, 255)
        glint = (255, 105, 112, 255)
    else:
        base = (8, 13, 18, 255)
        shade = (25, 34, 42, 255)
        vein = (45, 119, 122, 255)
        glint = (120, 195, 190, 255)

    image = Image.new("RGBA", (64, 32), base)
    draw = ImageDraw.Draw(image)
    for x in range(0, 64, 8):
        draw.rectangle((x, 0, x + 2, 31), fill=shade)
        draw.line((x + 3, 0, x + 3, 31), fill=vein, width=1)
    for y in range(3, 32, 7):
        draw.line((0, y, 63, y - 4), fill=shade, width=1)
    # Bright edges are intentionally narrow so the model reads as glossy, not neon.
    draw.line((2, 5, 61, 2), fill=glint, width=1)
    draw.line((4, 25, 60, 21), fill=vein, width=1)
    if kind == "spike":
        draw.polygon([(24, 0), (40, 0), (35, 15), (29, 15)], fill=(90, 11, 22, 255))
        draw.line((31, 0, 31, 31), fill=glint, width=1)
    else:
        draw.arc((18, 4, 48, 29), 190, 345, fill=glint, width=2)
        draw.arc((3, 1, 34, 27), 10, 160, fill=vein, width=1)
    return image


def main():
    save(Path("items/venom_logo.png"), make_logo())

    save(Path("models/symbiote_suit.png"), skin_atlas(
        base=(8, 11, 15, 255), shadow=(20, 25, 31, 255),
        vein=(78, 91, 104, 255), eye=(238, 245, 248, 255)))
    save(Path("models/carnage_suit.png"), skin_atlas(
        base=(54, 5, 14, 255), shadow=(94, 8, 22, 255),
        vein=(210, 33, 48, 255), eye=(245, 232, 224, 255)))
    save(Path("models/antivenom_suit.png"), skin_atlas(
        base=(225, 232, 235, 255), shadow=(185, 198, 205, 255),
        vein=(47, 64, 75, 255), eye=(20, 29, 36, 255), dark_eye=True))

    save(Path("entity/tendril.png"), projectile_atlas("tendril"))
    save(Path("entity/spike.png"), projectile_atlas("spike"))
    print("Generated the Venom, Carnage, and Anti-Venom player atlases plus both 3D projectile atlases.")


if __name__ == "__main__":
    main()
