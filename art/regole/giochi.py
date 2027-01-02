# giochi.py: the sheet of the large cards of the menu (flights and table games), 2 x 3 cells of 576 x 384. python giochi.py <folder with the pictures <game>.webp|png> <out.webp>
import os, sys
from PIL import Image
D, O = sys.argv[1].rstrip('/') + '/', sys.argv[2]; GIOCHI = [30, 89, 204, 205, 206]; W, H = 576, 384; S = Image.new('RGB', (W * 2, H * 3), (44, 27, 69))
for i, n in enumerate(GIOCHI):
    f = next(D + str(n) + e for e in ('.webp', '.png') if os.path.exists(D + str(n) + e)); S.paste(Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS), (i % 2 * W, i // 2 * H))
S.save(O, quality=80, method=6); print(S.size, os.path.getsize(O))
