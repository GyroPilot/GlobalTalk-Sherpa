#!/usr/bin/env python3
"""holiday_icons.py: DRAFT holiday icons for netatalk servers (Tim's idea, 1 Dec 2026).

    /Volumes/RetroDev/venvs/xlname/bin/python holiday_icons.py out_sheet.png

Draws 32x32 black-and-white icons and a review sheet. NOT wired into the build: nothing here
touches src/icons.r. Once Tim approves icons, they move into mkicons.py (ICN# ids to be chosen).
Needs Pillow (the xlname venv has it).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mkicons                                   # for the current netatalk icon (unix)

B, W = 0, 255

def new():
    im = Image.new('L', (32, 32), W)
    return im, ImageDraw.Draw(im)

def dot(d, pts, v=B):
    for x, y in pts: d.point((x, y), v)

# ---------------------------------------------------------------- December: fir tree
def _fir_shape():
    """Tree silhouette as a set of pixels: three tiers that step out, a star and a trunk."""
    pts = set()
    def tier(y0, y1, h0, h1):
        for y in range(y0, y1 + 1):
            h = h0 + (h1 - h0) * (y - y0) / float(y1 - y0)
            for x in range(32):
                if abs(x - 15.5) <= h + 0.01: pts.add((x, y))
    tier(1, 10, 0.5, 6.5); tier(11, 18, 3.5, 10.5); tier(19, 26, 6.5, 13.5)
    for y in range(27, 31):
        for x in range(14, 18): pts.add((x, y))
    # no topper: Tim, 1 Dec 2026, "NO CROSS on the top of the tree"
    return pts

def fir_outline():
    im, d = new()
    s = _fir_shape()
    for x, y in s:
        if any((x + dx, y + dy) not in s for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))): d.point((x, y), B)
    dot(d, [(15, 1), (16, 1)])
    dot(d, [(15, 7), (13, 14), (18, 15), (16, 12), (10, 23), (14, 21), (19, 23), (23, 24), (16, 24)])   # ornaments
    return im

def fir_solid():
    im, d = new()
    dot(d, _fir_shape())
    for x, y in [(15, 7), (12, 14), (18, 13), (15, 16), (8, 23), (13, 21), (18, 23), (22, 22)]:
        d.rectangle((x, y, x + 1, y + 1), fill=W)                    # ornaments
    return im

# ---------------------------------------------------------------- 1 January: party hat
def party_hat():
    im, d = new()
    d.polygon([(15, 6), (16, 6), (25, 28), (6, 28)], outline=B, fill=W)
    for k in range(-20, 30, 6):                                      # stripes, clipped to the cone
        for t in range(40):
            x, y = k + t, 28 - t
            if 6 <= y <= 28:
                half = (y - 6) * 9.5 / 22
                if 15.5 - half < x < 15.5 + half: d.point((x, y), B)
    d.ellipse((13, 1, 18, 6), outline=B, fill=B)                     # pom-pom
    dot(d, [(15, 3)], W)
    d.line((5, 29, 26, 29), fill=B)                                  # brim
    dot(d, [(3, 6), (4, 12), (2, 19), (7, 3), (27, 5), (28, 13), (29, 21), (24, 9), (9, 9), (22, 2)])  # confetti
    return im

# ---------------------------------------------------------------- candle (shared)
def candle(d, x, top):
    """A candle 4 wide standing on y = top + 8, with a separate flame above a one-pixel wick."""
    d.rectangle((x - 1, top + 5, x + 2, top + 8), outline=B, fill=W)
    dot(d, [(x, top + 4)])                                           # wick
    dot(d, [(x + 1, top), (x, top + 1), (x + 1, top + 1), (x, top + 2), (x + 1, top + 2), (x + 2, top + 2)])  # flame

# ---------------------------------------------------------------- 24 January: Macintosh birthday
def mac_birthday():
    im, d = new()
    candle(d, 15, 0)
    d.rounded_rectangle((6, 9, 25, 27), radius=2, outline=B, fill=W)
    d.rectangle((8, 11, 23, 20), outline=B)
    dot(d, [(13, 14), (18, 14), (13, 17), (14, 18), (15, 18), (16, 18), (17, 18), (18, 17)])   # a smile
    d.line((17, 23, 22, 23), fill=B)                                 # floppy slot
    d.rectangle((7, 28, 24, 30), outline=B, fill=B)
    return im

# ---------------------------------------------------------------- 19 January: Lisa birthday
def lisa_birthday():
    im, d = new()
    candle(d, 15, 0)
    d.rounded_rectangle((2, 9, 29, 25), radius=2, outline=B, fill=W)
    d.rectangle((4, 11, 19, 22), outline=B)                          # screen on the left
    d.rectangle((22, 17, 27, 19), outline=B)                         # drive on the right
    d.line((22, 13, 27, 13), fill=B)
    d.rectangle((4, 26, 27, 27), outline=B, fill=B)
    d.rectangle((1, 28, 30, 30), outline=B, fill=W)                  # keyboard
    for x in range(3, 29, 2): d.point((x, 29), B)
    return im

# ---------------------------------------------------------------- March: MarchIntosh (a marching Mac)
def marchintosh():
    im, d = new()
    d.rounded_rectangle((7, 4, 20, 20), radius=2, outline=B, fill=W)
    d.rectangle((9, 6, 18, 14), outline=B)
    dot(d, [(12, 9), (15, 9), (12, 11), (13, 12), (14, 12), (15, 11)])
    d.line((14, 17, 17, 17), fill=B)
    d.line((11, 21, 8, 27), fill=B); d.line((5, 28, 8, 28), fill=B)              # back leg
    d.line((16, 21, 19, 26), fill=B); d.line((19, 27, 23, 27), fill=B)           # front leg, stepping
    d.line((21, 12, 25, 12), fill=B)                                              # arm
    d.line((25, 1, 25, 16), fill=B)                                               # flag pole
    d.polygon([(26, 1), (31, 3), (26, 6)], outline=B, fill=B)                     # pennant
    dot(d, [(2, 12), (3, 16), (1, 20)])                                           # motion marks
    d.line((2, 12, 4, 12), fill=B); d.line((1, 16, 4, 16), fill=B)
    return im

# ---------------------------------------------------------------- 14 March: Pi Day
def pi_day():
    im, d = new()
    d.ellipse((2, 2, 29, 29), outline=B, fill=W)
    d.rectangle((8, 10, 23, 11), fill=B)                             # the bar
    dot(d, [(7, 11), (7, 12), (24, 10)])
    d.rectangle((11, 12, 12, 21), fill=B)                            # left leg
    dot(d, [(10, 21), (10, 22), (9, 22), (11, 22)])
    d.rectangle((18, 12, 19, 21), fill=B)                            # right leg
    dot(d, [(19, 22), (20, 22), (21, 22), (22, 21)])
    return im

# ---------------------------------------------------------------- 1 April: the server, upside down
def april_first():
    c = mkicons.unix()
    im, d = new()
    for y in range(32):
        for x in range(32):
            if c[31 - y][x]: d.point((x, y), B)
    return im

# ---------------------------------------------------------------- 31 October: pumpkin
def pumpkin():
    im, d = new()
    d.ellipse((2, 8, 29, 29), outline=B, fill=W)
    d.arc((8, 8, 23, 29), 100, 260, fill=B); d.arc((8, 8, 23, 29), 280, 80, fill=B)    # ribs
    d.rectangle((14, 4, 16, 8), outline=B, fill=B)                   # stem
    dot(d, [(17, 4), (18, 3), (19, 3)])
    d.polygon([(8, 16), (13, 16), (11, 12)], fill=B)                 # eyes
    d.polygon([(18, 16), (23, 16), (20, 12)], fill=B)
    d.polygon([(7, 20), (10, 22), (13, 20), (16, 22), (19, 20), (22, 22), (24, 20), (21, 25), (10, 25)], fill=B)  # grin
    return im

# ---------------------------------------------------------------- Lunar New Year: lantern
def lantern():
    im, d = new()
    d.line((15, 0, 15, 3), fill=B); d.line((16, 0, 16, 3), fill=B)
    d.rectangle((11, 3, 20, 5), outline=B, fill=B)
    d.ellipse((4, 5, 27, 23), outline=B, fill=W)
    d.arc((9, 5, 22, 23), 90, 270, fill=B); d.arc((9, 5, 22, 23), 270, 90, fill=B)
    d.line((15, 6, 15, 22), fill=B)
    d.rectangle((11, 23, 20, 25), outline=B, fill=B)
    for x in (12, 15, 18): d.line((x, 26, x, 30), fill=B)
    return im

# ---------------------------------------------------------------- GlobalTalk season: globe in a party hat
def globe_hat():
    im, d = new()
    d.ellipse((5, 11, 26, 31), outline=B, fill=W)
    d.arc((11, 11, 20, 31), 90, 270, fill=B); d.arc((11, 11, 20, 31), 270, 90, fill=B)   # one meridian
    d.line((6, 21, 25, 21), fill=B)                                  # equator
    d.polygon([(9, 14), (21, 11), (19, 2)], outline=B, fill=W)       # hat, tilted, drawn over the globe
    d.line((12, 11, 20, 8), fill=B); d.line((15, 7, 19, 5), fill=B)  # two stripes
    d.ellipse((18, 0, 21, 3), outline=B, fill=B)                     # pom-pom
    dot(d, [(3, 5), (6, 2), (27, 4), (29, 9), (25, 1)])              # confetti
    return im

def current():
    c = mkicons.unix()
    im, d = new()
    for y in range(32):
        for x in range(32):
            if c[y][x]: d.point((x, y), B)
    return im


# ================================================================ draft 2 additions (1 Dec 2026)
def mac(d, x, y, w=14, h=17, face=True):
    """A small compact Mac with its top-left corner at x, y."""
    d.rounded_rectangle((x, y, x + w - 1, y + h - 1), radius=2, outline=B, fill=W)
    sx0, sy0, sx1, sy1 = x + 2, y + 2, x + w - 3, y + h - 8
    d.rectangle((sx0, sy0, sx1, sy1), outline=B)
    if face:
        cx = (sx0 + sx1) // 2
        my = sy1 - 2
        dot(d, [(cx - 1, sy0 + 2), (cx + 2, sy0 + 2), (cx - 1, my - 1), (cx, my), (cx + 1, my), (cx + 2, my - 1)])
    d.line((x + w - 7, y + h - 4, x + w - 4, y + h - 4), fill=B)

def hat(d, left, right, apex, stripes=True):
    d.polygon([left, right, apex], outline=B, fill=W)
    if stripes:
        for t in (0.35, 0.65):
            a = (left[0] + (apex[0] - left[0]) * t, left[1] + (apex[1] - left[1]) * t)
            b = (right[0] + (apex[0] - right[0]) * (t - 0.2), right[1] + (apex[1] - right[1]) * (t - 0.2))
            d.line((a[0], a[1], b[0], b[1]), fill=B)
    d.rectangle((apex[0] - 1, apex[1] - 1, apex[0] + 1, apex[1] + 1), fill=B)   # square pom-pom (a round one read as a cross)

def legs(d, x0, x1, y, stride=3, length=7):
    d.line((x0, y, x0 - stride, y + length), fill=B); d.line((x0 - stride - 3, y + length + 1, x0 - stride, y + length + 1), fill=B)
    d.line((x1, y, x1 + stride, y + length - 1), fill=B); d.line((x1 + stride, y + length, x1 + stride + 3, y + length), fill=B)

# ---- MarchIntosh choices
def march_drum():
    im, d = new()
    mac(d, 5, 2, 14, 17)
    legs(d, 9, 14, 19, 2, 8)
    d.line((18, 7, 23, 14), fill=B)                                  # strap
    d.rectangle((20, 14, 30, 21), outline=B, fill=W)                 # drum
    for x in range(21, 30, 4): d.line((x, 15, x + 2, 20), fill=B); d.line((x + 2, 20, x + 4, 15), fill=B)
    d.line((19, 10, 24, 12), fill=B); d.line((22, 8, 28, 12), fill=B)   # sticks
    dot(d, [(25, 12), (29, 12)])
    return im

FONT = {'M': ["#...#", "##.##", "#.#.#", "#...#", "#...#"], 'A': [".#.", "#.#", "###", "#.#", "#.#"],
        'R': ["##.", "#.#", "##.", "#.#", "#.#"]}
def march_calendar():
    im, d = new()
    d.rectangle((4, 4, 27, 30), outline=B, fill=W)
    d.rectangle((4, 4, 27, 11), fill=B)
    x = 9
    for ch in "MAR":
        for j, row in enumerate(FONT[ch]):
            for i, c in enumerate(row):
                if c == '#': d.point((x + i, 6 + j), W)
        x += len(FONT[ch][0]) + 1
    for rx in (9, 21): d.rectangle((rx, 1, rx + 1, 5), outline=B, fill=W)   # rings
    mac(d, 10, 14, 12, 14)
    return im

def march_parade():
    im, d = new()
    for x in (0, 11, 22):
        d.rounded_rectangle((x, 9, x + 8, 20), radius=1, outline=B, fill=W)
        d.rectangle((x + 2, 11, x + 6, 15), outline=B)
        d.point((x + 6, 18), B); d.point((x + 5, 18), B)
        d.line((x + 2, 21, x + 1, 26), fill=B); d.line((x, 27, x + 1, 27), fill=B)
        d.line((x + 6, 21, x + 7, 25), fill=B); d.line((x + 7, 26, x + 9, 26), fill=B)
    d.line((31, 1, 31, 12), fill=B); d.polygon([(30, 1), (25, 3), (30, 5)], fill=B)   # the leader's flag
    d.line((0, 30, 31, 30), fill=B)
    return im

# ---- April 1st choices
def server_pixels(d, dy=0):
    c = mkicons.unix()
    for y in range(32):
        for x in range(32):
            if c[y][x]: d.point((x, y + dy), B)

def april_jester():
    im, d = new()
    server_pixels(d, 5)
    d.polygon([(6, 11), (3, 3), (11, 8), (15, 1), (20, 8), (28, 3), (25, 11)], outline=B, fill=W)
    d.line((7, 11, 24, 11), fill=B)
    for x, y in ((3, 2), (15, 1), (28, 2)): d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=B)   # bells: plain squares
    d.line((11, 8, 13, 11), fill=B); d.line((20, 8, 18, 11), fill=B)
    return im

def april_disguise():
    im, d = new()
    d.rounded_rectangle((2, 5, 29, 27), radius=2, outline=B, fill=W)
    dot(d, [(4, 7), (27, 7), (4, 25), (27, 25)])
    d.rectangle((6, 8, 12, 9), fill=B); d.rectangle((19, 8, 25, 9), fill=B)        # eyebrows
    d.ellipse((5, 11, 13, 18), outline=B); d.ellipse((18, 11, 26, 18), outline=B)  # glasses
    d.line((13, 14, 18, 14), fill=B)
    dot(d, [(9, 14), (9, 15), (22, 14), (22, 15)])
    d.ellipse((13, 15, 18, 21), outline=B, fill=W)                                 # nose
    d.polygon([(8, 22), (15, 21), (16, 21), (23, 22), (21, 24), (16, 23), (15, 23), (10, 24)], fill=B)   # moustache
    return im

def april_jackbox():
    im, d = new()
    d.rectangle((8, 20, 23, 30), outline=B, fill=W)
    d.line((8, 20, 2, 15), fill=B); d.line((2, 15, 3, 14), fill=B)                 # open lid
    dot(d, [(15, 23), (16, 23), (17, 24), (16, 25), (15, 26), (15, 28)])           # a "?"
    for i, y in enumerate(range(12, 20, 2)):                                       # spring
        d.line((13, y, 18, y + 1), fill=B) if i % 2 == 0 else d.line((18, y, 13, y + 1), fill=B)
    d.ellipse((9, 1, 22, 12), outline=B, fill=W)                                   # head
    dot(d, [(13, 5), (18, 5), (12, 8), (13, 9), (14, 9), (15, 9), (16, 9), (17, 9), (18, 9), (19, 8)])
    return im

# ---- GlobalTalk season choices
def confetti(d, pts): dot(d, pts)

def mac_party():
    im, d = new()
    mac(d, 7, 11, 18, 18)
    d.rectangle((8, 29, 23, 30), fill=B)
    hat(d, (9, 11), (20, 11), (18, 2))
    confetti(d, [(3, 4), (5, 9), (27, 3), (29, 8), (24, 6), (2, 15), (29, 15), (10, 3)])
    return im

def lisa_party():
    im, d = new()
    d.rounded_rectangle((2, 12, 29, 25), radius=2, outline=B, fill=W)
    d.rectangle((4, 14, 19, 23), outline=B)
    d.rectangle((22, 19, 27, 21), outline=B); d.line((22, 16, 27, 16), fill=B)
    d.rectangle((4, 26, 27, 27), fill=B)
    d.rectangle((1, 28, 30, 30), outline=B, fill=W)
    for x in range(3, 29, 2): d.point((x, 29), B)
    hat(d, (6, 12), (17, 12), (14, 2))
    confetti(d, [(22, 3), (26, 7), (29, 4), (3, 5), (21, 9), (2, 9)])
    return im

def globe(d, box):
    x0, y0, x1, y1 = box
    d.ellipse(box, outline=B, fill=W)
    q = (x1 - x0) // 4
    d.arc((x0 + q, y0, x1 - q, y1), 90, 270, fill=B); d.arc((x0 + q, y0, x1 - q, y1), 270, 90, fill=B)
    d.line((x0 + 1, (y0 + y1) // 2, x1 - 1, (y0 + y1) // 2), fill=B)

def globe_hat2():
    im, d = new()
    globe(d, (4, 10, 27, 31))
    hat(d, (10, 12), (21, 12), (16, 2))
    confetti(d, [(4, 4), (7, 8), (26, 3), (28, 9), (23, 6)])
    return im

def globe_talk():
    im, d = new()
    globe(d, (1, 10, 22, 31))
    d.rounded_rectangle((14, 1, 30, 11), radius=2, outline=B, fill=W)              # speech balloon
    d.polygon([(17, 11), (21, 11), (16, 15)], outline=B, fill=W); d.line((18, 11, 20, 11), fill=W)
    for x in (18, 22, 26): d.rectangle((x, 5, x + 1, 6), fill=B)
    return im


ICONS = [
    ("Today's netatalk icon", "for comparison", current),
    ("B. Fir tree", "December - cross removed, APPROVED otherwise", fir_solid),
    ("C. Party hat", "1 January - approved", party_hat),
    ("D. Lisa's birthday", "19 January - approved", lisa_birthday),
    ("E. Macintosh's birthday", "24 January - approved", mac_birthday),
    ("G. Pi Day", "14 March - approved", pi_day),
    ("I. Pumpkin", "31 October - approved", pumpkin),
    ("J. Lantern", "Lunar New Year - approved", lantern),
    ("F1. Marching Mac, flag", "MarchIntosh (first draft)", marchintosh),
    ("F2. Marching Mac, drum", "MarchIntosh", march_drum),
    ("F3. Calendar page", "MarchIntosh", march_calendar),
    ("F4. Parade of Macs", "MarchIntosh", march_parade),
    ("H1. Server upside down", "April 1st (first draft)", april_first),
    ("H2. Jester hat", "April 1st", april_jester),
    ("H3. Disguise", "April 1st", april_disguise),
    ("H4. Jack-in-the-box", "April 1st", april_jackbox),
    ("K1. Mac in a party hat", "GlobalTalk season", mac_party),
    ("K2. Lisa in a party hat", "GlobalTalk season", lisa_party),
    ("K3. Globe, hat upright", "GlobalTalk season", globe_hat2),
    ("K4. Globe that talks", "GlobalTalk season", globe_talk),
]

def one_bit(im):
    return im.point(lambda v: 0 if v < 128 else 255)

def sheet(path):
    cols, cw, ch, top = 4, 300, 310, 70
    rows = (len(ICONS) + cols - 1) // cols
    S = Image.new('L', (cols * cw + 20, top + rows * ch + 110), W)
    d = ImageDraw.Draw(S)
    f1, f2, f3 = (ImageFont.load_default(size=s) for s in (22, 15, 13))
    d.text((20, 14), "GlobalTalk Sherpa - holiday icons for netatalk servers - DRAFT 2 for Tim, 1 Dec 2026", font=f1, fill=B)
    d.text((20, 44), "Each icon is 32 x 32, black and white. Large = 7x. Small pair = actual size and 2x.", font=f3, fill=B)
    for i, (name, when, fn) in enumerate(ICONS):
        im = one_bit(fn())
        x0, y0 = 20 + (i % cols) * cw, top + (i // cols) * ch
        big = im.resize((224, 224), Image.NEAREST)
        d.rectangle((x0 - 1, y0 - 1, x0 + 224, y0 + 224), outline=180)
        S.paste(big, (x0, y0))
        S.paste(im, (x0 + 236, y0 + 4))
        S.paste(im.resize((64, 64), Image.NEAREST), (x0 + 232, y0 + 50))
        d.text((x0, y0 + 232), name, font=f2, fill=B)
        d.text((x0, y0 + 254), when, font=f3, fill=90)
    y = top + rows * ch + 6
    d.text((20, y), "At actual size, as a row in the network diagram would show them:", font=f3, fill=B)
    for i, (name, when, fn) in enumerate(ICONS):
        S.paste(one_bit(fn()), (30 + i * 58, y + 28))
        d.text((30 + i * 58 + 8, y + 64), name.split('.')[0] if '.' in name[:3] else '-', font=f3, fill=B)
    S.save(path)

# The approved set (Tim, 1 Dec 2026), in menu order = ICN# 300, 301, ...  Keep in step with kHol* in sherpa.h.
APPROVED = [("Fir Tree", fir_solid), ("Party Hat", party_hat), ("Lisa's Birthday", lisa_birthday),
            ("Macintosh's Birthday", mac_birthday), ("Lantern", lantern), ("Parade of Macs", march_parade),
            ("Pi Day", pi_day), ("Jack-in-the-Box", april_jackbox), ("Pumpkin", pumpkin),
            ("Globe That Talks", globe_talk), ("Mac in a Party Hat", mac_party), ("Lisa in a Party Hat", lisa_party)]

def write_data(path):
    """holiday_data.py: the approved icons as plain rows, so mkicons.py (no Pillow at build time) can use them."""
    out = ['"""holiday_data.py: written by holiday_icons.py --data; edit that, not this."""', 'HOLIDAYS = [']
    for name, fn in APPROVED:
        im = one_bit(fn())
        rows = [''.join('1' if im.getpixel((x, y)) == 0 else '0' for x in range(32)) for y in range(32)]
        out.append('    (%r, [' % name)
        out += ['        "%s",' % r for r in rows]
        out.append('    ]),')
    out.append(']')
    open(path, 'w').write('\n'.join(out) + '\n')

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--data':
        write_data(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'holiday_data.py')); sys.exit(0)
    sheet(sys.argv[1] if len(sys.argv) > 1 else 'holiday_icons_draft.png')
