from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 1200, 630
BG = "#0B1020"
WHITE = "#F5F6FB"
MUTED = "#A9B4CB"
TEAL = "#4DE0BE"
ORANGE = "#FF805D"
INK = "#142137"
PANEL = "#F0F1F8"
LINE = "#35445C"


def font(size: int, bold: bool = False, mono: bool = False) -> ImageFont.FreeTypeFont:
    if mono:
        path = "C:/Windows/Fonts/consolab.ttf" if bold else "C:/Windows/Fonts/consola.ttf"
    else:
        path = "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf"
    return ImageFont.truetype(path, size)


image = Image.new("RGB", (WIDTH, HEIGHT), BG)
draw = ImageDraw.Draw(image)

# Small stars give the dark header the pixel-game atmosphere of the reference.
for x, y, color in (
    (168, 27, "#6162B8"), (281, 42, "#474E88"), (388, 19, "#6460AC"),
    (536, 37, "#5556A0"), (682, 20, "#454D91"), (765, 61, "#6360B3"),
    (882, 18, "#5D56A1"), (1110, 201, "#515698"), (1163, 77, "#5C5BA8"),
    (32, 180, "#494F91"), (370, 231, "#4C5796"), (742, 239, "#615AA8"),
    (1092, 237, "#57529D"), (838, 290, "#4D5590"), (258, 292, "#53528E"),
):
    draw.rectangle((x, y, x + 2, y + 2), fill=color)

# Header label and wordmark.
draw.text((42, 30), "OPEN-SOURCE ASO TOOLKIT FOR CLAUDE CODE", font=font(13, mono=True, bold=True), fill=ORANGE)
draw.text((40, 52), "StoreSift", font=font(56, bold=True), fill=WHITE, stroke_width=1, stroke_fill=WHITE)
draw.text((44, 120), "APP STORE OPTIMIZATION", font=font(15, mono=True, bold=True), fill=TEAL)
draw.text((44, 157), "Find listing gaps. Turn evidence into a fix plan.", font=font(21), fill=WHITE)
draw.text((44, 187), "Built for Claude Code, Cowork, and Claude chat.", font=font(16), fill=MUTED)

# Demo panel: all displayed data is explicitly marked as illustrative.
draw.rounded_rectangle((882, 28, 1158, 180), radius=8, fill="#10182B", outline="#4B5570", width=2)
draw.text((901, 42), "DEMO WORKSPACE", font=font(11, mono=True, bold=True), fill=TEAL)
draw.text((901, 68), "ASO", font=font(35, bold=True), fill=WHITE)
draw.text((975, 82), "EVIDENCE IN  •  ACTIONS OUT", font=font(10, mono=True, bold=True), fill=MUTED)
for x, y, label, color, width in (
    (901, 122, "LISTINGS", TEAL, 60),
    (975, 122, "KEYWORDS", "#6F92FF", 69),
    (1058, 122, "REVIEWS", ORANGE, 56),
):
    draw.text((x, y), label, font=font(9, mono=True, bold=True), fill=MUTED)
    draw.rectangle((x, y + 20, x + 70, y + 28), fill="#29364D")
    draw.rectangle((x, y + 20, x + width, y + 28), fill=color)
draw.text((901, 158), "SAMPLE UI  ·  NO LIVE RANK DATA", font=font(9, mono=True), fill="#8995AD")

# Listing input card.
draw.rounded_rectangle((42, 250, 338, 393), radius=8, fill="#111A2D", outline="#49546F", width=2)
draw.rectangle((55, 263, 195, 281), fill="#28344C")
draw.text((61, 265), "SAMPLE APP LISTING", font=font(9, mono=True, bold=True), fill=WHITE)
draw.text((59, 293), "Focus Timer", font=font(22, bold=True), fill=WHITE)
draw.text((59, 327), "METADATA", font=font(10, mono=True, bold=True), fill=TEAL)
draw.text((59, 348), "Title  ·  Keywords  ·  Description", font=font(12), fill=MUTED)
draw.rectangle((59, 377, 319, 381), fill="#26354E")
draw.rectangle((59, 377, 211, 381), fill="#6F92FF")

# Pixel-art sorting robots, each with a distinct specialist color.
def robot(x: int, y: int, color: str, eye: str = "#10182B") -> None:
    # Platform shadow and antenna.
    draw.ellipse((x + 4, y + 69, x + 52, y + 76), fill="#C6C9D7")
    draw.rectangle((x + 26, y, x + 30, y + 9), fill=color)
    draw.rectangle((x + 23, y - 4, x + 33, y + 2), fill=color)
    # Body and pixel shoulders.
    draw.rectangle((x + 9, y + 12, x + 47, y + 48), fill=color)
    draw.rectangle((x + 4, y + 20, x + 9, y + 39), fill=color)
    draw.rectangle((x + 47, y + 20, x + 52, y + 39), fill=color)
    # Face plate, eyes, and status light.
    draw.rectangle((x + 14, y + 20, x + 42, y + 36), fill="#F0F1F8")
    draw.rectangle((x + 19, y + 25, x + 23, y + 29), fill=eye)
    draw.rectangle((x + 33, y + 25, x + 37, y + 29), fill=eye)
    draw.rectangle((x + 24, y + 32, x + 32, y + 34), fill=color)
    draw.rectangle((x + 14, y + 51, x + 21, y + 65), fill=color)
    draw.rectangle((x + 35, y + 51, x + 42, y + 65), fill=color)
    draw.rectangle((x + 19, y + 47, x + 37, y + 52), fill="#111A2D")


draw.text((432, 265), "SPECIALIST AGENTS", font=font(11, mono=True, bold=True), fill=TEAL)
# Dotted conveyor path links supplied listing evidence to audit findings.
for x in range(350, 868, 16):
    draw.rectangle((x, 363, x + 5, 367), fill="#66728F")
robot(454, 315, ORANGE)
robot(548, 300, "#F6B73C")
robot(642, 315, "#48CDB9")
robot(736, 300, "#9778E8")
draw.text((419, 398), "15 SPECIALISTS  /  17 SKILLS", font=font(10, mono=True, bold=True), fill=WHITE)

# Floating evidence tiles above the agents.
for x, y, symbol, color in (
    (457, 282, "A", ORANGE), (580, 267, "K", "#6F92FF"), (704, 282, "R", TEAL),
):
    draw.rectangle((x, y, x + 28, y + 23), fill="#E9ECF6", outline=color, width=2)
    draw.text((x + 8, y + 3), symbol, font=font(12, mono=True, bold=True), fill=INK)

# Small result panel mirrors the reference's compact top-right status card.
draw.rectangle((861, 253, 1157, 365), fill="#10182B", outline="#4B5570", width=2)
draw.text((877, 267), "PRIORITIZED PLAN", font=font(11, mono=True, bold=True), fill=ORANGE)
draw.text((877, 292), "Evidence", font=font(17, bold=True), fill=WHITE)
draw.text((877, 320), "Findings  →  Next steps", font=font(13, mono=True), fill=MUTED)
draw.rectangle((877, 346, 1140, 352), fill="#29364D")
draw.rectangle((877, 346, 1078, 352), fill=TEAL)

# Horizontal floor and the cards for the three core workflow areas.
draw.rectangle((0, 455, WIDTH, HEIGHT), fill=PANEL)
draw.rectangle((0, 452, WIDTH, 459), fill="#D5D9E8")
for x in range(0, WIDTH, 24):
    draw.rectangle((x, 445, x + 11, 452), fill="#FF805D" if x % 96 == 0 else "#47546D")

cards = [
    (62, "01", "LISTING CHECKS", "Store limits and keyword waste", "#6F92FF"),
    (448, "02", "COMPETITOR RESEARCH", "Position evidence and market gaps", "#20B99A"),
    (834, "03", "REVIEW THEMES", "Turn feedback into useful actions", "#F09A43"),
]
for x, number, title, subtitle, accent in cards:
    draw.rounded_rectangle((x, 480, x + 342, 593), radius=6, fill="#FFFFFF", outline="#D6DAE7", width=2)
    draw.rectangle((x + 15, 494, x + 52, 514), fill=INK)
    draw.text((x + 21, 496), f"#{number}", font=font(10, mono=True, bold=True), fill=WHITE)
    draw.text((x + 62, 493), title, font=font(14, mono=True, bold=True), fill=INK)
    draw.text((x + 16, 529), subtitle, font=font(13), fill="#59677D")
    draw.rectangle((x + 16, 562, x + 326, 568), fill="#E1E5EF")
    draw.rectangle((x + 16, 562, x + 191, 568), fill=accent)
    for j in range(3):
        draw.rectangle((x + 17 + j * 18, 578, x + 23 + j * 18, 584), fill=accent if j == 0 else "#B7C0D1")

draw.text((62, 605), "SAMPLE VISUAL  ·  NO LIVE APP OR RANKING DATA", font=font(9, mono=True, bold=True), fill="#627087")
draw.text((865, 603), "STORESIFT  /  APP STORE OPTIMIZATION", font=font(9, mono=True, bold=True), fill="#627087")

image.save(ROOT / "social-preview.png", optimize=True)
