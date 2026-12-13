# 001 · Global Delivery Route Planner

Dispatch / Concept / Paths

Bend a route near a town. Let the town calculate its own arrival time.

## Try this

Add a 12-minute stop. Every later arrival on that flight should move by 12 minutes.

> On a return pass, which visit counts?

## Five-town experiment
Use [the fictional stops](stops.csv). Start at 20:00 UTC on 24 December, fly one map unit per minute and follow A → B → C → D → E. Accumulate service minutes after each arrival. B is due at 20:16 UTC. Keep dates when adding offsets.

In Visio, investigate DISTTOPATH for coverage, NEARESTPOINTONPATH for ordering and PATHLENGTH for travel. These are candidates to test. Check coordinate frames, self-crossings and ties. Rebuild predecessor links when membership or order changes. In an open implementation, project each point onto each polyline segment and accumulate arc length. Keep mission IDs separate when returning to the pole.

## Start in Visio

Draw five town shapes and a route in Visio. Keep stop duration in Shape Data and investigate how a town’s position along the route could determine its arrival time. Begin with the five-town experiment below before attempting a world map.

This is a proposed approach, not a tested Visio implementation. Alternative tools are welcome; describe how your version relates to this drawing problem.

For the underlying assumptions regarding global coverage and participation, please refer to [*A World as We Wish It to Be*](../../company/a-world-as-we-wish-it-to-be.md).

[All projects](../README.md) · [Contribute](../../CONTRIBUTING.md)
