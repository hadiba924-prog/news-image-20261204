# THE WORLD TODAY — Friday 4 December 2026

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/hadiba924-prog/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/hadiba924-prog/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-page newspaper front page that sums up the world's news of
**Friday 4 December 2026** in a single 1024×1024 image. The masthead names
the day; the lead story is Kim Jong Un's return home after his first state
visit to China; a second lead follows President Trump's chip day in Phoenix
and Simi Valley; three columns and an "Also today" strip cover the rest of
the day across ten regions and beats.

## The image

`entry.png` (1024×1024, PNG) is rendered programmatically by `render.py`
(Python + Pillow, drawn shapes and system fonts only — no photographs, no
copied artwork). `main.ts` (Node 22, stdlib only) copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` and verifies size, SHA-256 and magic bytes.

## Stories in this edition (34)

**Lead:** Kim Jong Un returns to Pyongyang after his first state visit to
China — three days in Beijing and Tianjin, talks with Xi Jinping, home by
armoured train at dawn.

**Second lead:** Trump breaks ground on TSMC's fifth Arizona fab (a $265bn
US chip bet), then becomes the first sitting president to keynote the Reagan
National Defense Forum in Simi Valley; Nvidia's Jensen Huang, grilled by the
Senate on Thursday, may join him in Phoenix.

**USA / Americas:** Huang grilled by the Senate over China chips; Trump
calls the Nobel Prize "political"; Senate passes the Epstein bill
unanimously; Senate Democrats re-elect Schumer; jobless claims fall to
181,000; Haiti and El Salvador retake a gang-held base; Mexico arrests four
mayors; Musk pledges SpaceX shares for US children.

**Europe:** Russian strike hits a Kyiv mall, 4 killed; Rubio says Russia is
"not serious" on a Ukraine peace deal; Poland warns NATO lacks air defence;
Spain's PP opens talks with the far right; France records its hottest year
ever.

**Middle East / Africa:** Eisenkot's bid to oust Netanyahu revives; the UN
seeks $2.8bn to fight hunger in the Horn of Africa; the UAE quits the Quad
on Sudan.

**Asia / Markets / Tech / Sport:** India passes women's reservation bills;
Duterte to testify at her impeachment trial; China moves US scholar Min Zin
to criminal detention; Nepal's flood toll jumps to 5,366; Nvidia has lost a
quarter of its value in a month; Apple names its 2026 App Store winners;
Russia launches Starlink-rival satellites; Gukesh draws game 7 of the world
chess final.

**Also today:** the Quad condemns cross-border terrorism in Canberra; India
gifts 11 tonnes of medicines to Lebanon; SEBI tightens disaster-recovery
rules; SpiceJet flies zero flights; the CAT 2026 answer key is released;
42 players write to FIFA; Villeneuve on Dune 3 vs Avengers; Steve Martin
pays tribute to Michael Caine.

## Sources

Every story above happened, or was first reported, on Friday 4 December
2026, as reported that day by Reuters, AP, the BBC, Xinhua/AFP wires and
national outlets. Stories first reported on 3 December (for example the
Çorum earthquake and the Alaska quake of 30 November) were left out.

## Run

```sh
python3 render.py          # rebuild entry.png from scratch
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Verification (4 December 2026, local build)

- `entry.png`: 1024×1024, PNG, 167,520 bytes (≤ 1,048,576)
- SHA-256: `4e3964b382fe022a228d150545f16a66aa8c457b50354bf5e12eee416b66d9ed`
- `main.ts` run twice: byte-identical output both times
- Legibility: masthead, date, both lead headlines and all kickers remain
  readable in a 300×300 downscale; the page reads as one newspaper front
  page at that size
- 34 stories across 10 regions/beats: Asia-Pacific, USA, Americas, Europe,
  Middle East, Africa, Markets, Tech, Sport, Culture

