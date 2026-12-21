# 프리셉터 그림의 흰 배경을 투명하게 (모서리에서 이어진 밝은 부분만)
from PIL import Image, ImageDraw
import sys
for n in sys.argv[1:]:
    im = Image.open(n).convert('RGBA'); w, h = im.size
    mask = Image.new('L', (w, h), 0); rgb = im.convert('RGB')
    for pt in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        ImageDraw.floodfill(rgb, pt, (255, 0, 255), thresh=18)
    px = rgb.load(); al = im.split()[3]; a = al.load()
    for y in range(h):
        for x in range(w):
            if px[x, y] == (255, 0, 255): a[x, y] = 0
    im.putalpha(al); im.save(n)
