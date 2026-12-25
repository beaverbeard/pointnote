# PointNote

[Русский](README.md) · English

![PointNote wordmark next to two overlapping slide cards](assets/pointnote-cover.jpg)

PointNote is an AI agent skill for building presentations. Give it a brief, a draft, or an existing deck. It helps shape the story, find a visual direction, build the slides, and review the exported result. It draws on the course *The Art of Presenting Ideas*.

## What you can ask for

| Task | What you get |
|---|---|
| Build a deck from a brief | A sequence in which each slide has a clear job, followed by a visual direction and a file you can present if the agent supports your requested format. |
| Review or revise an existing deck | Feedback tied to specific slides, with an explanation and a practical fix. Ask for revisions to get an updated file. |
| Prepare a talk | Speaker notes, transitions, estimated timing, and questions for rehearsal. |

## How PointNote approaches design

1. Find a visual idea in the subject and source material. When you provide a brand guide or references, PointNote takes their typography, color, and composition into account.
2. Try the direction on several slide types, such as a title slide, a chart, and a dense decision slide. Each tests a different part of the design.
3. Build the deck and review the actual export with the [22-point visual checklist](references/design-stoplist.md). It covers generic layouts, weak grouping, unreadable text, misleading data, and image artifacts.

Output formats depend on the agent's tools. If someone will edit the slides, ask for PPTX and specify which elements need to remain editable. For presenting or reading, you can ask for PDF or HTML.

You can also ask for a dedicated [spacing and alignment review (Russian)](references/spacing-audit.md). PointNote compares margins, alignment, and gaps across similar slide layouts and points out what to fix.

Slides are built without running headers, footers, slide numbers, or decorative edge bands by default. Ask for these elements if you want them.

## Examples

In each pair, the original slide on the left has a running header, a slide number, and a footer. The PointNote revision on the right leaves the edges clear. The “Before” and “After” labels sit outside the slides.

### Night bus: before and after

![Before: the decision slide is split into separate zones. After: a transit line connects the conditions.](assets/night-bus-before-after.jpg)

Both versions present the same pilot. On the left, the oversized number, conditions, and takeaway compete for attention. On the right, the duration moves into the heading, while a transit line connects the route, departure time, and success measure. The opening slide uses the same visual device. [Three-slide sequence](assets/night-bus-a.jpg)

### School crossing

![Before: three text cards. After: a diagram shows where the fence blocks the view of the crossing.](assets/school-crossing-before-after.jpg)

The diagram shows where the fence interrupts the sightline. It makes clear what to check on site after moving the fence.

### Queue before a screening

![Before: two cards list finish times. After: two bars on the same timeline show the deadline.](assets/venue-queue-before-after.jpg)

The deadline is visible on the shared timeline. In the example calculation, one check-in desk finishes five minutes after the screening starts. Two desks finish five minutes before it starts.

### Sauce label

![Before: label requirements listed as text. After: two mockups side by side show the new reading order.](assets/sauce-label-before-after.jpg)

The mockups show what catches the eye first. In the revised label, the product name is larger than the brand name, with the flavor and weight below it. [Design notes (Russian)](references/design-example.md).

## Slide copy and speaker notes

For Russian-language writing, use [Megatext](https://github.com/beaverbeard/megatext) to turn notes into a talk, edit slide copy, or check facts. PointNote helps map that material to slides and connect it to what the speaker says.

## Getting started

1. Download `pointnote.zip` from [Releases](https://github.com/beaverbeard/pointnote/releases).
2. Extract the `pointnote` folder into your personal skills directory. For BB, use `~/.bb/skills/pointnote`. For Codex, use `~/.codex/skills/pointnote`.
3. Start a new conversation and mention PointNote in your request.

**Create.** “Use PointNote to build an editable seven-slide deck from this brief for project leads. Show where we are now and what decision we need. Review the exported PDF.”

**Review.** “Use PointNote to review this conference deck. Give me the slide number, what makes it hard to read from the back of the room, and what you'd change.”

**Rehearse.** “Use PointNote to prepare notes for a seven-minute talk. Show me how to move between sections and what to cut if I run short on time.”

You can start with the [worked example](references/worked-example.md). The detailed guides and examples are currently in Russian.

## Feedback

[Open an issue](https://github.com/beaverbeard/pointnote/issues/new) with the agent you used, your request, and what you had to fix. If the problem is on a particular slide, include an anonymized example you can share publicly.

[Skill instructions and reference guides](SKILL.md)
