# Draws entry.png: a one-page news summary of Saturday 28 November 2026.
# Six stories, each reported that day by at least two news sources
# (Reuters, AP, AFP, BBC, CNA, SPA and the day's news roundups).
# No photos, no borrowed art: every icon is drawn here with plain PIL shapes.
# Run: python3 draw.py  ->  writes entry.png (1024x1024).
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (20, 33, 61)
GOLD = (252, 163, 17)
WHITE = (255, 255, 255)
INK = (28, 36, 48)
GREY = (107, 114, 128)
LIGHT = (244, 242, 236)

FONT_DIR = '/usr/share/fonts/truetype/dejavu/'
F_TITLE = ImageFont.truetype(FONT_DIR + 'DejaVuSans-Bold.ttf', 54)
F_SUB = ImageFont.truetype(FONT_DIR + 'DejaVuSans.ttf', 25)
F_TAG = ImageFont.truetype(FONT_DIR + 'DejaVuSans-Bold.ttf', 20)
F_HEAD = ImageFont.truetype(FONT_DIR + 'DejaVuSans-Bold.ttf', 30)
F_BODY = ImageFont.truetype(FONT_DIR + 'DejaVuSans.ttf', 23)

STORIES = [
    {
        'tag': 'EUROPE',
        'color': (30, 64, 175),
        'icon': 'drone',
        'head': 'Russia says it downed 1,246 drones in one night',
        'body': 'Moscow calls it a near-record night, with 400+ drones headed for the capital. At least 10 people were reported killed across Ukraine.',
    },
    {
        'tag': 'MIDDLE EAST',
        'color': (153, 27, 27),
        'icon': 'rocket',
        'head': 'Saudi stops Houthi missile aimed at Riyadh',
        'body': 'Air defences destroy a cruise missile overnight, the third weapon type fired at the kingdom in 72 hours. The Houthis claim hits on the airport.',
    },
    {
        'tag': 'SOUTH ASIA',
        'color': (180, 83, 9),
        'icon': 'blast',
        'head': 'Blast beside Afghan school kills 10, wounds 110',
        'body': 'Most of the victims are children. Officials blame negligence at a mining explosives depot beside the school in Kunar province.',
    },
    {
        'tag': 'EAST ASIA',
        'color': (22, 101, 52),
        'icon': 'ballot',
        'head': 'Taiwan votes: KMT holds Taipei as DPP gains',
        'body': 'The ruling DPP wins 9 of 22 cities and counties, up from 5 in 2022. Voters also decide a referendum on restarting nuclear power.',
    },
    {
        'tag': 'SOUTHEAST ASIA',
        'color': (51, 65, 85),
        'icon': 'rings',
        'head': 'Myanmar strike hits wedding, about 20 killed',
        'body': 'Rescuers count 21 dead, five of them children, and 40+ wounded in Moe Bye. Witnesses say a second bomb fell as rescuers arrived.',
    },
    {
        'tag': 'OCEANIA',
        'color': (13, 116, 128),
        'icon': 'star',
        'head': 'Victoria votes out Labor after 12 years',
        'body': 'The Coalition wins in a landslide. Jess Wilson, 36, is set to become premier — the first woman elected to the job. Ben Carroll loses his seat.',
    },
]


def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ''
    for word in words:
        trial = (cur + ' ' + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Simple pictogram inside a square of side s at (x, y)."""
    import math
    cx, cy = x + s // 2, y + s // 2
    if kind == 'drone':
        d.rectangle([cx - 16, cy - 8, cx + 16, cy + 8], fill=WHITE)
        for dx, dy in ((-26, -16), (26, -16), (-26, 16), (26, 16)):
            d.line([cx, cy, cx + dx, cy + dy], fill=WHITE, width=4)
            d.ellipse([cx + dx - 9, cy + dy - 4, cx + dx + 9, cy + dy + 4], outline=WHITE, width=3)
    elif kind == 'rocket':
        d.polygon([(cx, cy - 36), (cx + 16, cy - 4), (cx + 12, cy + 26),
                   (cx, cy + 16), (cx - 12, cy + 26), (cx - 16, cy - 4)], fill=WHITE)
        d.ellipse([cx - 7, cy - 18, cx + 7, cy - 4], fill=color)
        d.polygon([(cx - 6, cy + 30), (cx, cy + 44), (cx + 6, cy + 30)], fill=GOLD)
    elif kind == 'blast':
        pts = []
        for k in range(16):
            r = 38 if k % 2 == 0 else 16
            a = math.pi * 2 * k / 16 - math.pi / 2
            pts.append((cx + int(r * math.cos(a)), cy + int(r * math.sin(a))))
        d.polygon(pts, fill=GOLD)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=WHITE)
    elif kind == 'ballot':
        d.rectangle([cx - 30, cy - 6, cx + 30, cy + 34], outline=WHITE, width=4)
        d.line([cx - 14, cy - 6, cx + 14, cy - 6], fill=WHITE, width=4)
        d.line([cx - 16, cy - 26, cx - 4, cy - 10], fill=WHITE, width=5)
        d.line([cx - 4, cy - 10, cx + 22, cy - 34], fill=WHITE, width=5)
    elif kind == 'rings':
        d.ellipse([cx - 30, cy - 14, cx + 2, cy + 18], outline=WHITE, width=5)
        d.ellipse([cx - 2, cy - 14, cx + 30, cy + 18], outline=GOLD, width=5)
        d.polygon([(cx - 2, cy - 34), (cx + 4, cy - 24), (cx + 14, cy - 26),
                   (cx + 8, cy - 16), (cx + 12, cy - 6), (cx, cy - 12),
                   (cx - 10, cy - 6), (cx - 6, cy - 16), (cx - 12, cy - 26),
                   (cx - 2, cy - 24)], fill=WHITE)
    elif kind == 'star':
        pts = []
        for k in range(10):
            r = 36 if k % 2 == 0 else 15
            a = math.pi * 2 * k / 10 - math.pi / 2
            pts.append((cx + int(r * math.cos(a)), cy + int(r * math.sin(a))))
        d.polygon(pts, fill=GOLD)


def main():
    img = Image.new('RGB', (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # Header band.
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((28, 18), 'WORLD NEWS', font=F_TAG, fill=GOLD)
    d.text((28, 48), 'Saturday, 28 November 2026', font=F_TITLE, fill=WHITE)
    d.text((28, 112), 'Six stories from around the world', font=F_SUB, fill=(215, 220, 230))

    # Story rows.
    top, row_h = 148, 134
    for i, s in enumerate(STORIES):
        y = top + i * row_h
        if i % 2 == 1:
            d.rectangle([0, y, W, y + row_h], fill=LIGHT)
        d.rectangle([28, y + 21, 124, y + 117], fill=s['color'])
        draw_icon(d, s['icon'], 28, y + 21, 96, s['color'])
        tx = 148
        d.text((tx, y + 16), s['tag'], font=F_TAG, fill=s['color'])
        d.text((tx, y + 42), s['head'], font=F_HEAD, fill=INK)
        lines = wrap(d, s['body'], F_BODY, W - tx - 28)
        ly = y + 80
        for line in lines[:2]:
            d.text((tx, ly), line, font=F_BODY, fill=(55, 65, 81))
            ly += 28
        if i < len(STORIES) - 1:
            d.line([28, y + row_h, W - 28, y + row_h], fill=(221, 216, 204), width=2)

    # Footer.
    fy = top + 6 * row_h + 8
    d.text((28, fy), 'Sources: Reuters, AP, AFP, BBC, CNA, SPA and the day’s news roundups, 28 Nov 2026.',
           font=F_BODY, fill=GREY)
    d.text((28, fy + 30), 'Drawn summary — no photographs.',
           font=F_BODY, fill=GREY)

    img.save('entry.png', 'PNG')
    print('wrote entry.png', img.size)


if __name__ == '__main__':
    main()
