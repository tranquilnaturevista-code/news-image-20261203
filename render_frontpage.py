"""Draw the front page of 3 December 2026 as a single 1024x1024 image.

No network, no randomness, no timestamps: the same run always paints
the same pixels, so two runs produce byte-identical PNG files.
Run it with:  python3 render_frontpage.py
It writes entry.png next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 230)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
RED = (176, 42, 48)
GOLD = (201, 151, 31)
GOLD_LIGHT = (232, 184, 75)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
RULE = (180, 172, 150)
AQUA = (64, 170, 178)
GREEN = (46, 110, 60)
TEAL = (20, 90, 100)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def load_font(path, size):
    """Load one DejaVu face at the given point size."""
    return ImageFont.truetype(path, size)


def wrap_text(text, font, max_width):
    """Greedy word wrap: pack words into lines that fit max_width."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if font.getlength(trial) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, text, font, max_width, fill, leading=6):
    """Draw wrapped paragraph text; return the y just below the last line."""
    for line in wrap_text(text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + leading
    return y


def kicker(draw, x, y, text, color):
    """Small coloured section label in bold sans."""
    font = load_font(SANS_BOLD, 19)
    draw.text((x, y), text, font=font, fill=color)
    return y + 19 + 8


def headline(draw, x, y, text, size, max_width, fill=INK):
    """Serif-bold headline, wrapped; return the y below it."""
    font = load_font(SERIF_BOLD, size)
    for line in wrap_text(text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += size + 6
    return y


def card(draw, x, y, w, h, accent):
    """White rounded card with a thin rule and a 6px accent bar at left."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=CARD, outline=RULE, width=2)
    draw.rectangle([x, y + 10, x + 6, y + h - 10], fill=accent)


def draw_masthead(draw):
    """Navy masthead with gold rule, title and date line."""
    draw.rectangle([0, 0, W, 148], fill=NAVY)
    draw.rectangle([0, 148, W, 152], fill=GOLD)
    title = load_font(SERIF_BOLD, 60)
    text = "THE WORLD IN ONE DAY"
    tw = title.getlength(text)
    draw.text(((W - tw) / 2, 18), text, font=title, fill=(255, 255, 255))
    date_font = load_font(SANS_BOLD, 30)
    date = "THURSDAY, 3 DECEMBER 2026"
    dw = date_font.getlength(date)
    draw.text(((W - dw) / 2, 96), date, font=date_font, fill=GOLD_LIGHT)


def draw_buffett_art(draw):
    """Rising gold bars, a green climbing arrow and two gold coins."""
    base = 424
    heights = [44, 66, 88, 108, 128, 148]
    x = 648
    for height in heights:
        draw.rectangle([x, base - height, x + 26, base], fill=GOLD)
        draw.rectangle([x, base - height, x + 26, base - height + 5],
                       fill=GOLD_LIGHT)
        x += 34
    # Green arrow climbing over the bars, left to right.
    draw.line([(640, 398), (700, 340), (760, 300), (830, 238)],
              fill=GREEN, width=7)
    draw.polygon([(830, 238), (806, 238), (830, 214)], fill=GREEN)
    draw.polygon([(830, 238), (830, 262), (806, 238)], fill=GREEN)
    # Two gold coins resting at the bottom, with a dollar sign.
    for cx in (676, 716):
        draw.ellipse([cx, 428, cx + 24, 452], fill=GOLD,
                     outline=(150, 110, 20), width=2)
        draw.ellipse([cx + 5, 433, cx + 19, 447], outline=(150, 110, 20),
                     width=1)
    dollar = load_font(SANS_BOLD, 18)
    draw.text((752, 428), "$", font=dollar, fill=GREEN)
    # Navy badge with Buffett's age at death.
    draw.ellipse([884, 186, 964, 266], fill=NAVY, outline=CARD, width=3)
    age = load_font(SANS_BOLD, 30)
    draw.text((912, 214), "96", font=age, fill=(255, 255, 255))
    dates = load_font(SANS_BOLD, 22)
    draw.text((700, 330), "1930 \u2013 2026  \u2022  OMAHA",
              font=dates, fill=GREY)


def draw_lead_story(draw):
    """Top card: Buffett's death at 96, the day's lead story."""
    card(draw, 24, 168, 976, 280, GOLD)
    y = kicker(draw, 48, 186, "BUSINESS  \u2022  OBITUARY", GOLD)
    y = headline(draw, 48, y, "BUFFETT DIES AT 96", 42, 600)
    body = load_font(SANS, 20)
    para(draw, 48, y + 6,
         "Warren Buffett, the world's best-known investor, died peacefully "
         "on Tuesday, aged 96. Berkshire Hathaway \u2014 the struggling "
         "textile mill he turned into a $1.2 trillion empire \u2014 mourned "
         "its soul, and successor Greg Abel hailed \"the greatest investor "
         "of all time\".",
         body, 600, INK)
    draw_buffett_art(draw)


def draw_train_art(draw):
    """Green armoured train on rails, with a small Chinese flag."""
    # Rails.
    draw.line([(384, 636), (492, 636)], fill=GREY, width=3)
    draw.line([(384, 646), (492, 646)], fill=GREY, width=3)
    for sx in range(388, 492, 16):
        draw.line([(sx, 632), (sx, 650)], fill=GREY, width=2)
    # Locomotive and carriage in dark green.
    draw.rectangle([388, 566, 452, 632], fill=GREEN)
    draw.rectangle([452, 578, 492, 632], fill=(30, 80, 44))
    draw.rectangle([396, 574, 420, 596], fill=(200, 220, 230))
    draw.rectangle([428, 574, 444, 596], fill=(200, 220, 230))
    draw.rectangle([460, 586, 484, 604], fill=(200, 220, 230))
    # Wheels.
    for wx in (404, 432, 466):
        draw.ellipse([wx, 626, wx + 16, 642], fill=INK)
    # Small flag of China on a pole above the train.
    draw.line([(470, 540), (470, 566)], fill=INK, width=2)
    draw.rectangle([470, 540, 494, 556], fill=RED)
    draw.ellipse([475, 544, 480, 549], fill=(255, 220, 0))
    draw.ellipse([484, 543, 487, 546], fill=(255, 220, 0))
    draw.ellipse([484, 549, 487, 552], fill=(255, 220, 0))


def draw_embassy_art(draw):
    """Classical navy embassy with a red crack, a small drone above."""
    # Main building with columns and a triangular pediment.
    draw.rectangle([884, 596, 988, 668], fill=NAVY)
    draw.polygon([(884, 596), (988, 596), (936, 566)], fill=NAVY)
    draw.ellipse([928, 578, 944, 594], fill=GOLD_LIGHT)
    for cx in (896, 920, 944, 968):
        draw.rectangle([cx, 606, cx + 8, 668], fill=(140, 160, 200))
    draw.rectangle([884, 668, 988, 676], fill=(140, 160, 200))
    # Red crack running down the facade.
    draw.line([(950, 600), (942, 622), (954, 640), (946, 662)],
              fill=RED, width=4)
    # Small drone hovering above the roof.
    draw.ellipse([928, 524, 944, 536], fill=INK)
    draw.line([(916, 522), (956, 522)], fill=INK, width=3)
    draw.line([(922, 540), (950, 540)], fill=GREY, width=2)


def draw_middle_row(draw):
    """Two cards: Kim meets Xi in Beijing; strikes on Kyiv."""
    card(draw, 24, 460, 478, 232, RED)
    y = kicker(draw, 48, 478, "CHINA  \u2022  NORTH KOREA", RED)
    y = headline(draw, 48, y, "KIM MEETS XI IN BEIJING", 26, 430)
    body = load_font(SANS, 17)
    para(draw, 48, y + 4,
         "Kim Jong Un holds summit talks with Xi Jinping in Beijing on a "
         "state visit, pledging closer economic and diplomatic ties between "
         "China and North Korea.",
         body, 320, INK)
    draw_train_art(draw)

    card(draw, 522, 460, 478, 232, NAVY)
    y = kicker(draw, 546, 478, "UKRAINE  \u2022  WAR", NAVY)
    y = headline(draw, 546, y, "KYIV: 24 KILLED, EMBASSY HIT", 26, 430)
    para(draw, 546, y + 4,
         "Russian strikes on Wednesday killed at least 24 people across "
         "Ukraine, 10 of them in Kyiv. A drone came down beside the German "
         "embassy; no staff were hurt.",
         body, 320, INK)
    draw_embassy_art(draw)


def draw_bottom_row(draw):
    """Three smaller cards: UN report, capsized boat, Pantone colour."""
    stories = [
        (24, NAVY, "UNITED NATIONS", "UN: WAR CRIMES IN LEBANON",
         "A UN report on Tuesday found reasonable grounds that Israeli "
         "forces committed war crimes in Lebanon. Israel rejected it."),
        (355, RED, "MIGRATION  \u2022  ATLANTIC",
         "224 DEAD AS BOAT CAPSIZES",
         "A boat carrying 395 migrants capsized off Mauritania on Tuesday. "
         "Only 171 survived \u2014 the year's deadliest Atlantic crossing."),
        (686, AQUA, "CULTURE  \u2022  COLOUR",
         "PANTONE PICKS 'AQUA SPLASH'",
         "Pantone named the blue-green Aqua Splash its 2027 Colour of the "
         "Year. Oxford chose 'slopaganda' as its word of 2026."),
    ]
    body = load_font(SANS, 16)
    for x, accent, label, title, text in stories:
        card(draw, x, 708, 314, 212, accent)
        y = kicker(draw, x + 24, 726, label, TEAL if accent == AQUA else accent)
        y = headline(draw, x + 24, y, title, 24, 266)
        para(draw, x + 24, y + 4, text, body, 266, INK)


def draw_ticker(draw):
    """Navy ticker band with the day's other headlines."""
    draw.rectangle([0, 928, W, 984], fill=NAVY)
    text = ("ALSO TODAY:  India passes delimitation bill 363\u2013166   "
            "\u2022   US Senate passes Epstein-files bill   \u2022   "
            "Gukesh draws Game 7 of the World Chess Championship")
    size = 17
    while size > 10:
        font = load_font(SANS_BOLD, size)
        if font.getlength(text) <= 1000:
            break
        size -= 1
    font = load_font(SANS_BOLD, size)
    tw = font.getlength(text)
    draw.text(((W - tw) / 2, 928 + (56 - size) / 2), text, font=font,
              fill=(255, 255, 255))


def draw_footer(draw):
    """Source line centred at the bottom of the page."""
    font = load_font(SANS, 16)
    text = ("Drawn from wire and press reports \u2014 Reuters  \u2022  "
            "BBC  \u2022  AP  \u2022  OHCHR  \u2022  Berkshire Hathaway      "
            "Thursday 3 December 2026")
    tw = font.getlength(text)
    draw.text(((W - tw) / 2, 996), text, font=font, fill=GREY)


def build():
    """Paint the whole front page and save it as entry.png."""
    image = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    draw_lead_story(draw)
    draw_middle_row(draw)
    draw_bottom_row(draw)
    draw_ticker(draw)
    draw_footer(draw)
    image.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    build()
