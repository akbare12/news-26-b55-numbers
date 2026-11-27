# The World in One Day — Thursday, 26 November 2026

[![News image 26 Nov 2026](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b55-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b55-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday, 26 November 2026** — 50 stories across 20 regions — for the make.fun bounty [news-image-20261126](https://make.fun/bounty/news-image-20261126) ($100, top 50).

## Layout — V53: vertical hero rail left, cards + map right

- **Masthead:** title, date line, and a two-line DATE CHECK listing events deliberately left out because they are not 26 Nov (COP31 failed 22 Nov, Shenzhou-24 launched 25 Nov, Cairo tanker 31 dead 25 Nov, Cartagena hostages freed 25 Nov, Australia–Solomon pact 25 Nov, UK energy +26% announced 25 Nov, Huawei verdict 24 Nov).
- **Left rail (40%):** three tall vertical hero cards — Macy's 100th Thanksgiving Parade delayed by storm [C], IRGC claims two tankers hit by mines in Hormuz [CL], markets rebound as Trump tariffs look tamer [C]. Each hero has a drawn scene, headline, deck, a WHY IT MATTERS line, and a stat strip.
- **Right (60%):** ten cards in a 2×5 grid (Gaza, Kyiv, Bogor, Netanyahu, North Korea, SpaceX Starmind, UK migration, Russia budget, Bangkok oil depot, Germany synagogue plot) above a world-map strip with 12 pins and labels (New York, Hormuz, Kyiv, Gaza, Bogor, Bangkok, London, Berlin, Savasleyka, Pyongyang, Riyadh, Bissau).
- **Bottom, full width:** ALSO TODAY — 37 more stories in two columns — plus a timeline strip and a sources footer.

Every card and ALSO item carries a literal [C] (confirmed), [R] (reported), or [CL] (claim) tag, defined in the footer legend: "[C] CONFIRMED · [R] REPORTED · [CL] CLAIM / 25 NOV EVENT". The Saudi ALSO item is tagged [CL] with its date marked ("Intercepts 25 Nov as attacks widen.") — the 2-missile Riyadh interception is a 25 Nov event. Kyiv is a pure-Kyiv card; Savasleyka appears only as its own ALSO item. All facts are from the verified 26 Nov 2026 canon (Reuters / AP / BBC / CNN / NPR / UKMTO / ONS / KCNA / FCC) plus web-verified items of the same day.

## Files

- `entry.png` — the rendered image (1024×1024, under 1 MiB).
- `gen.py` — Pillow renderer used at build time to draw `entry.png` from the story data. It asserts everything it draws: all strings measured with PIL font metrics (no truncation, no ellipsis), hero WHY-to-stat gap ≥ 6 px, the masthead divider at least 2 px below the date text, map label boxes pairwise disjoint and ≥ 9 px from every pin dot (r = 8), zero red pixels inside label boxes, 50 stories, 20 regions.
- `main.py` — the entrypoint. Stdlib-only (`os`, `shutil`, `hashlib`, `sys`): it copies `entry.png` to `os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png')`, checks the PNG magic bytes, and verifies the copy byte-for-byte with SHA-256.

## Run

```sh
python3 gen.py            # re-render entry.png (needs Pillow, build time only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # stdlib-only copy
```

## Verification

- `entry.png` SHA-256: `c43477101ac3a66b0615d6e7366cb240441556178663d25910735157649d94ec`
- `entry.png` size: `200882` bytes (limit 1048576)
- Dimensions: `1024×1024`
- Stories: `50` (3 heroes + 10 cards + 37 ALSO) · Regions: `20`
- `gen.py` self-checks: PASS (asserts 0 failed) · stdlib-venv sim of `main.py`: PASS (exit 0, SHA matches; venv without Pillow, repo copied read-only, different working directory, empty output directory)
