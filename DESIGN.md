# Design and content direction

## Current layout (December 2026)

Owner wants visitors to see the two builders working with AI agents, and asked
for something very creative (diagrams and a table were rejected). "A company of
two" (class crew) draws two human staff passes and agent desks for Build, Sell
and Run, on Home and Technology. No animation.

Home opening (owner approved on preview): headline, one line, one button, then
the Novacrust and Pagoramp cards. The cards live only here, and the funding
sentence sits in the Founders section.

Owner rejected both the animated node diagram and the Build, Sell, Run panel.
The home opening is type only, and Technology explains the three stages as
still text. Do not add hero animation without the owner supplying a reference.

The home hero has one button, "Tell us what you're building" (owner removed
"See the companies"). The hero stacks up to 1150px so the diagram has room.

Service pages (latest, replaces the artwork banners below): light typographic
intro with the X mark and page name, then one dark panel holding the content.
Owner found image banners and grey cards unattractive.

Each service page has its own main block: Training two wide role rows with three
stages each, Technology the system drawing in a dark panel, Organisations three
stages side by side.

Premium bar (owner): restraint, no repeated figures, no stray divider lines. The
home hero has no proof strip (the figures live on the company cards). Large
artwork blocks put the headline left and support right. Organisations shows no
startup figures.

Service pages: artwork hero matching the home card, one content block, proof
figures or diagram, closing block. No "More from" link list (owner rejected it,
the footer already links every page). No floating divider
lines in empty space.

Owner rejects arrow icons (they read as generated) and a loose Organisations
link in the header. All three other services are artwork cards, training largest.
The closing block is two columns.

Home page lists other services under "Other ways to work with us.": Training
first as a large card (same training founders get), then Technology and
Organisations.

Split into four pages: founders on the home page, the other three parts on their
own pages. Founder terms show as a heading beside four question and answer rows.

One typeface: Inter Tight for all headings. No serif anywhere; older notes
about Newsreader are replaced.

Clean up pass: the scrolling slogan section, filler labels, step numbers and the
large plus sign are removed. Sections share one two column header. Do not
reintroduce these. Older notes mentioning them are replaced.

Colour (owner chose "calmer and more credible", after reading 8090.ai): warm
neutrals. Paper #ecebeb, ink #1d1918, no bright accent. Sage #c2cbad is the only
tint. Card artwork is neutral graphite. This replaces the emerald notes. The
footer has link columns and a large BuildX Lab wordmark.

No section menu: a floating name (sticky, CSS only) announces Founders,
Technology, Training and Organisations. The message about building the tool for
the future of business sits under Technology; the first screen keeps "Build a
business that two people can run." Older menu and headline notes are replaced.

Owner's core message: BuildX Lab is building the tool for the future of
business, where two people run a business supported by AI agents, soft or hard
(software or physical). Lead with this; it is being built, not finished.

Owner chose direction B: a light technology first screen with a diagram of two
people, AI agents, then build, sell and run, followed by a proof strip. The owner kept
the emerald accent (#12a574) and asked for only the first screen to change:
it is sans, while section headlines below stay in Newsreader. The diagram runs top
to bottom on phones. This replaces earlier notes below where they differ.

Owner direction: equally good on desktop and phone, and nothing that looks like a
template or generated site. So: left aligned editorial grid, hairline rules, 4px
corners, no pills, floating bars, badges or decorative shapes. The first screen is
headline, short text, one button and a three column ledger of owner supplied
figures. This replaces earlier first screen descriptions below.

The owner asked for a modern day website (not a software screen): the first
screen is light, with a floating header, centred sans headline and three tiles
holding only owner supplied facts. It replaces the dark scenes described below.

The owner found green artwork too strong: artwork is graphite and warm silver,
with emerald used only for small highlights.

The name is written BuildX Lab, with the logo's X (inline SVG) as the X, in the
header and footer. The first screen is one dark full width scene: headline, one
main action and four figures. The menu below is Founders, Build with us,
Training, Organisations. This replaces older notes about the first screen.

Technology is one bold offer (BuildxLab helps people build), not a menu item.
The menu is Founders, Training, Organisations; this replaces four item notes below.

Owner supplied (December 2026): AI agents handle 60% of the work at Novacrust
and 58% at Pagoramp. 80% remains the target. Update these only from the owner.

Copy is written in plain language for customers. The first screen offers three
ways in (learn, build a company, organisation) beside the two incubated companies.
Menu labels are Founders, Technology, Training, Organisations.

Headlines use Newsreader (self hosted). The name and card titles stay in Inter
Tight and body text in Inter.

Company and training cards sit on original generated artwork (public/assets/art/),
not copied from the reference. Company descriptions summarise each company's own
website. A third card invites founders to talk about incubation.

The owner asked for the page structure of https://www.8090.ai/ to be adapted
(claim, ambition, dark statement, proof, how it works, one closing action),
with original visuals. This section replaces older layout notes below where they
differ: order is Incubation, Technology, Builders, Organisations; one emerald green
accent (--accent) joins the monochrome palette; the owner confirmed Novacrust and Pagoramp each have
two people working on the business and are generating revenue (no amounts,
profitability or evidence of the 80% figure); an 80/20 cell grid illustrates
the ambition and is labelled as a target. The content rules, fonts and
scroll-then-stick menu still apply.

BuildxLab uses a restrained black-and-white identity. The page uses the company
name; the favicon is a custom segmented digital x requested by the owner.
The owner supplied this training deck as a brand reference:
https://docs.google.com/presentation/d/1Q9DU-MMAY7kFSRG25DJg8C4TI9yWRcRN1DvYhDFisPs/edit

The owner prefers the original Inter Tight display type, Inter body text,
prominent name and off-white background. All fonts are served locally with licenses.
The section menu follows the introduction, scrolls naturally, then sticks at the
top of the viewport. Its background spans the full viewport while the links
remain aligned with the content grid. Highlight the reading position with
aria-current="location", including manual scrolling in either direction. Use a
fine underline only beneath the current label. No filled active blocks or
permanent divider lines above/below the menu; indicators stay hidden before
the first content section is reached. Keep
the native anchors and sticky behaviour functional without JavaScript.
Do not replace it with a header fixed from the start.
Refine this established design rather than replacing it. Keep comfortable body
text, clear section labels and thin rules. Align the service descriptions to the
introductory text column, with wider stacked headings on tablets and phones.
Use a near-black incubation section for restrained monochrome alternation.

Sections have distinct roles: a clear introduction and ambition; technology;
builder training with full-width role rows; an incubation section with links
to the real companies; organisational transition; and a direct email contact.
The incubation heading, description, funding note and company caption share one
left-aligned reading flow. Funding belongs above the company list.
Primary body text is 16px, with quieter 15px secondary copy. Keep link targets
at least 44px high. The footer name returns to the top of the page.
The website must render and navigate without JavaScript, with visible keyboard
focus, a working skip link, comfortable tap areas and unobscured anchor headings.
Do not introduce animations that hide content or external startup requests.

## Owner-approved content

- Make building and running a two-person business sustainable and repeatable.
- Build products and profitable businesses with up to two people equipped with
  the right technology stack. Technology carrying 80% of the work is an ambition,
  not an achieved metric. Owned AI tools and computing are longer-term plans.
- Build software and hardware, train builders, incubate to put the approach to
  the test, and help organisations adopt technology and AI-native workflows.
- Product Builder and Market Builder are the two training roles. AI research,
  prototyping, product development and business workflows belong in the training
  introduction. Do not add a standalone AI beginner section or availability note.
- Say "Companies currently in incubation." for Novacrust and Pagoramp. Link to
  https://novacrust.com/ and https://pagoramp.com/.
- Mention potential funding without naming a funding partner or promising it.
- The corporate heading is "Help Corporate Organisations make the transition".
- Use x@buybuild.xyz until an official contact is supplied.

The supplied new X logo appears beside the name in the footer only. No old B/X
monogram, invented product illustrations, generic feature cards, fake
metrics, testimonials or client logos. No private training slides or facilitator
notes are published. The link preview uses the BuildxLab name and Inter Tight typography. The browser
icon is a small, high-contrast vector digital x; the touch avatar remains the name.

Keep service descriptions specific to the work. Training actions are enquiries
by email, not links to course pages. Avoid repeated slogans in the margin or
footer. Align the ambition text to the introductory column; stack the corporate
section at tablet widths so its approved heading has enough space.

Home lists only Training and Organisations, side by side as equal cards (owner
request, replaces the earlier full width Training card).
