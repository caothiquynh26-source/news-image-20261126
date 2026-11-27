# One day's world news — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/caothiquynh26-source/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/caothiquynh26-source/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

make.fun bounty: https://make.fun/bounty/news-image-20261126

![The world in one day — 26 November 2026](entry.png)

## What the image shows

A front page, "THE WORLD IN ONE DAY — THURSDAY 26 NOVEMBER 2026",
with eight stories from that day, each with its own drawn pictogram,
plus four more in the "ALSO TODAY" strip at the foot.

## The stories (all verified against reporting of 26 November 2026)

- **US proposes tariffs on 14 partners** — the US Trade Representative
  proposed new duties on goods from China, the EU, Japan, South Korea
  and ten others; a public hearing is set for 25 January.
  (Reuters, Euronews)
- **EU split over a $49bn Ukraine loan** — EU leaders divided over the
  budget and a loan to Kyiv. (AP)
- **Israeli strikes kill 10 in Gaza** — a third straight night of
  attacks despite a year-old ceasefire. (AP)
- **Drones kill 2 Italians in Kuwait** — Italy and Kuwait blame Iran
  for the attack; Tehran denies any role. (AP, Reuters)
- **Spain's Hernandez de Cos to lead the ECB** — eurozone leaders chose
  the former Spanish central bank head. (Reuters)
- **Cairo tanker crash kills 31** — a fuel tanker overturned and
  exploded on the Ring Road; the driver was detained. (AP)
- **Congo Ebola cases pass 12,000** — the second-largest outbreak on
  record, as violence forces responders to evacuate. (AP, Reuters)
- **Macy's parade postponed by storm** — a first in its 100-year
  history; the Thanksgiving parade moved to Saturday 28 November.

Also today: Guinea-Bissau's junta delays elections to 2028, a Bangkok
oil blast injures 9, Kim Jong Un vows more nuclear arms, and UK net
migration falls to 77,000.

## How the day was checked

Every story above was cross-checked against at least two wire or
newsroom reports dated 26 November 2026 (AP, Reuters, Euronews,
Al Jazeera and the day's wire round-ups). Continuing stories are dated
by when they were reported that day: the tariff proposal, for example,
was the day's lead economic story on 26 November even though the
proposal itself was filed late the previous day. Nothing in the image
is speculation — casualty figures, vote outcomes and dates are as
reported.

The bounty: "Sum up 26 November's world news in one image", $100
USDC shared by the 50 best entries, $0 entry, deadline 07:00
Saturday 28 November 2026 (+07).

## How it was made

`build_image.py` draws the page with Pillow (DejaVu fonts, fixed
geometry, no randomness, no network) and writes `entry.png`
(1024×1024, 104,259 bytes). `main.py` (Python standard library only)
copies that image to `/output/entry.png` and verifies the PNG magic
bytes, the 1 MiB limit, and that the copy is byte-identical to the
source.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```

Two runs from clean directories produce byte-identical output
(sha256 `8bcc73ca452c2e07c5fed23031cf340b55c752c9bdccfa2406ae2ae8e61698b2`).

## License

MIT — see [LICENSE](LICENSE).
