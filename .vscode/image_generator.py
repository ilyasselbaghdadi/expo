from PIL import Image
from random import randint
# 2x2 pixel image (4 total)
img = Image.new("RGB", (32, 64))
pixels = img.load()
for x in range(32):
    for y in range(64):
        pixels[x,y] = tuple([randint(0,256) for _ in range(3)])

img.save("HELP.bmp")
print("Saved as HELP.bmp")