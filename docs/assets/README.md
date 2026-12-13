# Published assets

This folder is the one place for assets that the website, the READMEs and later templates use. Editable sources and references stay in [branding/](../../branding/README.md) and its workshop. Nothing here is copied elsewhere; link to it instead.

| Folder | Contents |
|---|---|
| `css/` | `tokens.css` (generated, do not edit), `base.css`, `heritage.css` |
| `logos/` | The 2026 logo family |
| `banners/` | GitHub and website banners |
| `heritage/` | Concepts for the historical marks |
| `icons/` | Favicon (SVG, 32 px and 180 px PNG) |
| `illustrations/` | Illustrations (none yet) |
| `fonts/` | Freely licensed fonts with their licence files (none yet) |

Empty folders are created with their first asset.

## Register

Add a row for every published file. Starter kit v0.1 was generated with ChatGPT in a separate design discussion on 13 December 2026, including the raster reference it was traced from. The maintainer confirmed that nothing was taken from elsewhere and approved the visual direction.

| File | What it is | Source | Status |
|---|---|---|---|
| `logos/npl-primary.svg` | 2026 mark, long shadow | Starter kit v0.1, automated polygon trace of a generated raster reference | Provisional |
| `logos/npl-flat.svg` | 2026 mark, no shadow | as above | as above |
| `logos/npl-outline.svg` | 2026 mark, one colour | as above | as above |
| `logos/npl-monochrome.svg` | 2026 mark, white on evergreen | as above | as above |
| `logos/npl-horizontal.svg` | Mark with name and tagline, live text | as above | as above; fonts not bundled |
| `banners/npl-banner.svg` | Banner, live text | as above | as above; fonts not bundled |
| `heritage/npl-1850-concept.png` | 1850 seal concept | Starter kit v0.1, crop of the design board | Concept, not a final logo |
| `heritage/npl-1920-concept.png` | 1920 emblem concept | as above | as above |
| `heritage/npl-1950-concept.png` | 1950 retro mark concept | as above | as above |
| `heritage/npl-1980-concept.png` | 1980 corporate mark concept | as above; registered trademark symbol painted out by Claude | as above |
| `icons/favicon.svg`, `favicon-32.png`, `favicon-180.png` | Favicon: the flat mark's silhouette, enlarged on a rounded red square | Made by Claude from `logos/npl-flat.svg` | Provisional |

## Paths

The site is served as a project page under `/NorthPoleLogistics/`. Use relative paths in HTML and CSS (`../assets/css/base.css`), never paths that start with `/`. In a repository README, reference an image by its repository path, for example `docs/assets/banners/npl-banner.svg`.
