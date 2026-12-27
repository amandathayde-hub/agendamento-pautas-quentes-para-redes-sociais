"""Folha de contato por edição: sheet_CCTxxx.png (5 por linha, 270x338, como sheet_CCT002.png)
e aprovacao/CCTxxx_contato.jpg (4 por linha, 540x675, como CCT013-016_contato.jpg).
Uso: python3 folha_contato.py 017 018 ..."""
import sys, pathlib
from PIL import Image
AQUI = pathlib.Path(__file__).parent
def folha(pngs, cols, w, h):
    rows = -(-len(pngs) // cols); S = Image.new('RGB', (cols * w, rows * h), 'white')
    for i, p in enumerate(pngs):
        S.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), ((i % cols) * w, (i // cols) * h))
    return S
for e in sys.argv[1:]:
    pngs = sorted((AQUI / f'out_CCT{e}').glob(f'CCT{e}_*.png'))
    folha(pngs, 5, 270, 338).save(AQUI / f'sheet_CCT{e}.png')
    folha(pngs, 4, 540, 675).save(AQUI / 'aprovacao' / f'CCT{e}_contato.jpg', quality=88)
    print(e, len(pngs))
