# Brand guidelines

Version 0.1. The visual direction is approved. The assets are provisional.

## Character

Recognisable, likeable, with character and a sense of humour, practical to use and consistent. Modern only after that. The company takes itself entirely seriously. Professional means good craftsmanship, not sterile seriousness.

Motto: *Centuries of tradition. Always looking forward.*

## The mark

A white reindeer pulling a sleigh with gifts, in a red circle.

- Keep the reindeer, sleigh and gifts recognisable. Preserve the silhouette.
- Red and white define the modern mark. Evergreen, parchment and gold support the heritage marks.
- Do not add a registered trademark symbol. Do not add a founding date; 1850 is the earliest seal, not the year the company was founded.

| Variant | File | Use |
|---|---|---|
| Primary | `docs/assets/logos/npl-primary.svg` | Default, with long shadow |
| Flat | `docs/assets/logos/npl-flat.svg` | Without shadow; small sizes, favicon for now |
| Outline | `docs/assets/logos/npl-outline.svg` | One colour |
| Monochrome | `docs/assets/logos/npl-monochrome.svg` | White on evergreen |
| Horizontal | `docs/assets/logos/npl-horizontal.svg` | Mark with name and tagline |
| Banner | `docs/assets/banners/npl-banner.svg` | GitHub and website header |
| Favicon | `docs/assets/icons/favicon.svg` (+ 32 and 180 px PNG) | Browser tab, app icon |

All are automated traces, made of straight segments. The round marks become illegible below about 32 px. The favicon uses the silhouette without the circle; at 16 px it is still only a white streak on red.

## Heritage marks

| Year | Name | Use |
|---|---|---|
| 1850 | The Founder’s Seal | Letters from the board |
| 1920 | The Industrial Emblem | Business stationery |
| 1950 | The Golden Age | Parcel labels |
| 1980 | The Corporate Standard | Freight labels, archive title blocks |
| 2026 | The Digital Identity | Everything digital |

Historical marks may coexist with the modern one. The heritage images are concepts, cropped from the design board, and not final logos.

## Colours

| Token | HEX | Use |
|---|---|---|
| christmas-red | `#E90812` | The mark; large text only on parchment |
| deep-red | `#B21009` | Mark shadow, headings |
| evergreen | `#234C38` | Heritage, links, dark panels |
| parchment | `#F5E9D3` | Heritage background |
| antique-gold | `#B49450` | Rules and ornaments |
| workshop-ink | `#303A38` | Body text |
| snow-white | `#FFFFFF` | Modern mark, light background |

Measured contrast ratios (WCAG 2 formula; AA needs 4.5 for body text, 3 for large text):

| Pair | Ratio | Verdict |
|---|---|---|
| workshop-ink on parchment | 9.8 | Body text |
| evergreen on parchment | 8.1 | Body text and links |
| deep-red on parchment | 5.9 | Text |
| christmas-red on parchment | 3.9 | Large text only |
| white on christmas-red | 4.7 | Text |
| white on deep-red | 7.1 | Text |
| white or parchment on evergreen | 9.7 / 8.1 | Text |
| antique-gold on parchment | 2.4 | Not for text |
| antique-gold on evergreen | 3.4 | Large text only |
| christmas-red on evergreen | 2.1 | Only as a filled shape, as in the banner |

## Typography

| Role | Typeface | Licence |
|---|---|---|
| Headings | Barlow Condensed Bold | SIL Open Font License |
| Mottos and slogans | Playfair Display Italic | SIL Open Font License |
| Body text | Inter Regular | SIL Open Font License |
| Technical data, ShapeSheet formulas | IBM Plex Mono | SIL Open Font License |

The fonts are not bundled. If a reader has them installed, they are used; otherwise each role falls back to a similar system font (condensed sans, system sans, Georgia, system monospace), defined in `brand-tokens.json`. The banner and horizontal logo use live text with the same effect. If exact rendering matters later, bundle the fonts in `docs/assets/fonts/` with their licence files, or convert the SVG text to paths.

## Workshop

No forced uniformity in workshop submissions. Official assets are curated separately.
