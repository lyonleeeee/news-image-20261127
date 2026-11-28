#!/usr/bin/env python3
"""Draw the Friday 27 November 2026 news-image entry (PIL, flat vector art).

Broadsheet, 1024x1024: masthead, red sub-headline strip, 12 lead cards in a
3x4 grid (each with its own code-drawn scene), 24 one-line briefs, and a red
DATE CHECK footer. Black ink on white, one red accent. Every fact comes from
the verified story list in stories.md (12 leads + 24 briefs). No photos.
"""
import math

from PIL import Image, ImageDraw, ImageFont

CANVAS = (1024, 1024)
OUT_PATH = "entry.png"
MARGIN = 14

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (18, 18, 18)
PAPER = (255, 255, 255)
RED = (178, 34, 34)
MIDGREY = (105, 105, 105)
BAND = (240, 240, 240)
NAVY = (31, 56, 100)
OCEAN = (62, 105, 150)
AMBER = (214, 158, 32)
LEAF = (46, 125, 70)


def bold(size):
    return ImageFont.truetype(FONT_BOLD, size)


def regular(size):
    return ImageFont.truetype(FONT_REG, size)


def flow_text(draw, text, font, width):
    """Greedy wrap measured with the real font; returns a list of lines."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


BADGE_COLOURS = {
    "CONFIRMED": (18, 18, 18),
    "OFFICIAL": (31, 56, 100),
    "REPORTED": (105, 105, 105),
    "CLAIM": (178, 34, 34),
}


def badge_box(draw, right_edge, top, label):
    """Draw a right-aligned badge; return its left edge."""
    font = bold(9)
    label_w = draw.textlength(label, font=font)
    box_w = int(label_w) + 10
    left = right_edge - box_w
    draw.rectangle([left, top, right_edge, top + 13],
                   fill=BADGE_COLOURS[label])
    draw.text((left + 5, top + 2), label, font=font, fill=PAPER)
    return left


# ------------------------------------------------------------------ scenes
# Every scene draws inside (x, y, w, h) with flat shapes only. The band is
# short (24px), so each scene is a few bold shapes, not a picture.

def scene_ballot(d, x, y, w, h):
    bx, by = x + 10, y + 5
    d.rectangle([bx, by, bx + 62, by + 17], fill=(228, 228, 226),
                outline=INK, width=2)
    d.rectangle([bx + 22, by - 2, bx + 40, by + 2], fill=INK)
    d.line([bx + 14, by + 12, bx + 22, by + 18, bx + 38, by + 4],
           fill=RED, width=3)
    fx = x + 104
    d.line([fx, y + 2, fx, y + 21], fill=INK, width=3)
    d.polygon([(fx, y + 2), (fx + 52, y + 7), (fx, y + 12)], fill=RED)
    d.polygon([(fx, y + 12), (fx + 52, y + 17), (fx, y + 22)], fill=NAVY)
    for i in range(3):
        px = x + w - 66 + i * 20
        d.rectangle([px, y + 5, px + 14, y + 19], fill=(228, 228, 226),
                    outline=INK, width=1)
        d.line([px + 3, y + 12, px + 6, y + 15, px + 11, y + 8],
               fill=LEAF, width=2)


def scene_boat(d, x, y, w, h):
    d.polygon([(x + 8, y + 11), (x + 108, y + 11), (x + 98, y + 20),
               (x + 18, y + 20)], fill=NAVY)
    d.rectangle([x + 26, y + 3, x + 52, y + 11], fill=(228, 228, 226),
                outline=INK, width=1)
    d.rectangle([x + 60, y + 5, x + 86, y + 11], fill=AMBER, outline=INK,
                width=1)
    d.line([x + 38, y + 3, x + 38, y - 1], fill=INK, width=2)
    for wx in (x + 130, x + 168, x + 206):
        d.arc([wx, y + 12, wx + 26, y + 22], 180, 360, fill=OCEAN, width=2)
    cx, cy = x + w - 34, y + 12
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=RED, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], outline=RED, width=2)


def scene_hall(d, x, y, w, h):
    hx, hy = x + 12, y + 4
    d.polygon([(hx, hy + 6), (hx + 42, hy), (hx + 84, hy + 6)], fill=NAVY)
    d.rectangle([hx, hy + 6, hx + 84, hy + 19], fill=(228, 228, 226),
                outline=NAVY, width=2)
    for i in range(4):
        cx = hx + 9 + i * 21
        d.rectangle([cx, hy + 8, cx + 7, hy + 17], fill=NAVY)
    d.rectangle([hx - 4, hy + 19, hx + 88, hy + 21], fill=NAVY)
    sx = x + 150
    d.rectangle([sx, y + 3, sx + 10, y + 21], fill=INK)
    d.ellipse([sx - 4, y + 2, sx + 14, y + 9], fill=AMBER)
    d.text((sx + 20, y + 4), "170\u201397", font=bold(14), fill=RED)


def scene_podium(d, x, y, w, h):
    px, py = x + 14, y + 6
    d.polygon([(px, py + 12), (px + 54, py + 12), (px + 48, py + 17),
               (px + 6, py + 17)], fill=NAVY)
    d.rectangle([px + 8, py, px + 46, py + 12], fill=(228, 228, 226),
                outline=INK, width=2)
    d.line([px + 27, py, px + 27, py - 4], fill=INK, width=2)
    d.ellipse([px + 24, py - 7, px + 30, py - 1], fill=INK)
    for i, col in enumerate((RED, NAVY, AMBER)):
        fx = x + 96 + i * 52
        d.line([fx, y + 2, fx, y + 21], fill=INK, width=2)
        d.polygon([(fx, y + 2), (fx + 34, y + 6), (fx, y + 10)], fill=col)
    d.text((x + w - 62, y + 4), "29 NOV", font=bold(13), fill=RED)


def scene_chart(d, x, y, w, h):
    pts = [(x + 10, y + 20), (x + 58, y + 17), (x + 106, y + 19),
           (x + 154, y + 10), (x + 202, y + 4)]
    d.line(pts, fill=RED, width=3)
    for px, py in pts[1:-1]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=INK)
    d.polygon([(x + 196, y + 1), (x + 206, y + 1), (x + 201, y + 10)],
              fill=RED)
    d.line([x + 10, y + 22, x + w - 10, y + 22], fill=MIDGREY, width=1)
    d.text((x + w - 78, y + 2), "+1.6%  +2.3%", font=bold(12), fill=LEAF)


def scene_drone(d, x, y, w, h):
    cx, cy = x + 70, y + 12
    d.rectangle([cx - 24, cy - 4, cx + 24, cy + 4], fill=INK)
    d.rectangle([cx - 5, cy - 8, cx + 5, cy + 8], fill=INK)
    for sx in (-30, 30):
        d.line([cx + sx - 13, cy - 10, cx + sx + 13, cy - 10], fill=INK,
               width=3)
        d.line([cx + sx - 13, cy + 10, cx + sx + 13, cy + 10], fill=INK,
               width=3)
    d.ellipse([cx - 3, cy + 9, cx + 3, cy + 15], fill=RED)
    bx, by = x + w - 60, y + 12
    for ang in range(0, 360, 45):
        reach = 11 if ang % 90 == 0 else 6
        a = math.radians(ang)
        d.line([bx, by, bx + reach * math.cos(a), by + reach * math.sin(a)],
               fill=AMBER, width=3)
    d.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=AMBER)
    d.text((x + 150, y + 4), "155", font=bold(15), fill=INK)
    d.text((x + 185, y + 7), "110 down", font=bold(11), fill=RED)


def scene_wheat(d, x, y, w, h):
    for sx in (x + 30, x + 70, x + 110):
        d.line([sx, y + 21, sx, y + 4], fill=LEAF, width=2)
        for k in range(3):
            gy = y + 5 + k * 5
            d.ellipse([sx - 6, gy, sx, gy + 5], fill=AMBER)
            d.ellipse([sx, gy, sx + 6, gy + 5], fill=AMBER)
        d.ellipse([sx - 3, y + 1, sx + 3, y + 6], fill=AMBER)
    d.text((x + 150, y + 5), "16 HOTSPOTS", font=bold(13), fill=RED)


def scene_gavel(d, x, y, w, h):
    gx, gy = x + 16, y + 12
    d.line([gx, gy, gx + 66, gy - 8], fill=(120, 70, 30), width=6)
    d.rectangle([gx + 58, gy - 15, gx + 78, gy - 1], fill=(120, 70, 30),
                outline=INK, width=1)
    d.rectangle([gx + 8, gy + 6, gx + 48, gy + 11], fill=NAVY)
    d.rectangle([gx + 4, gy + 11, gx + 52, gy + 13], fill=NAVY)
    d.text((x + 120, y + 5), "2026 SCC 41", font=bold(13), fill=INK)


def scene_cloud(d, x, y, w, h):
    cx, cy = x + 46, y + 12
    d.ellipse([cx - 30, cy - 8, cx - 2, cy + 8], fill=OCEAN)
    d.ellipse([cx - 14, cy - 11, cx + 18, cy + 8], fill=OCEAN)
    d.ellipse([cx + 2, cy - 7, cx + 30, cy + 8], fill=OCEAN)
    d.rectangle([cx - 28, cy + 2, cx + 28, cy + 8], fill=OCEAN)
    d.line([cx - 8, cy + 11, cx - 14, cy + 20], fill=RED, width=2)
    d.line([cx + 8, cy + 11, cx + 14, cy + 20], fill=RED, width=2)
    for i in range(3):
        sx = x + 120 + i * 42
        d.rectangle([sx, y + 4, sx + 30, y + 20], fill=(228, 228, 226),
                    outline=INK, width=2)
        d.rectangle([sx + 4, y + 8, sx + 26, y + 11], fill=OCEAN)
        d.rectangle([sx + 4, y + 14, sx + 26, y + 17], fill=OCEAN)


def scene_rubble(d, x, y, w, h):
    for i, (bx, by, bw, bh, col) in enumerate([
            (x + 10, y + 12, 44, 9, (90, 90, 90)),
            (x + 58, y + 8, 38, 13, (60, 60, 60)),
            (x + 100, y + 14, 46, 7, (120, 120, 120)),
            (x + 30, y + 4, 30, 8, (140, 140, 140))]):
        d.rectangle([bx, by, bx + bw, by + bh], fill=col, outline=INK,
                    width=1)
    d.line([x + 170, y + 3, x + 170, y + 21], fill=INK, width=3)
    d.line([x + 170, y + 3, x + 205, y + 3], fill=INK, width=3)
    d.line([x + 205, y + 3, x + 205, y + 12], fill=INK, width=2)
    d.rectangle([x + 199, y + 12, x + 211, y + 18], fill=AMBER, outline=INK,
                width=1)
    d.text((x + w - 56, y + 4), "TOLL 8", font=bold(13), fill=RED)


def scene_screen(d, x, y, w, h):
    sx, sy = x + 14, y + 3
    d.rectangle([sx, sy, sx + 96, sy + 18], fill=(18, 18, 18), outline=INK,
                width=2)
    d.line([sx + 8, sy + 5, sx + 26, sy + 13], fill=RED, width=3)
    d.line([sx + 26, sy + 5, sx + 8, sy + 13], fill=RED, width=3)
    d.line([sx + 40, sy + 6, sx + 88, sy + 6], fill=(120, 120, 120), width=2)
    d.line([sx + 40, sy + 11, sx + 80, sy + 11], fill=(120, 120, 120),
           width=2)
    d.line([sx + 48, sy + 18, sx + 48, sy + 21], fill=INK, width=3)
    d.line([sx + 34, sy + 21, sx + 62, sy + 21], fill=INK, width=3)
    d.text((x + 130, y + 5), "OFFLINE", font=bold(14), fill=RED)


def scene_football(d, x, y, w, h):
    cx, cy = x + 56, y + 12
    d.ellipse([cx - 34, cy - 9, cx + 34, cy + 9], fill=(120, 70, 30))
    d.line([cx - 17, cy, cx + 17, cy], fill=PAPER, width=2)
    for dx in (-9, -2, 5, 12):
        d.line([cx + dx, cy - 4, cx + dx, cy + 4], fill=PAPER, width=2)
    gx = x + w - 66
    d.line([gx, y + 3, gx, y + 21], fill=INK, width=3)
    d.line([gx + 38, y + 3, gx + 38, y + 21], fill=INK, width=3)
    d.line([gx, y + 5, gx + 38, y + 5], fill=INK, width=3)
    d.text((x + 118, y + 4), "27\u20135", font=bold(16), fill=INK)


SCENES = [scene_ballot, scene_boat, scene_hall, scene_podium, scene_chart,
          scene_drone, scene_wheat, scene_gavel, scene_cloud, scene_rubble,
          scene_screen, scene_football]

# ------------------------------------------------------------------ data
# Headlines and summaries are condensed from stories.md; every figure was
# checked there. Fragile dates are worded exactly as stories.md requires:
# L6 "overnight" (Air Force dates the attack to the night of 27 Nov); L9
# "reported Friday" (breach found within the past month); L10 "toll rises
# to eight Friday" (collapse was 25 Nov); L11 "services offline Friday"
# (detected Thu evening). Canary toll is "at least 8". Wall Street uses
# percentages only, no disputed closes.

LEADS = [
    ("1 \u00b7 NEW ZEALAND \u00b7 ELECTIONS",
     "HUNG PARLIAMENT: LUXON ONE SEAT SHORT",
     "Final count: coalition 65 of 130 seats; new Opportunity Party wins 7 "
     "and holds the balance.", "AP, Reuters", "CONFIRMED"),
    ("2 \u00b7 CANARIES \u00b7 MIGRATION",
     "AT LEAST 8 DEAD ON MIGRANT BOAT OFF EL HIERRO",
     "Boat carrying about 100 rescued off El Hierro; 84 survivors came "
     "ashore.", "Reuters, AFP", "CONFIRMED"),
    ("3 \u00b7 JOHANNESBURG \u00b7 POLITICS",
     "MASHABA RETURNS AS JOBURG MAYOR",
     "Council elects ActionSA's Mashaba 170\u201397 over the DA's Zille in an "
     "ANC-backed power-sharing deal.", "Reuters", "CONFIRMED"),
    ("4 \u00b7 SPAIN \u00b7 ELECTIONS",
     "SPAIN'S CAMPAIGN CLOSES; S\u00c1NCHEZ DEFIES POLLS",
     "S\u00e1nchez closes in Madrid insisting the Socialists can win; PP ahead "
     "in polls but short of a majority.", "Reuters, AFP", "CONFIRMED"),
    ("5 \u00b7 NEW YORK \u00b7 MARKETS",
     "WALL STREET'S BLACK FRIDAY RALLY",
     "S&P +1.6%, Nasdaq +2.3% in a short session; best week since April 2025 "
     "as AI shares rebound.", "Reuters", "CONFIRMED"),
    ("6 \u00b7 UKRAINE \u00b7 WAR",
     "RUSSIA FIRES 155 DRONES AT UKRAINE OVERNIGHT",
     "Air defences down 110 of 155 drones; strikes at 27 sites; at least one "
     "killed, six injured.", "Ukrinform", "CONFIRMED"),
    ("7 \u00b7 GLOBAL \u00b7 HUMANITARIAN",
     "HUNGER TO WORSEN IN 16 HOTSPOTS, UN WARNS",
     "FAO/WFP: acute food insecurity to worsen in 16 hotspots; famine a risk "
     "in Sudan and South Sudan.", "UN News", "OFFICIAL"),
    ("8 \u00b7 CANADA \u00b7 LAW",
     "TOP COURT LARGELY UPHOLDS QUEBEC SYMBOLS BAN",
     "Supreme Court rules Bill 21 valid under the notwithstanding clause; one "
     "exception for MNAs.", "Supreme Court", "OFFICIAL"),
    ("9 \u00b7 USA \u00b7 CYBER",
     "HACKERS BREACH AIR FORCE CLOUD ONE, REPORTED FRIDAY",
     "Found within the past month; migrations paused, Cyber Command called "
     "in.", "Reuters", "REPORTED"),
    ("10 \u00b7 KARACHI \u00b7 DISASTER",
     "KARACHI COLLAPSE TOLL RISES TO EIGHT FRIDAY",
     "Four more bodies recovered; a 28-year-old pulled out alive two days "
     "after the building fell.", "AFP, Dawn", "CONFIRMED"),
    ("11 \u00b7 UK \u00b7 CYBER",
     "UK BENEFITS SERVICES OFFLINE FRIDAY",
     "DWP takes Universal Credit, PIP and pension services offline; payments "
     "unaffected.", "GOV.UK", "OFFICIAL"),
    ("12 \u00b7 PITTSBURGH \u00b7 SPORT",
     "STEELERS CRUSH BRONCOS 27\u20135 ON BLACK FRIDAY",
     "Defence scores twice as Pittsburgh win the first game since releasing "
     "Aaron Rodgers.", "AP", "CONFIRMED"),
]

BRIEFS = [
    ("Gaza: Hamas chief's son survives a dawn Israeli strike; family members "
     "wounded, no deaths reported.", "Reuters", "REPORTED"),
    ("Nigeria: armed men kill at least 17 villagers in Plateau state, police "
     "say.", "Reuters", "CONFIRMED"),
    ("Costa Rica bars UN rapporteur Francesca Albanese from entry; UN rights "
     "chief criticises the move.", "Reuters", "CONFIRMED"),
    ("CPTPP agrees in Hanoi to start accession talks with the UAE, Indonesia "
     "and the Philippines.", "Reuters", "CONFIRMED"),
    ("China: ex-Guangxi chief Lan Tianli given a suspended death sentence for "
     "bribery.", "Reuters", "CONFIRMED"),
    ("Trump backs Iraq PM's drive to assert state control, including stopping "
     "oil smuggling.", "Reuters", "CONFIRMED"),
    ("Russian flotilla bound for Libya turns around, sources tell Reuters "
     "Friday, after a corvette was sunk on 22 Nov.", "Reuters", "REPORTED"),
    ("Brazilian markets rally Friday \u2014 real up 4.7%, Bovespa ~3.9% \u2014 "
     "after Lula's finance pick.", "Reuters", "CONFIRMED"),
    ("Black Friday online sales top $13bn in the US, Adobe data shows; $9.7bn "
     "by 18:30 ET, up 12.8%.", "Reuters/Adobe", "REPORTED"),
    ("Football: Gibbs-White scores twice as Forest beat Chelsea 3\u20132; "
     "Chelsea's third straight defeat.", "Reuters", "CONFIRMED"),
    ("Football: F\u00fcllkrug's injury-time strike rescues a 3\u20133 draw for "
     "Werder against Gladbach.", "AP", "CONFIRMED"),
    ("Football: Pablo Garc\u00eda scores twice as Racing Santander come from "
     "behind to beat Levante 3\u20131.", "AP", "CONFIRMED"),
    ("Football: Zogbe's goal gives Brest a 1\u20130 win over Paris FC; Brest "
     "move third in Ligue 1.", "AP", "CONFIRMED"),
    ("Football: Venezia draw 0\u20130 with Bologna after a 14th-minute VAR "
     "call denies them a win.", "AP", "CONFIRMED"),
    ("Football: Southampton beat Middlesbrough 2\u20130 in the Championship.",
     "LiveScore", "REPORTED"),
    ("Science: a sugar made by a gut bacterium may help burn visceral fat, a "
     "preclinical study finds.", "BioSpectrum Asia", "REPORTED"),
    ("Science: battery-free, bioresorbable implant powered by ultrasound "
     "developed in Hong Kong.", "BioSpectrum Asia", "REPORTED"),
    ("Science: a 3D map shows how DNA insulators improve the safety of "
     "X-SCID gene therapy.", "Newswise", "REPORTED"),
    ("South Africa: ANC's Mketsu elected Ekurhuleni mayor, 141 votes to 80 "
     "over the DA.", "Daily Maverick", "CONFIRMED"),
    ("Spain: Post Office accepted 1,012,033 postal votes (92.03% of "
     "applications) for Sunday's election.", "\u00daltimas Noticias",
     "REPORTED"),
    ("Cricket: England beat Australia by 7 wickets in the 3rd T20I at the "
     "Gabba (Australia 108).", "Cricket.bd", "REPORTED"),
    ("Cricket: New Zealand 246/5 on day one of the deciding Test vs India; "
     "Latham 59, Blundell 53 not out.", "Sport on Earth", "REPORTED"),
    ("Sudan: 383,000 fled Kordofan in a year, UN migration agency figures "
     "reported Friday.", "UN News", "REPORTED"),
    ("Sudan: RSF attacks kill at least 14 across East Darfur and West "
     "Kordofan, a rights group says.", "AnewZ", "REPORTED"),
]

EXCLUDED = (
    "EU summit, no budget deal \u2014 Thu 26 Nov \u00b7 M/V Pacific Archer tanker "
    "struck \u2014 Thu 26 Nov \u00b7 Houthi attack on Aramco Jazan refinery "
    "\u2014 Thu 26 Nov \u00b7 Kuwait drone attack, 2 Italians killed \u2014 Thu 26 Nov "
    "\u00b7 Thanksgiving nor'easter \u2014 Thu 26 Nov \u00b7 Gaza strikes killing 10 "
    "\u2014 Thu 26 Nov \u00b7 Cairo tanker fire, 31 dead \u2014 Wed 25 Nov \u00b7 Macy's "
    "parade postponed \u2014 Wed 25 Nov \u00b7 Strobe Talbott dies \u2014 Thu 26 Nov "
    "\u00b7 South Sudan lifts emergency in 4 states \u2014 Thu 26 Nov \u00b7 Italy "
    "school veil ban \u2014 Thu 26 Nov \u00b7 Russia record defence budget "
    "\u2014 Mon 24 Nov \u00b7 ECB names de Cos as next president \u2014 Thu 26 Nov "
    "\u00b7 SpaceX Starmind approval \u2014 Wed 25 Nov \u00b7 Trump GDP probe demand "
    "\u2014 Thu 26 Nov \u00b7 Trabuco appointed Brazil finance chief \u2014 Thu 26 Nov "
    "\u00b7 Tshwane mayor re-elected \u2014 Thu 26 Nov \u00b7 Thanksgiving NFL games "
    "\u2014 Thu 26 Nov \u00b7 Karachi collapse itself \u2014 Wed 25 Nov"
)

FOOTER_LINE = ("Every story here happened, or was first reported, on Friday "
               "27 November 2026 (local time where it happened). Pictures "
               "drawn in code, not photos.")

LEGEND = ("BADGES \u2014 CONFIRMED: 2+ outlets \u00b7 OFFICIAL: on the record "
          "\u00b7 REPORTED: one outlet \u00b7 CLAIM: one side's word")

SUBHEAD = ("NZ HUNG PARLIAMENT \u2014 LUXON ONE SEAT SHORT  \u00b7  "
           "WALL STREET'S BEST WEEK SINCE APRIL  \u00b7  "
           "SPAIN'S CAMPAIGN CLOSES")


# ------------------------------------------------------------------ layout
def build():
    img = Image.new("RGB", CANVAS, PAPER)
    d = ImageDraw.Draw(img)
    content_w = CANVAS[0] - 2 * MARGIN
    x0 = MARGIN

    # --- masthead ---
    y = 8
    d.text((x0, y), "THE WORLD IN ONE DAY", font=bold(23), fill=INK)
    d.text((x0, 34), "FRIDAY, 27 NOVEMBER 2026", font=bold(44), fill=INK)
    d.text((x0, 82), "36 STORIES  \u00b7  8 REGIONS  \u00b7  12 FIELDS",
           font=bold(15), fill=INK)
    d.rectangle([x0, 102, CANVAS[0] - MARGIN, 104], fill=INK)
    d.rectangle([x0, 106, CANVAS[0] - MARGIN, 107], fill=INK)

    # --- red sub-headline strip ---
    strip_y = 112
    d.rectangle([x0, strip_y, CANVAS[0] - MARGIN, strip_y + 28], fill=RED)
    strip_font = bold(13)
    while (d.textlength(SUBHEAD, font=strip_font) > content_w - 16
           and strip_font.size > 8):
        strip_font = bold(strip_font.size - 1)
    strip_w = d.textlength(SUBHEAD, font=strip_font)
    print("strip font size:", strip_font.size, "width:", round(strip_w))
    d.text(((CANVAS[0] - strip_w) / 2, strip_y + 7), SUBHEAD,
           font=strip_font, fill=PAPER)

    # --- lead grid: 3 columns x 4 rows, each row sized to its tallest card
    gap = 6
    col_w = (content_w - 2 * gap) // 3
    pad = 8
    inner_w = col_w - 2 * pad
    tag_f, head_f, sum_f, src_f = bold(10), bold(15), regular(12), regular(10)

    cards = []
    for tag, head, summ, src, badge in LEADS:
        head_lines = flow_text(d, head, head_f, inner_w)
        sum_lines = flow_text(d, summ, sum_f, inner_w)
        assert len(head_lines) <= 2, f"headline overflows: {head}"
        assert len(sum_lines) <= 2, f"summary overflows: {summ}"
        height = 48 + len(head_lines) * 15 + len(sum_lines) * 13
        cards.append((tag, head_lines, sum_lines, src, badge, height))

    row_heights = [max(cards[r * 3 + c][5] for c in range(3))
                   for r in range(4)]
    grid_y = 146
    grid_h = sum(row_heights) + 3 * gap
    print("row heights:", row_heights, "grid ends at", grid_y + grid_h)

    cy = grid_y
    for r in range(4):
        cx = x0
        for c in range(3):
            i = r * 3 + c
            tag, head_lines, sum_lines, src, badge, _ = cards[i]
            rh = row_heights[r]
            d.rectangle([cx, cy, cx + col_w, cy + rh],
                        outline=(150, 150, 150), width=1)
            d.rectangle([cx + 1, cy + 1, cx + col_w - 1, cy + 25], fill=BAND)
            SCENES[i](d, cx + 8, cy + 2, col_w - 16, 24)
            tag_y = cy + 29
            d.text((cx + pad, tag_y), tag, font=tag_f, fill=RED)
            badge_left = badge_box(d, cx + col_w - pad, tag_y - 1, badge)
            source = src
            while True:
                src_w = d.textlength(source, font=src_f)
                tag_w = d.textlength(tag, font=tag_f)
                if pad + tag_w + 8 + src_w + 6 <= badge_left - cx:
                    break
                if "," in source or " / " in source:
                    source = source.split(",")[0].split(" / ")[0]
                    continue
                source = ""  # never overlap the tag: drop the source
                src_w = 0
                break
            d.text((badge_left - 6 - src_w, tag_y + 1), source, font=src_f,
                   fill=MIDGREY)
            head_y = cy + 43
            for j, line in enumerate(head_lines):
                d.text((cx + pad, head_y + j * 15), line, font=head_f,
                       fill=INK)
            sum_y = head_y + len(head_lines) * 15 + 2
            for j, line in enumerate(sum_lines):
                d.text((cx + pad, sum_y + j * 13), line, font=sum_f,
                       fill=INK)
            cx += col_w + gap
        cy += row_heights[r] + gap
    grid_end = cy - gap

    # --- briefs ---
    brief_y = grid_end + 10
    d.text((x0, brief_y), "THE REST OF THE DAY \u2014 24 BRIEFS",
           font=bold(15), fill=INK)
    legend_f = bold(10)
    legend_w = d.textlength(LEGEND, font=legend_f)
    d.text((CANVAS[0] - MARGIN - legend_w, brief_y + 3), LEGEND,
           font=legend_f, fill=MIDGREY)
    brief_y += 24
    d.rectangle([x0, brief_y, CANVAS[0] - MARGIN, brief_y + 1], fill=INK)
    brief_y += 6

    brief_f = regular(12)
    brief_col_w = (content_w - 16) // 2
    rows = 12
    brief_lines = []
    for text, src, badge in BRIEFS:
        full = f"{text}  \u2014 {src} \u00b7 {badge}"
        lines = flow_text(d, full, brief_f, brief_col_w - 18)
        assert len(lines) <= 2, f"brief overflows: {full}"
        brief_lines.append(lines)
    row_h = 24
    briefs_end = brief_y + rows * row_h
    print("briefs end at", briefs_end)
    for idx, lines in enumerate(brief_lines):
        col, row = divmod(idx, rows)
        bx = x0 + col * (brief_col_w + 16)
        by = brief_y + row * row_h
        d.text((bx, by), f"{idx + 1}.", font=bold(11), fill=RED)
        for j, line in enumerate(lines):
            d.text((bx + 20, by + j * 13), line, font=brief_f, fill=INK)

    # --- DATE CHECK footer ---
    foot_y = briefs_end + 6
    excl_lines = flow_text(d, EXCLUDED, regular(11), content_w - 20)
    foot_h = 20 + len(excl_lines) * 13 + 6
    print("footer lines:", len(excl_lines), "footer ends at",
          foot_y + foot_h)
    d.rectangle([x0, foot_y, CANVAS[0] - MARGIN, foot_y + foot_h], fill=RED)
    d.text((x0 + 10, foot_y + 4),
           "DATE CHECK \u2014 LEFT OUT AS EARLIER DAYS' NEWS:",
           font=bold(12), fill=PAPER)
    for j, line in enumerate(excl_lines):
        d.text((x0 + 10, foot_y + 20 + j * 13), line, font=regular(11),
               fill=PAPER)
    line_y = foot_y + foot_h + 4
    foot_lines = flow_text(d, FOOTER_LINE, regular(10), content_w)
    for j, line in enumerate(foot_lines):
        d.text((x0, line_y + j * 12), line, font=regular(10), fill=INK)
    print("page ends at", line_y + len(foot_lines) * 12)

    img.save(OUT_PATH, optimize=True)
    print("saved", OUT_PATH)


if __name__ == "__main__":
    build()
