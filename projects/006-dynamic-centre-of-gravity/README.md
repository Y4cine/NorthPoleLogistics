# NPL-006 · Dynamic Centre of Gravity

Fleet / Browser experiment / Geometry

Move parcels along a sleigh. Slide through the delivery sequence and watch the balance point.

## Try this

Unload one of two equal parcels at opposite ends. The marker must shift towards the remaining parcel.

> Can a perfectly balanced departure hide a bad second stop?

## Try the dispatch desk
Open [balance.html](balance.html) locally in a browser. Drag the parcels or use the arrow keys on their sliders. Advance one delivery. The two parcels weigh the same, yet moving them changes the result.

The empty sled weighs 20 kg at x = 0. Compute Σ(m × x) / Σm for all items aboard, including the sled. Coordinates are centimetres along the deck. The ±20 cm band is an invented game rule. This one-dimensional example ignores width, stacking and flight dynamics.

## Start in Visio

Draw a sleigh deck and two parcel shapes in Visio. Store parcel mass and delivery order in Shape Data. Use positions along the deck to calculate moments in the ShapeSheet, then drive a separate balance marker from the combined result. Establish a shared origin and units before adding a delivery-step control. The browser prototype below is a reference for the expected calculation; a Visio implementation is still to be built.

This is a proposed approach, not a tested Visio implementation. Alternative tools are welcome; describe how your version relates to this drawing problem.

[All projects](../README.md) · [Contribute](../../CONTRIBUTING.md)
