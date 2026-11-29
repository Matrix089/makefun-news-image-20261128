# News image entry (Python 3.13, standard library only).
# The image is drawn by draw.py into entry.png; this program copies it
# to the output directory. The entry image ships in this repository and
# the program only copies it, so the output is byte-identical on every
# run and needs no network.
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, 'entry.png')
out = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
os.makedirs(out, exist_ok=True)
# Copy only: no network, no writes besides the single output file.
shutil.copyfile(src, os.path.join(out, 'entry.png'))
