import sys, glob
from PIL import Image
pre, per = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 6
fs = sorted(glob.glob('/home/claude/k3/%s-*.png' % pre)); ims = [Image.open(f) for f in fs]; w, h = ims[0].size
for k in range(0, len(ims), per):
    sel = ims[k:k + per]; s = Image.new('RGB', (w * len(sel), h), 'white')
    for i, im in enumerate(sel): s.paste(im, (i * w, 0))
    s.save('/home/claude/k3/%s_sheet%d.png' % (pre, k // per))
print(len(ims))
