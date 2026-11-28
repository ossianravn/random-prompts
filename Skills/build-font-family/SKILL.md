---
name: build-font-family
description: Design an original typeface from SVG drawings, turn approved glyphs into installable and web fonts, and extend the family with real weights, italics, and a testable specimen. Use for drawing a new font or taking an existing design through those stages.
---

# Build a font family

Start at the earliest unfinished part of the request. A user asking to compare sketches should get a proof they can judge. A user asking for a finished family needs font files they can install or load. Use the project's existing sources when extending a font.

## Draw a proof that answers a design question

Turn the brief into observable choices. "Taller" might mean more lowercase height at the same capital height. "More body" might mean thicker strokes, wider letters, or both. If a reference typeface is supplied, identify the relevant feature and draw an original version. For a reading font, try a line at its intended reading size as well as an enlarged word.

Keep editable glyph outlines and advances (the distance to the next glyph) separate from the specimen layout. Start with letters that expose the design: a straight and a curved capital, a lowercase arch and bowl, a diagonal, a descender, and whatever similar-looking characters matter for the brief. Render the proof text with those drawings. An SVG `<text>` element can silently show a system font.

Keep the previous proof. Set the same word and paragraph at the same capital height and spacing so the reader can attribute a change to the drawing. In Clear Coast, comparing **Coastline** exposed changes to width and stroke weight. **Coasting** then exposed the ends of **C** and **t** and the two loops of **g**. If the user wants to agree on the SVG first, show that comparison and wait at that milestone. Otherwise continue to the requested output.

## Build the font from the drawings

Keep the approved outlines as the source of the first installable face. Define the baseline, character advances, supported languages, punctuation, and requested formats before multiplying the work across weights. For a first working font, the bundled starter converts a small sheet of flat SVG paths into a Regular TTF and WOFF2. The build guide includes a complete input, the command, and how to grow beyond the starter into a production family. [SVG to a font family](references/svg-to-family.md)

For an existing design, preserve the released faces while filling gaps. Compare the lightest, middle, and heaviest styles in the same words. Inspect letters with small enclosed spaces, dots, punctuation pairs and attached accents at both ends. Treat italic as a drawing decision. A family can need different letterforms as well as a lean. [Weights, italics, shaping and desktop names](references/svg-to-family.md#build-the-family)

## Prove the requested delivery works

Verify the actual exports against the intended characters and faces. For a tester or download, use the same font assets people will receive. For a public release, publish to the requested destination when authorized, then exercise the public URL and download. Report which faces rendered, which files were tested and where someone can try them. [Specimen, packaging and release checks](references/specimen-and-release.md)

Clear Coast is a worked example with three SVG proofs, 474 Latin characters, nine static weights with matching italics, an editable tester and a GitHub Pages release. Its proportions, repertoire, nine weights and hosting choice belong to that brief. [Worked example and source files](references/specimen-and-release.md#clear-coast-worked-example)
