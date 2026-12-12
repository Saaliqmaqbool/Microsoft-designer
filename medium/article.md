# Medium story: Microsoft Designer, redesigned

## Publishing settings

- **Title:** We Redesigned Microsoft Designer So You Only Pay for What You Keep
- **Subtitle:** A UX case study and working Fluent 2 prototype for Microsoft's AI image creator
- **Featured image:** 01-cover.jpg
- **Topics (Medium allows 5):** UX Design, Product Design, Case Study, Artificial Intelligence, Microsoft
- **SEO title (Story settings → SEO, under 60 characters):** Microsoft Designer Redesign: A Fluent 2 UX Case Study
- **SEO description (under 156 characters):** A UX case study and live Fluent 2 prototype that redesigns Microsoft Designer: free previews, one credit to keep a design, nothing charged for failures.
- **Canonical link:** leave blank unless this story is published somewhere else first.
- **Publication:** UX Collective or Bootcamp accept case studies like this. Submit after posting as a draft.

Each `[Image: …]` line is where an image from this folder goes. Drag the file into Medium at that spot. Type each caption under its image.

---

# We Redesigned Microsoft Designer So You Only Pay for What You Keep

## A UX case study and working Fluent 2 prototype for Microsoft's AI image creator

[Image: 01-cover.jpg]

Microsoft Designer charges a credit before you can see whether a look works. If the preview fails, or the safety filter blocks a word, the credit is still gone. Free accounts get 15 a month, shared across Designer, PowerPoint, Word and Paint.

My co-designer Faizan and I spent December working out what a fairer version would look like. We built it as a working prototype on Fluent 2, Microsoft's own design system. This is how we got there.

**Roles.** Faizan led the research, the review of Microsoft's documentation and licensing, and the logic for credits and AI errors. I led the Fluent 2 visual design, every screen, 86 templates and the interactive prototype.

[Image: 03-before-and-after.gif]
*Today's create screen and our redesign.*

## The short version

Designer charges before you can judge the result, and charges again when the AI misses. Our answer is four free previews per prompt, one credit to keep a design, and no charge at all for anything that fails or gets blocked.

[Image: 04-the-flow-in-18-seconds.gif]
*The whole flow, recorded in the prototype: pick an idea, preview free, keep one, cut it out.*

## A pro tool with a hobby licence

Designer's templates, social sizes and brand kits pitch it at small businesses. Its own FAQ says something else: "Designer is licensed for personal, non-commercial use with your Microsoft account."

Microsoft's product page explains the meter. A credit is deducted each time you use Designer's AI features, and the balance is shared with Copilot in other apps. Official brand kits sit behind a Microsoft Copilot Premium licence. Deleted projects can't be recovered, because there's no recycle bin.

That leaves people like Lucia, the bakery owner we designed for, stuck between consumer Designer and enterprise Copilot. She makes a sale post on a Friday night and doesn't want to watch a counter while she does it.

## What people actually complain about

Faizan read more than 60 app store reviews, Microsoft Q&A posts, Reddit threads and Windows Central articles. Nine complaints kept coming back, and they fell into three groups: money, reliability and trust.

[Image: 05-research-board.jpg]
*Nine problems, each with a real quote and the fix we built.*

A few in users' own words:

> "All it gives me is a white and plain output." Google Play review

> "This number is not displayed in Microsoft Designer." r/imagecreator, Reddit

> "Good when it actually generates an image which is about 1 in 10." Google Play review

We held ourselves to one rule: build only what at least one real person asked for.

## What we threw away

Our first version had a four-step wizard, glass blobs behind the prompt box and a Ctrl K badge. The wizard made a design tool feel like a form. The glass pulled your eye off the results, and the badge meant nothing on a phone. We cut all three and moved Studio out of the side rail, which went from eight items to six.

[Image: 06-first-version-vs-second.jpg]
*Version one, left, and version two.*

## Decision 1: should seeing a look cost a credit?

We could have added a cheaper draft tier, but that's two prices to learn. We went the other way. Previews are free, and you pay one credit only when you keep a design.

You can pin up to three styles before you type. You get up to 40 free previews a day, and Undo hands the credit back if you change your mind. Resizing is free too, and the layers reflow to the new shape.

[Image: 07-free-previews.gif]
*Pinning styles and previewing four designs, all free.*

Free previews still cost Microsoft compute, so we wrote down how we'd set the daily cap. The daily preview cost is active users × previews per session × cost per preview, reduced by the share that templates and the cache serve. That gets weighed against the lift in 30-day retention and in Microsoft 365 Personal and Family upgrades. Our cap of 40 is a placeholder until real usage data exists.

## Decision 2: what happens when the AI says no?

Better error messages alone would still charge people for misses. We made failures free instead. A risky word gets flagged while you type, with a safer swap offered. A blocked or broken preview says what happened, shows "Nothing charged" and offers a free retry. Every credit spent appears in a history you can open from the header.

[Image: 09-when-the-ai-fails.gif]
*A flagged word gets a safer swap. A blocked preview costs nothing.*

We checked this against Microsoft's own Guidelines for Human-AI Interaction:

- **G1, make clear what the system can do:** the Look menu shows every style before you name one.
- **G2, make clear how well it can do it:** a queue shows your place and the wait.
- **G9, support efficient correction:** safer words, free retries, the erase brush and Undo.
- **G10, scope services when in doubt:** risky words get flagged as you type.
- **G11, make clear why it did what it did:** a blocked tile names the word that tripped the filter.

Content Credentials (C2PA) on exported images are in the spec but not built yet.

## Decision 3: wizard or workspace?

A guided wizard is easy to follow the first time and slow every time after. We built a workspace instead: a six-item rail, Studio with real layers, and a bridge into the Microsoft 365 apps people already pay for. A design can go into PowerPoint as editable layers, into Word as an image or cover, or into Outlook as a newsletter header. One brand kit and one credit balance follow you across all of them.

[Image: 10-one-workspace-across-microsoft-365.jpg]
*What you make in Designer drops into the apps you already use.*

## The system behind it

The prototype has 86 templates built from layers, 17 open fonts that preview in your own headline, free background removal with a sticker edge, and a weekly Open Call brief for the community.

[Image: 11-the-system-behind-it.jpg]

## Accessibility

We set the targets first and checked them in the build:

- Body text contrast is 15.5:1, secondary text 6.2:1 and the brand colour 6.6:1. Dark mode keeps them above 6:1.
- The layout reflows at 320 px, which is 400% zoom, with no sideways scrolling.
- Tabs work with the arrow keys, and Esc closes popovers.
- Icon-only buttons are labelled, and we checked them with axe.
- Reduced motion stops the loops, and every moving card can be paused.

## How we'd know it worked

We wrote the targets before collecting any data. Credits spent per design kept should sit close to one. Failed or blocked images that cost a credit should be zero. Weekly keepers should go up, and posts about credits or lost work should go down.

The next step is a usability test with five shop owners. Each makes one sale post in today's Designer and one in the prototype, in alternating order. We haven't run it yet, and we'll share the results when we do.

## What we still don't know

How many free previews Microsoft can afford per person is the big open question. So is how many people would switch to Microsoft 365 Personal or Family once their brand kit follows them there. Both need real usage data from inside Microsoft.

## Try it

The prototype runs in the browser. It's desktop-first, so open it on a laptop or desktop: https://microsoftdesigner-portfolio-da15.vercel.app/prototype/

[Image: 12-try-the-prototype.jpg]

If you work on Designer, Copilot or Microsoft 365 design, we'd love 15 minutes of critique on what internal constraints we missed.

*This is an unofficial concept by Saaliq Maqbool and Faizan. It isn't affiliated with or endorsed by Microsoft. We checked the Microsoft quotes on support.microsoft.com and microsoft.com on 10 December 2026.*
