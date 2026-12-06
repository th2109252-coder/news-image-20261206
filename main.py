"""Sunday 6 December 2026 world news in one 1024x1024 image.

Entry program for make.fun news-image-20261206. It renders a fixed
infographic from the sourced story list below and writes entry.png
to the output directory. No network, no clock, no randomness: two
runs write identical bytes. If Pillow or the DejaVu fonts are not
available in the scoring image, it copies the committed entry.png
(the same rendered page) instead, as the brief allows.
"""

import os
import shutil
import sys

SIZE = 1024

PAPER = (247, 245, 239)
INK = (24, 32, 46)
MUTED = (96, 106, 122)
CARD = (255, 255, 255)
EDGE = (216, 212, 200)
NAVY = (15, 27, 45)
GOLD = (201, 162, 39)

GREEN = (27, 122, 61)
AMBER = (168, 108, 18)
RUST = (176, 58, 46)
SLATE = (46, 90, 136)

SECTION_COLOR = {
    "WAR": (176, 58, 46),
    "POLITICS": (46, 90, 136),
    "ECONOMY": (27, 122, 61),
    "WORLD": (122, 74, 160),
    "DISASTER": (196, 110, 20),
    "SCIENCE": (20, 130, 140),
    "SPORT": (180, 130, 20),
}

GREEN_STATUS = {"CONFIRMED", "RESULT", "RELEASED", "PASSED",
                "SENTENCED", "OFFICIAL DATA"}
AMBER_STATUS = {"DEVELOPING", "REPORTED", "POLLS CLOSED", "ONGOING"}
RUST_STATUS = {"CLAIMED", "INVESTIGATING", "ISRAEL SAYS", "CIA SAYS",
               "POLICE SAY", "FAMILIES SAY", "LABS SAY",
               "COMPANY SAYS", "OFFICIALS SAY"}


def status_color(status):
    if status in GREEN_STATUS:
        return GREEN
    if status in AMBER_STATUS:
        return AMBER
    if status in RUST_STATUS:
        return RUST
    return SLATE


# (section, headline, source, status) -- every headline was checked
# against the named source on 6 December 2026. Status wording follows
# the source: CONFIRMED only where officials or two wires agree,
# SAYS / CLAIMED where the claim rests with one side.
LEADS = [
    ("WAR", "Pakistan: 8 hostages killed at Reko Diq mine",
     "AP / BBC", "CONFIRMED",
     "Barrick suspends Reko Diq work; all seven attackers "
     "killed, officials say."),
    ("WAR", "Israel says Hamas Gaza chief killed",
     "IDF", "ISRAEL SAYS",
     "Overnight strike; al-Shifa source reports at least "
     "four dead in a building hit."),
    ("WORLD", "US executes Hasan by firing squad",
     "AP / US Army", "CONFIRMED",
     "First US military execution since 1961; Supreme Court "
     "denied a final appeal."),
]

STORIES = [
    ("WAR", "Ukraine: 12 dead, Kaniv dam targeted",
     "Kyiv officials", "OFFICIALS SAY"),
    ("WAR", "Iran says 5 Hormuz tankers ablaze",
     "IRGC", "CLAIMED"),
    ("WAR", "F-16 down near Hormuz; cause probed",
     "CENTCOM / Reuters", "INVESTIGATING"),
    ("POLITICS", "Eisenkot faces midnight deadline",
     "AP / Reuters", "DEVELOPING"),
    ("WAR", "CIA: no Ukraine peace before spring",
     "CIA / SCMP", "CIA SAYS"),
    ("WAR", "Houthis threaten Riyadh landmarks",
     "Horizon", "THREATENED"),
    ("POLITICS", "Hezbollah vows fight to survive",
     "Horizon", "ANNOUNCED"),
    ("POLITICS", "Machado convoy stoned in Venezuela",
     "Horizon", "CONFIRMED"),
    ("WAR", "Congo fighting nears Uvira",
     "Horizon", "DEVELOPING"),
    ("POLITICS", "Gambia polls close in Barrow vote",
     "The Hindu", "POLLS CLOSED"),
    ("WORLD", "Senegal mourns about 200 lost at sea",
     "Horizon", "REPORTED"),
    ("WORLD", "Papua violence toll rises to 62",
     "Indonesia police", "POLICE SAY"),
    ("WORLD", "Channel crossings: 3 dead in 2 days",
     "UK police", "CONFIRMED"),
    ("WORLD", "Nigeria Plateau: at least 72 killed",
     "AP / Amnesty", "REPORTED"),
    ("WORLD", "Congo Ebola deaths pass 6,000",
     "AP / Health Ministry", "CONFIRMED"),
    ("DISASTER", "Arkansas tornado; 9,000+ lose power",
     "NWS", "CONFIRMED"),
    ("POLITICS", "Schumer will retire in 2028",
     "AP / Politico", "CONFIRMED"),
    ("POLITICS", "Shutdown clock runs to Dec 11",
     "Reuters / AP", "DEVELOPING"),
    ("ECONOMY", "US jobs -6,000; Fed hike expected",
     "BLS / Reuters", "OFFICIAL DATA"),
    ("POLITICS", "Trump signs permitting overhaul",
     "AP", "CONFIRMED"),
    ("POLITICS", "Epstein Files Act II heads to Trump",
     "AP", "PASSED"),
    ("POLITICS", "Bolton sentenced to 6 months",
     "Benzinga", "SENTENCED"),
]

STORIES += [
    ("ECONOMY", "Warren Buffett buried in Omaha",
     "AP", "CONFIRMED"),
    ("WORLD", "Canada to miss 2030 climate goal",
     "AP", "CONFIRMED"),
    ("WAR", "Reuters: China satellite intercept test",
     "Reuters", "REPORTED"),
    ("ECONOMY", "Nvidia delays filing, reviews shipments",
     "SEC filing", "CONFIRMED"),
    ("ECONOMY", "Huang faces Congress over AI chips",
     "LTN", "DEVELOPING"),
    ("SCIENCE", "AI labs flag encryption flaws",
     "Anthropic / OpenAI", "LABS SAY"),
    ("ECONOMY", "Bitcoin slides about 24% in a week",
     "CoinMarketCap", "MARKET DATA"),
    ("ECONOMY", "Japan eyes 3rd rate hike to 1.5%",
     "UDN", "REPORTED"),
    ("POLITICS", "France halves Russian tourist visas",
     "Barrot", "ANNOUNCED"),
    ("ECONOMY", "Tug strike blocks French ports",
     "Horizon", "ONGOING"),
    ("ECONOMY", "Mercosur pushes back on EU curbs",
     "Summit text", "DECLARED"),
    ("WORLD", "Shark kills surfer in New South Wales",
     "NSW Police", "CONFIRMED"),
    ("WORLD", "Meta cuts 1.5m teen accounts in AU",
     "Meta", "COMPANY SAYS"),
    ("DISASTER", "Ecuador floods: 1 dead, 3 missing",
     "Al Jazeera", "REPORTED"),
    ("DISASTER", "Azores floods injure 5 people",
     "Al Jazeera", "REPORTED"),
    ("WORLD", "Sri Lanka scam raid: 120 arrested",
     "Straits Times", "POLICE SAY"),
    ("WORLD", "MH370 search resumes",
     "Straits Times", "FAMILIES SAY"),
    ("SCIENCE", "MI6 warns of catastrophic AI risk",
     "ABC News", "WARNED"),
    ("SCIENCE", "Gaia maps 2 billion stars",
     "ESA", "RELEASED"),
    ("SPORT", "Hadjar takes first F1 pole",
     "IQMIA", "RESULT"),
    ("SPORT", "Chelsea beat 10-man Liverpool 3-0",
     "IQMIA", "RESULT"),
]

MARKETS = ("S&P 500 7,297.07 -1.47%   Nasdaq 24,186.78 -2.37%   "
           "Nikkei 59,944.73 -2.70%   Brent $91.63   "
           "Gold $3,783   Bitcoin $43,793")

FONT_CANDIDATES = [
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
]


def find_fonts():
    for bold, regular in FONT_CANDIDATES:
        if os.path.isfile(bold) and os.path.isfile(regular):
            return bold, regular
    return None


def wrap(draw, text, font, max_width, max_lines):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
            if len(lines) == max_lines:
                break
    if len(lines) < max_lines and current:
        lines.append(current)
    if len(lines) == max_lines:
        last = lines[-1]
        joined = " ".join(lines)
        if joined != text:
            while last and draw.textlength(
                    last + "...", font=font) > max_width:
                last = last.rsplit(" ", 1)[0] if " " in last else ""
            lines[-1] = (last + "...") if last else "..."
    return lines


def draw_pill(draw, right_x, y, status, font):
    color = status_color(status)
    width = draw.textlength(status, font=font) + 12
    x0 = right_x - width
    draw.rounded_rectangle([x0, y, right_x, y + 13], radius=6,
                           fill=color)
    draw.text((x0 + 6, y + 2), status, font=font,
              fill=(255, 255, 255))
    return x0


def render(path):
    from PIL import Image, ImageDraw, ImageFont

    bold_path, regular_path = find_fonts()
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)

    f_title = ImageFont.truetype(bold_path, 30)
    f_sub = ImageFont.truetype(regular_path, 14)
    f_lead = ImageFont.truetype(bold_path, 16)
    f_deck = ImageFont.truetype(regular_path, 11)
    f_head = ImageFont.truetype(bold_path, 13)
    f_meta = ImageFont.truetype(regular_path, 9)
    f_pill = ImageFont.truetype(bold_path, 8)
    f_strip = ImageFont.truetype(bold_path, 12)
    f_foot = ImageFont.truetype(regular_path, 10)

    # Header
    d.rectangle([0, 0, SIZE, 80], fill=NAVY)
    d.rectangle([0, 80, SIZE, 84], fill=GOLD)
    d.text((24, 12), "SUNDAY 6 DECEMBER 2026", font=f_title,
           fill=(255, 255, 255))
    d.text((24, 50), "World news in one page - 46 sourced stories",
           font=f_sub, fill=(205, 214, 230))
    badge = "make.fun news-image"
    bw = d.textlength(badge, font=f_pill) + 16
    d.rounded_rectangle([SIZE - 24 - bw, 26, SIZE - 24, 52],
                        radius=8, fill=GOLD)
    d.text((SIZE - 24 - bw + 8, 33), badge, font=f_pill, fill=NAVY)

    margin = 20
    gap = 8
    col_w = (SIZE - 2 * margin - 2 * gap) // 3

    # Lead cards
    lead_y, lead_h = 94, 100
    for i, (section, head, source, status, deck) in enumerate(LEADS):
        x = margin + i * (col_w + gap)
        d.rounded_rectangle([x, lead_y, x + col_w, lead_y + lead_h],
                            radius=8, fill=CARD, outline=EDGE, width=1)
        d.rectangle([x, lead_y + 8, x + 5, lead_y + lead_h - 8],
                    fill=SECTION_COLOR[section])
        tx = x + 13
        tw = col_w - 22
        lines = wrap(d, head, f_lead, tw, 2)
        ty = lead_y + 7
        for line in lines:
            d.text((tx, ty), line, font=f_lead, fill=INK)
            ty += 19
        for line in wrap(d, deck, f_deck, tw, 2):
            d.text((tx, ty), line, font=f_deck, fill=MUTED)
            ty += 14
        meta = section + " - " + source
        d.text((tx, lead_y + lead_h - 20), meta, font=f_meta,
               fill=MUTED)
        draw_pill(d, x + col_w - 8, lead_y + lead_h - 22,
                  status, f_pill)

    # Story grid: 43 cards, 3 columns x 15 rows
    grid_y = 202
    rows = 15
    row_gap = 5
    grid_h = 734
    row_h = (grid_h - (rows - 1) * row_gap) // rows
    for idx, (section, head, source, status) in enumerate(STORIES):
        col = idx % 3
        row = idx // 3
        x = margin + col * (col_w + gap)
        y = grid_y + row * (row_h + row_gap)
        d.rounded_rectangle([x, y, x + col_w, y + row_h], radius=6,
                            fill=CARD, outline=EDGE, width=1)
        d.rectangle([x, y + 6, x + 4, y + row_h - 6],
                    fill=SECTION_COLOR[section])
        tx = x + 11
        tw = col_w - 19
        lines = wrap(d, head, f_head, tw, 2)
        ty = y + 4
        for line in lines:
            d.text((tx, ty), line, font=f_head, fill=INK)
            ty += 15
        meta = section + " - " + source
        pill_x = draw_pill(d, x + col_w - 7, y + row_h - 16,
                           status, f_pill)
        while meta and d.textlength(meta, font=f_meta) > pill_x - tx - 6:
            meta = meta.rsplit(" ", 1)[0] if " " in meta else ""
        d.text((tx, y + row_h - 14), meta, font=f_meta, fill=MUTED)

    # Fill the last row: week ahead + section counts (both checked
    # against the same day's briefings; no extra news claimed).
    fillers = [
        ("WEEK AHEAD",
         "Fed Wed 9 - CPI Thu 10 - funds Fri 11",
         "December dates - Reuters / BLS"),
        ("46 STORIES BY SECTION",
         "War 9  Politics 10  World 11  Econ 8",
         "Disaster 3  Science 3  Sport 2"),
    ]
    f_fill = ImageFont.truetype(bold_path, 11)
    for j, (kicker, body, src) in enumerate(fillers):
        x = margin + (j + 1) * (col_w + gap)
        y = grid_y + 14 * (row_h + row_gap)
        d.rounded_rectangle([x, y, x + col_w, y + row_h], radius=6,
                            fill=NAVY)
        tx = x + 11
        d.text((tx, y + 4), kicker, font=f_pill, fill=GOLD)
        d.text((tx, y + 16), body, font=f_fill,
               fill=(255, 255, 255))
        d.text((tx, y + row_h - 14), src, font=f_meta,
               fill=(205, 214, 230))

    # Markets strip
    strip_y = 944
    d.rounded_rectangle([margin, strip_y, SIZE - margin, strip_y + 38],
                        radius=8, fill=NAVY)
    mw = d.textlength(MARKETS, font=f_strip)
    d.text(((SIZE - mw) / 2, strip_y + 11), MARKETS, font=f_strip,
           fill=(255, 255, 255))

    # Footer with legend
    foot_y = 990
    legend = [("Confirmed", GREEN), ("Developing / reported", AMBER),
              ("One side says", RUST), ("Data / declared", SLATE)]
    lx = margin
    for label, color in legend:
        d.ellipse([lx, foot_y + 3, lx + 9, foot_y + 12], fill=color)
        d.text((lx + 13, foot_y), label, font=f_foot, fill=MUTED)
        lx += 13 + d.textlength(label, font=f_foot) + 18
    note = "Compiled 6 Dec 2026, about 13:10 UTC"
    nw = d.textlength(note, font=f_foot)
    d.text((SIZE - margin - nw, foot_y), note, font=f_foot,
           fill=MUTED)
    d.text((margin, foot_y + 15),
           "Every card names its source; the pill shows how firm "
           "the report is.", font=f_foot, fill=MUTED)

    img.save(path, format="PNG", compress_level=6)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    out_path = os.path.join(out_dir, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    committed = os.path.join(here, "entry.png")
    if find_fonts() is None:
        shutil.copyfile(committed, out_path)
        return 0
    try:
        render(out_path)
    except ImportError:
        shutil.copyfile(committed, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
