# render.py — draws "THE WORLD TODAY", Friday 4 December 2026.
# Original work: every line, story and pixel drawn here by this session.
# Output: entry.png, 1024x1024, JPEG-quality PNG kept under 1 MiB.
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (20, 38, 74)
GREY = (90, 86, 78)
LIGHT = (232, 226, 214)
GOLD = (176, 141, 44)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_story(draw, x, y, w, kicker, head, body, head_size=12, body_lines=2):
    fk = font(F_SANS_B, 9)
    fh = font(F_SANS_B, head_size)
    fb = font(F_SANS, 10)
    draw.text((x, y), kicker, font=fk, fill=RED)
    y += 11
    for ln in wrap(draw, head, fh, w)[:2]:
        draw.text((x, y), ln, font=fh, fill=INK)
        y += 14
    for ln in wrap(draw, body, fb, w)[:body_lines]:
        draw.text((x, y), ln, font=fb, fill=(52, 50, 46))
        y += 11
    return y + 3


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28
    # --- top strip -------------------------------------------------------
    d.rectangle([0, 0, W, 24], fill=INK)
    d.text((M, 5), "FRIDAY  •  4 DECEMBER 2026  •  THE WORLD IN ONE PAGE",
           font=font(F_SANS_B, 11), fill=(247, 243, 234))
    d.text((W - M - 118, 5), "ONE DAY, ONE IMAGE", font=font(F_SANS_B, 11),
           fill=(232, 200, 120))
    # --- masthead --------------------------------------------------------
    d.text((W // 2, 34), "THE WORLD TODAY", font=font(F_SERIF, 66),
           fill=INK, anchor="ma")
    d.text((W // 2, 108), "FRIDAY, 4 DECEMBER 2026",
           font=font(F_SANS_B, 16), fill=RED, anchor="ma")
    d.rectangle([M, 134, W - M, 137], fill=INK)
    d.rectangle([M, 140, W - M, 141], fill=INK)
    # --- lead zone -------------------------------------------------------
    lx, lw = M, 612
    rx, rw = M + 628, W - M - (M + 628)
    d.text((lx, 152), "ASIA-PACIFIC  •  LEAD STORY", font=font(F_SANS_B, 11), fill=RED)
    d.text((lx, 168), "KIM COMES", font=font(F_SERIF, 52), fill=INK)
    d.text((lx, 220), "HOME", font=font(F_SERIF, 52), fill=INK)
    d.text((lx, 280),
           "Kim Jong Un returns to Pyongyang after his first",
           font=font(F_SERIF_R, 15), fill=INK)
    d.text((lx, 300),
           "state visit to China — and calls the trip a step",
           font=font(F_SERIF_R, 15), fill=INK)
    d.text((lx, 320),
           "to a \u201cnew higher stage\u201d in ties with Beijing.",
           font=font(F_SERIF_R, 15), fill=INK)
    # small drawn scene: red train on a track
    tx, ty = lx, 352
    d.rectangle([tx, ty, tx + 150, ty + 26], fill=RED)
    d.rectangle([tx + 150, ty + 6, tx + 178, ty + 26], fill=NAVY)
    for wx in (tx + 12, tx + 52, tx + 92):
        d.rectangle([wx, ty + 6, wx + 26, ty + 18], fill=(255, 255, 255))
    d.rectangle([tx + 156, ty + 10, tx + 172, ty + 18], fill=(255, 255, 255))
    d.ellipse([tx + 18, ty + 26, tx + 34, ty + 40], fill=INK)
    d.ellipse([tx + 128, ty + 26, tx + 144, ty + 40], fill=INK)
    d.line([tx - 6, ty + 40, tx + 186, ty + 40], fill=INK, width=2)
    d.text((lx + 196, 352), "Three days in Beijing and Tianjin,",
           font=font(F_SANS, 12), fill=(52, 50, 46))
    d.text((lx + 196, 370), "talks with Xi Jinping, then home",
           font=font(F_SANS, 12), fill=(52, 50, 46))
    d.text((lx + 196, 388), "by armoured train at dawn.",
           font=font(F_SANS, 12), fill=(52, 50, 46))
    # --- Trump box -------------------------------------------------------
    d.rectangle([rx, 152, rx + rw, 416], fill=NAVY)
    d.text((rx + 14, 164), "UNITED STATES", font=font(F_SANS_B, 11), fill=(232, 200, 120))
    d.text((rx + 14, 182), "TRUMP'S", font=font(F_SERIF, 34), fill=(255, 255, 255))
    d.text((rx + 14, 216), "CHIP DAY", font=font(F_SERIF, 34), fill=(255, 255, 255))
    d.rectangle([rx + 14, 258, rx + rw - 14, 259], fill=(232, 200, 120))
    ty = 264
    for ln in ["Phoenix: breaks ground on",
               "TSMC's fifth Arizona fab —",
               "a $265bn US chip bet.",
               "",
               "Simi Valley: first sitting",
               "president to keynote the",
               "Reagan Defense Forum.",
               "",
               "Nvidia's Huang, grilled by",
               "the Senate, may join him."]:
        if ln:
            d.text((rx + 14, ty), ln, font=font(F_SANS, 12), fill=(235, 235, 235))
        ty += 14
    # --- columns ---------------------------------------------------------
    d.rectangle([M, 422, W - M, 423], fill=INK)
    col_w = 304
    col_x = [M, M + 320, M + 640]
    stories = [
        [("USA", "Huang grilled by Senate on China chips",
          "Senators from both parties tore into Nvidia's chief on AI chips reaching China."),
         ("USA", "Trump calls Nobel Prize \u201cpolitical\u201d",
          "Trump said the Nobel chair's ouster shows the Peace Prize is \u201cpolitically controlled\u201d."),
         ("USA", "Senate passes Epstein bill unanimously",
          "The bill now awaits the president; Trump signing is uncertain, reports say."),
         ("USA", "Senate Democrats re-elect Schumer",
          "Schumer stays leader, vowing economic populism for the party's next fights."),
         ("USA", "Jobless claims fall to 181,000",
          "New claims eased, but continuing claims rose to 1.73 million, data show."),
         ("AMERICAS", "Haiti, El Salvador retake gang base",
          "Troops secured a power plant and coast-guard base near Port-au-Prince."),
         ("AMERICAS", "Mexico arrests four mayors",
          "Raids reached Valle de Bravo, a resort town for Mexico City's wealthy."),
         ("USA", "Musk pledges SpaceX shares for kids",
          "Two shares per child in an $18bn AI charm offensive, Musk said.")],
        [("EUROPE", "Russian strike hits Kyiv mall, 4 killed",
          "A missile hit a shopping centre in Obolon after days of heavy attacks."),
         ("EUROPE", "Rubio: Russia \u201cnot serious\u201d on peace",
          "The secretary of state told NATO allies Moscow is stalling on a settlement."),
         ("EUROPE", "Poland warns NATO lacks air defence",
          "Its defence chief wrote allies after Russian missiles crossed its skies."),
         ("EUROPE", "Spain's PP opens talks with far right",
          "Conservatives hope for a government by mid-January after the election."),
         ("EUROPE", "France records its hottest year ever",
          "2026 averaged 15\u00b0C, Meteo-France said — 3.3\u00b0C above pre-industrial times."),
         ("MIDDLE EAST", "Eisenkot bid to oust Netanyahu revives",
          "Coalition talks revived after a snag over Arab-party support."),
         ("AFRICA", "UN seeks $2.8bn to fight hunger",
          "Guterres appealed for aid as famine risk grows in the Horn of Africa."),
         ("AFRICA", "UAE quits the Quad on Sudan",
          "Abu Dhabi left the group working on Sudan, citing splits over peace.")],
        [("ASIA", "India passes women's reservation bills",
          "Rajya Sabha cleared the package to expand legislatures and redraw maps."),
         ("ASIA", "Duterte to testify at impeachment trial",
          "The Philippine vice-president takes the stand on Friday in Manila."),
         ("ASIA", "China moves US scholar to criminal jail",
          "Min Zin's transfer was confirmed ahead of a Trump\u2013Xi meeting."),
         ("ASIA", "Nepal flood toll jumps to 5,366",
          "The disaster authority raised the August flood death toll sharply."),
         ("MARKETS", "Nvidia has lost a quarter of its value",
          "Shares slid in a month as the Huang scandal gripped Washington."),
         ("TECH", "Apple names 2026 App Store winners",
          "Editors picked the year's best apps and games from 45 finalists."),
         ("TECH", "Russia launches Starlink-rival satellites",
          "A Soyuz put a new batch of the home-grown network into orbit."),
         ("SPORT", "Gukesh draws game 7 of chess final",
          "The champion held Sindarov in Geneva as the title race stays level.")],
    ]
    y = 434
    for ci, col in enumerate(stories):
        yy = y
        for kicker, head, body in col:
            yy = draw_story(d, col_x[ci], yy, col_w, kicker, head, body)
        if ci < 2:
            d.line([col_x[ci] + col_w + 8, 434, col_x[ci] + col_w + 8, 872],
                   fill=LIGHT, width=2)
    # --- briefs strip ----------------------------------------------------
    d.rectangle([M, 878, W - M, 879], fill=INK)
    d.text((M, 886), "ALSO TODAY  •  IN BRIEF", font=font(F_SANS_B, 11), fill=RED)
    briefs = [
        ("ASIA", "Quad condemns cross-border terrorism at its Canberra meeting."),
        ("ASIA", "India gifts 11 tonnes of medicines to Lebanon."),
        ("INDIA", "SEBI tightens disaster-recovery rules for stock exchanges."),
        ("INDIA", "SpiceJet flies zero flights as the regulator cuts its schedule."),
        ("INDIA", "CAT 2026 answer key and response sheets released."),
        ("SPORT", "42 players, led by Gundogan and Flamini, write to FIFA."),
        ("CULTURE", "Villeneuve: Dune 3 vs Avengers is \u201ca great weekend\u201d for cinema."),
        ("CULTURE", "Steve Martin pays tribute to Michael Caine, dead at 93."),
    ]
    bx = [M, M + 484]
    by = 906
    for i, (k, t) in enumerate(briefs):
        x = bx[i % 2]
        yy = by + (i // 2) * 19
        d.text((x, yy), k + " — ", font=font(F_SANS_B, 11), fill=RED)
        kw = d.textlength(k + " — ", font=font(F_SANS_B, 11))
        d.text((x + kw, yy), t, font=font(F_SANS, 11), fill=(52, 50, 46))
    # --- footer ----------------------------------------------------------
    d.rectangle([M, 984, W - M, 985], fill=INK)
    d.text((M, 990), "ASIA-PACIFIC  •  USA  •  EUROPE  •  MIDDLE EAST  •  AFRICA  •  MARKETS  •  TECH  •  SPORT  •  CULTURE",
           font=font(F_SANS_B, 10), fill=GREY)
    d.text((W // 2, 1004), "Every story above happened, or was first reported, on Friday 4 December 2026.",
           font=font(F_SANS, 10), fill=GREY, anchor="ma")
    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
