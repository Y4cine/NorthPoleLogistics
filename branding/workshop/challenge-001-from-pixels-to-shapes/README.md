# Branding challenge 001 · From Pixels to Shapes

The board has approved a logo. Unfortunately, it is a picture.

![Reference: red circle with a white reindeer, sleigh and gifts](visual-reference-001.png)

Our current mark is an automated trace of this raster image: [npl-flat.svg](../../../docs/assets/logos/npl-flat.svg). It works, but it consists of 17 polygons with about 560 straight line segments and not a single curve. Nobody can edit an antler.

**Recreate the reindeer, sleigh and gifts as an elegant, editable vector drawing.**

## Where to start

Visio is the workshop's starting point. Other tools are just as welcome, and comparisons are better still.

- **Visio.** Draw the silhouette with Bézier or NURBS curves, or build it from a few simple shapes and operations (union, fragment, subtract). Could Shape Data or a control handle set the length of the long shadow, the number of gifts or the colour variant? Can the shadow be clipped to the circle with ShapeSheet geometry? These are open questions; nobody has built it yet.
- **Inkscape, draw.io, other editors.** Redraw by hand or simplify the trace, then compare path counts.
- **Code.** SVG by hand, Python, or whatever generates paths you can read.

Things worth exploring: Bézier geometry, ShapeSheet parameters, clipping the long shadow, the four colour variants (primary, flat, outline, monochrome) and SVG export.

## What to compare

- **Fidelity.** How close is it to the reference?
- **Editability.** Can the next person move an antler without redrawing the reindeer?
- **Small sizes.** Is it still a reindeer at 32 px? At 16 px, today's trace is a red dot.

The starter trace is a baseline, not the answer.

## How to submit

Make a folder here, for example `challenge-001-from-pixels-to-shapes/my-visio-reindeer/`, with:

- the source file (`.vsdx`, `.svg`, `.drawio`, script…)
- a preview image
- a short README: tool and version, your approach, what you tested, and what an AI contributed

Experimental submissions do not need to become official assets. A maintainer may pick one for the [published logos](../../../docs/assets/README.md); the source stays here, with credit.

## Rights

The reference image was generated with ChatGPT for this project. It is shared under the [project terms](../../../LICENSE.md) like the rest of the branding.
