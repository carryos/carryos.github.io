"""CI: makes icon.png and icon.ico. Put your own 256x256 icon.png in the repo to replace the default."""
import os

from PIL import Image, ImageDraw

if not os.path.exists("icon.png"):
    big = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.ellipse((64, 64, 960, 960), fill=(20, 60, 120, 255))
    d.ellipse((304, 304, 720, 720), outline=(255, 255, 255, 255), width=92)
    big.resize((256, 256), Image.LANCZOS).save("icon.png")

Image.open("icon.png").convert("RGBA").save("icon.ico", sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)])
