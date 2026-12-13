# From Visio to other tools

Start with the Visio drawing problem: moving parcel shapes should update a sleigh’s balance marker. Shape Data can hold mass and delivery order; ShapeSheet formulas can calculate moments from deck positions. This Visio approach is proposed and has not been implemented here.

Use [the balance experiment](../projects/006-dynamic-centre-of-gravity/README.md) as a small portability test. Start at −90 and +90 cm. Expect 0 cm, then +30 cm after A, then 0 cm after B.

| Approach | Where state might live | What to investigate |
|---|---|---|
| Visio | Shape Data and ShapeSheet | Derive deck coordinates from shape positions and expose the moment on each parcel. |
| draw.io + Python | Drawing IDs joined to SQLite rows | Move a shape, save and recompute. Measure the delay before the marker updates. |
| Inkscape + SVG | Object IDs and transforms | Convert group coordinates into deck units and regenerate the marker. |
| Access or an open form builder | Parcel rows and a query | Use a delivery form to change state and redraw the view. |
| Plain browser | Range inputs and a small calculation | Inspect the included HTML file and repeat offline. |

Only the browser version ships here. For a fair comparison, report what updates during dragging, what needs a refresh, what survives reopening and which files a reviewer can inspect. Use stable IDs when labels change.
