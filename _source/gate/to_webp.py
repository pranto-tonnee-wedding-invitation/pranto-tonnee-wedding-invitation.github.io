"""Convert rendered PNGs to WebP in assets/images."""
from pathlib import Path
from PIL import Image
here = Path(__file__).parent
dest = here.parent.parent / 'assets' / 'images'
for name, q in [('palace', 82), ('door-l', 88), ('door-r', 88)]:
    im = Image.open(here / f'{name}.png')
    im.save(dest / f'{name}.webp', quality=q, method=6)
    print(name, im.size, (dest / f'{name}.webp').stat().st_size // 1024, 'KB')
