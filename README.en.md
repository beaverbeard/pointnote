# PointNote

[Русский](README.md) · English

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/pointnote-dark.png">
  <img src="docs/brand/pointnote-light.png" alt="PointNote. Two overlapping slides and the skill name." width="1280">
</picture>

**PointNote is an AI agent skill for making presentations.** It helps turn a brief into a story, build slides, redesign an existing deck from a visual reference, and prepare a talk. It draws on the course *The Art of Presenting Ideas*.

**PointNote includes a slide copy editing pass from [Megatext](https://github.com/beaverbeard/megatext).** It helps write specific headlines and captions, cut repetition, preserve facts, and decide what belongs on the slide or in the talk. For help writing Russian-language posts, emails, or articles, install Megatext separately.

**PointNote includes [Sloposkop](https://github.com/beaverbeard/sloposkop).** It checks draft slides and the final export for visual AI slop. It flags conclusions buried in identical tiles, charts that exaggerate growth, and caveats lost in export. To review websites, interfaces, illustrations, and other visual work, install Sloposkop separately.

- **Prevent** — “Before designing the slides, identify a likely generic choice, propose a visual direction, and say what to check on the first render.”
- **Detect** — “Show me where the layout obscures the conclusion. Leave the file untouched.”
- **Fix** — “Clean up visual AI slop. Keep the approved copy, numbers and brand colors. Check the export and show what changed.”

PointNote can annotate a copy of the slide during review. When creating a deck, it can compare typefaces on real copy and check how illustrations and distinctive visual choices work across the sequence.

[English field guide](references/sloposkop/references/english.md) · [Before and after](https://beaverbeard.github.io/sloposkop/en.html#n6) · [Updates](tools/README.md)

## What you can ask for

| Task | What you get |
|---|---|
| Build a deck from a brief | A sequence in which each slide has a clear job, followed by a visual direction and a file you can present if the agent supports your requested format. |
| Review or revise an existing deck | Feedback tied to specific slides, with an explanation and a practical fix. Ask for revisions to get an updated file. |
| Design slides from approved content | Visual prototypes and a redesigned deck that preserves approved copy, data, and slide order. [Design-only mode (Russian)](references/design-only.md) |
| Prepare a talk | Speaker notes, transitions, estimated timing, and questions for rehearsal. |
| Create a social media carousel | A sequence of cards with a shared visual direction, checked at phone size and exported in order. [Carousel mode (Russian)](references/carousel.md) |

## How PointNote approaches design

PointNote works best when you give it a visual reference. The easiest way to get started is to search for [presentation design on Pinterest](https://www.pinterest.com/search/pins/?q=presentation%20design) and attach one or two screenshots you like. If a particular detail appeals to you, name it. It could be the scale of the headings, the grid, the palette, or the way the photos are used.

> Use PointNote to redesign these slides with the attached reference. Use its typography, composition, and approach to photography. Preserve the copy, facts, and slide order. Test the direction on the title slide and the densest slide, then build the full deck.

1. Find a visual idea in the subject and source material. When you provide a brand guide or references, PointNote takes their typography, color, and composition into account.
2. Try the direction on several slide types, such as a title slide, a chart, and a dense decision slide. Each tests a different part of the design.
3. Build the deck and review the actual export with the [22-point visual checklist](references/design-stoplist.md). It covers generic layouts, weak grouping, unreadable text, misleading data, and image artifacts.

Output formats depend on the agent's tools. If someone will edit the slides, ask for PPTX and specify which elements need to remain editable. For presenting or reading, you can ask for PDF or HTML.

You can also ask for a dedicated [spacing and alignment review (Russian)](references/spacing-audit.md). PointNote compares margins, alignment, and gaps across similar slide layouts and points out what to fix.

Slides are built without running headers, footers, slide numbers, or decorative edge bands by default. Ask for these elements if you want them.

PointNote can [develop and check color palettes](references/color.md), including options informed by current trends, and [review reading order and navigation](references/presentation-interface.md) for slide decks. The detailed guides are in Russian.

## Examples

### A social media carousel

> Use PointNote to turn this material into an Instagram carousel. Show a concrete example on the second card, check legibility at phone size, and deliver PNGs in order. Preserve the figures and caveats.

![Six cards about how the starting point of a chart axis changes the perceived increase from 100 to 104. Card text is in Russian.](docs/examples/carousel-scale.jpg)

[Brief, storyboard, and caption (Russian)](references/carousel-example.md) · [Platform formats and sources (Russian)](references/carousel-sources.md)

### Three palettes for the same deck

The same night bus slides in three palettes. Left to right: night transit signage, cool blue and wasabi inspired by Pinterest Palette, and purple and red inspired by Royalberry.

![The night bus title, chart, and decision slides in three color palettes. The slide text is in Russian.](assets/night-bus-palettes.jpg)

The first wasabi green had **2.97:1** contrast on the blue background. Darkening the green brought it to **6.04:1**. The chart keeps direct labels on the bars in every version. [Palettes, contrast measurements, and sources (Russian)](references/color.md#пример-на-ночном-автобусе).

### One slide for a talk and a handout

During the talk, the speaker explains why the late service is proposed and how the pilot will be evaluated. The PDF handout puts the success measure, data and caveat on the slide for people reading on their own.

![A slide for a talk on the left. The handout version adds the pilot's success measure and data caveat on the right. The slide text is in Russian.](docs/examples/reading-modes-example.jpg)

[Reading order, transitions, and navigation (Russian)](references/presentation-interface.md).

### One deck, three references

We started with a plain four-slide presentation about Rodion Skryabin. After approving the content, we gave PointNote three visual references and asked for a separate treatment based on each one.

![Four covers with the same text: a plain slide, blue paper collage, red-and-black typography, and a mountain scene at dusk.](assets/reference-design-covers.jpg)

1. [Baseline](assets/reference-design-1.jpg) with running headers, footers, and slide numbers.
2. [Blue collage](assets/reference-design-2.jpg) with torn paper and black-and-white photography.
3. [Red-and-black typography](assets/reference-design-3.jpg) with oversized condensed headlines.
4. [Storybook photography](assets/reference-design-4.jpg) with dusk landscapes and arched photographs.

Each link shows all four slides. [Design notes and photo credits (Russian)](references/reference-design-example.md).

### Design from approved content

PointNote tests two visual directions on the title slide, an evidence slide, and the most demanding slide. It then applies the chosen direction across the deck.

“Here are five approved slides. Keep the copy, numbers, and slide order. Show two design directions on the title, comparison, and decision slides. Then design the full deck.” [Five-slide example (Russian)](references/design-only-example.md).

### Before and after

In each pair, the original slide on the left has a running header, a slide number, and a footer. The PointNote revision on the right leaves the edges clear. The “Before” and “After” labels sit outside the slides.

#### Night bus: before and after

![Before: the decision slide is split into separate zones. After: a transit line connects the conditions.](assets/night-bus-before-after.jpg)

Both versions present the same pilot. On the left, the oversized number, conditions, and takeaway compete for attention. On the right, the duration moves into the heading, while a transit line connects the route, departure time, and success measure. The opening slide uses the same visual device. [Three-slide sequence](assets/night-bus-a.jpg)

#### School crossing

![Before: three text cards. After: a diagram shows where the fence blocks the view of the crossing.](assets/school-crossing-before-after.jpg)

The diagram shows where the fence interrupts the sightline. It makes clear what to check on site after moving the fence.

#### Queue before a screening

![Before: two cards list finish times. After: two bars on the same timeline show the deadline.](assets/venue-queue-before-after.jpg)

The deadline is visible on the shared timeline. In the example calculation, one check-in desk finishes five minutes after the screening starts. Two desks finish five minutes before it starts.

#### Sauce label

![Before: label requirements listed as text. After: two mockups side by side show the new reading order.](assets/sauce-label-before-after.jpg)

The mockups show what catches the eye first. In the revised label, the product name is larger than the brand name, with the flavor and weight below it. [Design notes (Russian)](references/design-example.md).

## Slide copy and speaker notes

PointNote now includes a [slide copy editing pass (Russian)](references/slide-copy.md) inspired by Megatext. It helps write specific headlines, cut repetition, decide what belongs on screen or in speaker notes, and preserve numbers, sources, and caveats.

For deeper Russian-language editing, voice work, or a dedicated fact-check, you can also use Megatext. PointNote handles the basic slide copy pass on its own.

## Getting started

1. Download `pointnote.zip` from [Releases](https://github.com/beaverbeard/pointnote/releases).
2. Extract the `pointnote` folder into your personal skills directory. For BB, use `~/.bb/skills/pointnote`. For Codex, use `~/.codex/skills/pointnote`. To upgrade, replace the entire folder.
3. Start a new conversation. In BB, type `/pointnote`, choose the skill from the suggestions, and add your brief. In Codex, invoke `$pointnote` in your request.

**Create.** “Use PointNote to build an editable seven-slide deck from this brief for project leads. Show where we are now and what decision we need. Review the exported PDF.”

**Redesign from a reference.** “Use PointNote to redesign these four slides using the attached reference. Keep the approved copy, figures, and slide order. Deliver an editable PPTX and a PDF exported from it.” [See the same deck redesigned from three references](references/reference-design-example.md).

**Review.** “Use PointNote to review this conference deck. Give me the slide number, what makes it hard to read from the back of the room, and what you'd change. Leave the source file untouched.”

**Rehearse.** “Use PointNote to prepare notes for a seven-minute talk. Show me how to move between sections and what to cut if I run short on time.”

You can start with the [worked example](references/worked-example.md). The detailed guides and examples are currently in Russian.

## Feedback

[Open an issue](https://github.com/beaverbeard/pointnote/issues/new) with the agent you used, your request, and what you had to fix. If the problem is on a particular slide, include an anonymized example you can share publicly.

[Skill instructions and reference guides](SKILL.md)

## The riidaktor newsletter

In riidaktor, our Russian-language newsletter, we explore how to write and edit with AI. Learn to give agents clearer briefs, retain your own voice, and check facts.

[Subscribe to the newsletter →](https://redaktozavr.ru/rAIdactor?utm_source=skills)

## License

The project is licensed under the [MIT License](LICENSE). See the [third-party notice](NOTICE.md) for photographs used in the examples.
