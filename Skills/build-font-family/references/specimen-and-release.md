# Editable specimens and public releases

## Let someone try the family

Use one `@font-face` rule per static weight and style. Each rule should point to its own WOFF2 under the same CSS family name. Declare a numeric `font-weight` and `font-style: normal` or `italic`. Disable synthetic styles in the comparison so a missing face is visible during testing. For a project site hosted below a repository path, use relative asset URLs.

```css
@font-face {
  font-family: "Harbour";
  src: url("./Harbour-SemiBoldItalic.woff2") format("woff2");
  font-weight: 600;
  font-style: italic;
}
.proof { font-family: "Harbour", sans-serif; font-synthesis: none; }
```

A basic proof can show the same editable word in every face. A full tester like Clear Coast adds a large editable sample, labeled rows at an adjustable size, and independently editable paragraph blocks. Keep shared sample text synchronized. Keep each block's weight, italic, size, line height, alignment, color and decorations with that block. A type scale can compare a single face at multiple reading sizes. For underline and strikethrough, set the font's decoration positions and thicknesses, apply text decoration in the client and inspect descenders such as **gyp**.

If persistent drafts are requested, store the text and the selected formatting, validate on restore, and accept intentionally empty text. Continue working if storage is unavailable. Exercise new and older weight values, refresh and reopen. An offline HTML copy and a hosted site can keep separate drafts.

## Package and verify

- Derive web declarations and desktop archive membership from the face list. Include the chosen desktop format for each face. Compare archive members with the tested binaries.
- For a single-file offline tester, embed the WOFF2 files and desktop download into the HTML, inline the scripts after their markup, then ZIP the HTML. Open the extracted copy with the network disabled. Change the sample, toggle styling, and try the download. Repeat on the ordinary local or served version.
- Put a nonempty sample from the supported repertoire in every style row and wait for fonts to load. Computed CSS can say “600 italic” even when the browser drew a fallback. In Chromium, use the rendered-fonts inspector or `CSS.getPlatformFontsForNode` on each text node's containing element. Check the custom font and its PostScript name against that row's expected face. Test at least one change per weight/slant combination. [Chromium rendered-font inspection](https://chromedevtools.github.io/devtools-protocol/tot/CSS/#method-getPlatformFontsForNode)

## Publish when requested

Reuse the project's hosting setup. For a GitHub project site, build a Pages artifact with an `index.html`, scripts, styles, webfonts and linked downloads in the expected relative locations. Deploy the tested revision through the repository's Pages workflow. Watch that revision's run to completion. Then open the public URL, type a fresh sample, confirm the rendered faces and download the desktop archive. Compare its bytes with the local archive. A successful workflow proves deployment completed. The public checks establish what visitors can use. Keep the live URL and successful run in the project handoff.

## Clear Coast worked example

The project started with 68 SVG drawings. Three proofs compared lowercase height, width and stroke weight, and then individual letterforms. The approved Regular grew to an extended Latin repertoire. The first upright and italic pairs at 400 and 700 became the anchors for nine weights. Each of the 18 faces has 474 mapped Unicode characters and ships as TTF, OTF and WOFF2. The offline and public specimens share their HTML, CSS, JavaScript and font assets. [Approved SVG proof](https://github.com/ossianravn/clear-coast/blob/138a1100450b8ccb37d3c3fce01826a85001845c/clear-coast.svg) · [Live tester](https://ossianravn.github.io/clear-coast/#styles)

Use the pinned implementation when a concrete detail is needed. These commands run **in the Clear Coast checkout**.

| Task | Command or implementation |
| --- | --- |
| Rebuild the comparison sheet from the editable drawings | `python build-specimen.py` |
| Export all static faces, web CSS and desktop ZIP | `uv run build-font.py` |
| Check coverage, shaping, contours, menu names, weight progression, CSS and the desktop ZIP | `uv run tests/check-fonts.py` |
| Bundle the offline tester after changing fonts or specimen sources | `python package-specimen.py` |

The build script shows table setup, coordinate conversion, and feature compilation. The drawing modules separate style geometry, accent placement, extra characters and spacing. [Build script](https://github.com/ossianravn/clear-coast/blob/138a1100450b8ccb37d3c3fce01826a85001845c/build-font.py) · [Drawing modules](https://github.com/ossianravn/clear-coast/tree/138a1100450b8ccb37d3c3fce01826a85001845c/fontbuild) · [Font checks](https://github.com/ossianravn/clear-coast/blob/138a1100450b8ccb37d3c3fce01826a85001845c/tests/check-fonts.py) · [Pages workflow](https://github.com/ossianravn/clear-coast/blob/138a1100450b8ccb37d3c3fce01826a85001845c/.github/workflows/pages.yml)
