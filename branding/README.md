# Branding

North Pole Logistics needs a face: a logo family, a banner and a few colours. Branding is a side project of the workshop, not its purpose. The Visio challenges come first.

**Status:** version 0.1. The visual direction is approved; the logo files are provisional traces. See [IMPLEMENTATION-STATUS.md](IMPLEMENTATION-STATUS.md).

![North Pole Logistics banner](../docs/assets/banners/npl-banner.svg)

## Idea

*Centuries of tradition. Always looking forward.* The company has a grown corporate identity with one mark per epoch (1850, 1920, 1950, 1980, 2026). The logos are developed in that order, rather than ageing a modern logo artificially. Older marks stay in service where they belong. The history is told on the [company history page](../docs/company/history.html), clearly marked as fiction.

## Where things live

| Path | What it holds |
|---|---|
| [brand-tokens.json](brand-tokens.json) | Colours and fonts, machine-readable. The single source for the CSS and for later tool palettes. |
| [brand-guidelines.md](brand-guidelines.md) | Rules for the mark, colours and typefaces |
| [references/](references/brand-board-draft-01.png) | The approved design board. Reference only; some text on it is superseded. |
| [tools/build_tokens.py](tools/build_tokens.py) | Writes `docs/assets/css/tokens.css` from the JSON file |
| [workshop/](workshop/README.md) | Open challenges, starting with [From Pixels to Shapes](workshop/challenge-001-from-pixels-to-shapes/README.md), and editable sources |
| [../docs/](../docs/index.html) | The website (GitHub Pages) |
| [../docs/assets/](../docs/assets/README.md) | Published, approved assets and their register |

## Changing a colour

1. Edit `brand-tokens.json`.
2. Run `python3 branding/tools/build_tokens.py` (Python 3, standard library only).
3. Commit both the JSON file and the regenerated `docs/assets/css/tokens.css`.

## Publishing an asset

1. The asset is developed in the workshop, with its source.
2. A maintainer approves it.
3. The exported file goes into the matching folder of `docs/assets/` and gets a row in the [asset register](../docs/assets/README.md).
