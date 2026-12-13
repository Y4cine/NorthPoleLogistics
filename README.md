# North Pole Logistics Inc.

![North Pole Logistics: global gift delivery. Centuries of tradition. Always looking forward.](docs/assets/banners/npl-banner.svg)

*A Visio workshop that opens every Christmas.*

> *Delivering joy at scale since before records began.*

North Pole Logistics Inc. is the world’s leading provider of overnight, chimney-native, last-mile gift fulfilment. We operate a single, globally distributed delivery window with zero tolerance for daylight.

Our mission is to empower every child with a seamless, end-to-end Christmas experience. Our vision is a world in which no stocking remains unleveraged.

**At a glance**

- **Headquarters:** 90° N, subject to ice drift
- **Delivery window:** one night, rolling westwards
- **Fleet:** one sleigh, several ambitions
- **Workforce:** elves, reindeer and one gentleman with an excellent memory
- **Primary energy source:** cookies
- **Customer satisfaction:** under review by the Independent Quality Office

**Our values**

- **Customer obsession.** We know whether you have been naughty or nice. A dashboard is in preparation.
- **Radical transparency.** Rudolph can see every reindeer’s duty hours. Everyone can see Rudolph.
- **Sustainability.** Coal deliveries are under review as part of our net-zero commitment. Management’s willingness to forgive is being assessed against available transport capacity.
- **Agility.** We pivot every year on 24 December. Westwards.

This season, the board is leveraging Microsoft Visio to unlock synergies between Dispatch, Packaging and Reindeer Resources. Every process will be visualised. Several will be understood.

> **From the office of Mrs Claus**
>
> Dispatch reports that the sleigh was perfectly balanced when it left the depot. It became unstable immediately after the first delivery.
>
> Engineering has suggested leaving all presents on board. We would welcome a second opinion.

*The press office now hands over to the people who actually draw things.*

## How did we end up running a logistics company?

It started with the Christmas challenge over at the [Visguy forum](https://visguy.com/vgforum/index.php?topic=10573). Wapperdude suggested making a Christmas greeting sparkle in Visio. One of us wondered what Santa would actually do with Visio if he had to run his company with it.

Picture a world map. Each town is a shape that knows its local time and how long the visit will take. Santa’s route is a connector. You grab a section of the route and drag it south. A forgotten town turns green. Three towns further west turn red: by the time Santa gets there, the children will be having breakfast. You asked a question with one movement of the mouse, and the drawing answered exactly where your decision has consequences.

Nobody has built that map yet. It is [one of our challenges](projects/001-global-delivery-route-planner/README.md).

Then things got out of hand, in the best sense. [Cookies](projects/011-cookie-consumption-simulator/README.md) make the pilot heavier as the cargo gets lighter. A full sleigh has to fly home, so one long zigzag becomes many missions, then a [fleet](projects/003-fleet-management/README.md), then a [reindeer roster](projects/004-reindeer-team-configurator/README.md). Somewhere along the way we found ourselves discussing whether Santa could afford to forgive more children, given the remaining capacity of his sleigh. A [wrapping template](projects/007-gift-wrapping-assistant/README.md) turned out to be something you could use the same evening. And the sparkling greeting came back as a [Christmas tree](projects/013-christmas-tree-dashboard/README.md) whose star stays dark while a single child is still waiting.

We were having far too much fun to pick just one idea. And we were coming up with Visio challenges much faster than we could build the drawings. So we opened a bigger workshop.

## Why does the sleigh tip after the first stop?

Remember Mrs Claus’s memo. Here is what happened.

The elves load the sleigh with care. One 10 kg parcel goes right at the back, the other right at the front, and the empty sleigh sits in between. The centre of gravity is exactly in the middle. The depot inspector signs off.

The first stop needs the parcel from the back. Santa takes it down the chimney and climbs back aboard. Nothing on the sleigh has moved, but the weight is now missing at the rear. The balance point jumps 30 cm forward, well outside the ±20 cm the reindeer will tolerate. (The limit is our invention. The reindeer insist on it.) Over the next rooftop the nose dips, and Santa finally understands what Engineering meant by leaving all presents on board.

So the real question is not whether the sleigh is balanced at the depot. It is whether it stays balanced at every stop, **in this delivery order**. Load the same parcels the other way round, or swap two stops, and you get a different flight. With two parcels you can check this in your head. With two hundred parcels and forty stops, nobody can. Anyone who has loaded a lorry, a pallet or an aircraft knows this problem from work.

Now picture it in Visio. Each parcel is a shape that knows its weight and its stop number. Drag a parcel along the deck and a marker shows the balance point moving with it. Step through the deliveries and watch the marker wander, until the sleigh turns red at the stop where it leaves the safe band. Then the questions get interesting. Which loading plan keeps the sleigh safe all night? Can the shapes work it out with ShapeSheet formulas alone, without VBA? Can a beginner see why?

The [brief and its browser prototype](projects/006-dynamic-centre-of-gravity/README.md) already do the arithmetic. The Visio drawing is still waiting for someone.

## Why Visio?

> **Don’t just ask “What if?” Drag it.**

Most tools turn data into a picture. Change the data and the picture follows. Visio also works the other way round. Drag a parcel and you have changed its position on the deck, which is data. Bend the route and you have changed the order of the towns. The drawing does not just show the state of the business. It is where you edit it.

Add ShapeSheet formulas and the shapes work out the consequences on the spot. The balance marker moves, a town turns red, a folding flap becomes too short. Shapes, Shape Data, formulas and control handles turn a drawing into a small user interface. It is built by the person who knows the problem, often without a line of code. A Visio drawing can be the solution, not just a picture of one. That is easy to miss if you only know Visio for flowcharts.

- **A shape can know things.** A reindeer keeps its name, its pull and the six hours it has already worked, whichever sleigh you put it in front of.
- **Geometry can be an input.** A parcel’s position is also its lever arm. Move it and you have changed a calculation without typing a number.
- **A connector can mean something.** A town’s predecessor sets its earliest arrival. Change the order and the roster changes.
- **A good trick travels.** Open the ShapeSheet of someone else’s shape, find the formula, understand the idea and use it somewhere its author never imagined.

ShapeSheet formulas, Shape Data, control handles, connectors, stencils and, where it helps, VBA: if that list makes you smile, you’re among friends.

## Bring a problem, or a trick

Why build any of this when you can ask an AI? Ask an AI for a diagram and you usually get a picture of your data. You rarely get a drawing you can grab and change. And much of what an AI knows about Visio came from people who once explained their tricks in public. For years, forums like Visguy were where that happened. Someone asked how, someone else opened the ShapeSheet and showed them. Today more questions go elsewhere, and many ask for a finished answer rather than the trick behind it. We’d like to keep the *how* alive, in drawings that anyone can open, take apart and learn from, with or without an AI at their side.

Some ideas start with a problem we’d love to solve. Others start with a clever ShapeSheet formula and a nagging question: what on earth could we use it for? Both are welcome here.

A good question is already a contribution. Can you do it with a single shape? In an old Visio version? So that a beginner understands it in five minutes? You can pose the question and leave it for someone else to solve. If three people solve the same problem, we’d like to keep all three answers. A well-described failed experiment can save the next person an afternoon.

Our favourite outcome is someone opening a Christmas drawing in December and borrowing a trick from it for a factory layout in March.

**[Browse the 24 challenges](projects/README.md)** · [Find a technique](projects/techniques.md) · [Bring an idea](CONTRIBUTING.md)

## Start with one drawing

| Challenge | First Visio experiment |
|---|---|
| [Christmas Greeting](projects/018-christmas-greeting/README.md) | Draw a greeting and let a Shape Data value change a letter’s appearance. |
| [Dynamic Centre of Gravity](projects/006-dynamic-centre-of-gravity/README.md) | Move two parcel shapes along a sleigh and calculate the balance point. |
| [Gift Wrapping Assistant](projects/007-gift-wrapping-assistant/README.md) | Enter a box’s dimensions and let the drawing calculate a wrapping outline. |
| [Global Delivery Route Planner](projects/001-global-delivery-route-planner/README.md) | Draw a route past five towns and investigate how their positions determine arrival times. |

And if all you want is to build the most sparkling letter in the world, please do. A Christmas greeting is a full contribution, and one letter that reacts to one value is a fine start. You do not need to build the whole department.

## What is available now?

So far, the ideas are well ahead of the drawings. The repository contains **24 briefs and one browser prototype**. It does **not yet contain a Visio drawing or stencil**. Each brief includes a proposed Visio starting point; these are invitations to experiment, not tested implementations. The first Visio drawing here could be yours.

For a preview of the balance problem, download the repository and open `projects/006-dynamic-centre-of-gravity/balance.html` in a browser. Press **Deliver A** and watch the balance marker move. This prototype illustrates the calculation that a Visio version could use. It is not a Visio file.

## Beyond Visio

The Visio idea is the driver here, not Visio itself. If following an idea takes you all the way out of Visio, take it there. Build the sleigh in the ShapeSheet, with VBA, in draw.io with SQLite behind it, in Inkscape or in a browser. Then compare. Does the marker move while you drag the parcel, when you release it, or only after you run a script? Where does the rule live, and can the next person find and change it? What happens when you copy the parcel?

You’re welcome without owning Visio, and nobody owes us a Visio port. [Compare approaches](docs/tools.md), then come back and show us what you found.

## A company that keeps growing

Over the years, the Visguy community has tried more than once to find a good way of keeping what it knows. Most of it was never written in a manual. It lives in forum threads, in drawings on someone’s hard drive and in the heads of the people who once found the trick. Collecting old threads has never quite worked. Building something together might.

A company is a good frame for that, because a real company needs almost every kind of drawing Visio can make. It needs routes, rosters, organisation charts, floor plans, network diagrams, process flows, P&IDs and dashboards. Each [department of North Pole Logistics](docs/company.md) stands for a field of Visio applications, and every volunteer may found another one.

So the company grows one drawing at a time. A challenge adds a question, a solution adds an answer and a second solution adds a comparison. A well-described failure saves someone an afternoon. A trick from an old forum thread, rebuilt and explained, gets a page in the [company handbook](handbook/README.md). We’re building the archive by enjoying the building, and that includes the founder. If we keep at it, it will become the handbook we wished we’d had.

## Join in

The forum is still where we meet. Show your work, ask for help and argue about reindeer in the [Visguy forum thread](https://visguy.com/vgforum/index.php?topic=10573). A forum post can stay there, and a link is enough. This repository is the extra workshop, where larger files, sources and second solutions stay findable next December. Whatever you share here or in the forum is shared with the community. Link the post you build on and credit its author.

AI is welcome at the workbench, and so is working without it. This project was itself developed with AI help. Tell us briefly what the AI suggested, which mistake you spotted the first time you dragged something, and what you actually tested. [How to contribute](CONTRIBUTING.md) · [Suggest a trick for the handbook](handbook/README.md).

[Meet the company](docs/company.md) · [Company world](company/README.md) · [Branding workshop](branding/workshop/README.md) · [Roadmap](ROADMAP.md) · [Community](CODE_OF_CONDUCT.md) · [Reuse](LICENSE.md)

Independent community project inspired by the Visguy Christmas challenge. The founder supplied the concept and examples. AI helped develop the briefs, documentation and browser prototype, make the Visio starting point explicit, and retell the founding story from the founder’s notes. The provisional logo family and design board were developed with ChatGPT.
