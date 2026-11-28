# From SVG to an installable font

## First export from an empty folder

Use this example to check the drawing-to-font pipeline in a new project. The bundled `scripts/svg_proof_font.py` takes one compound, filled `<path>` per character in a direct `<defs>` element. Each path has one Unicode character and a horizontal advance. The example supplies **O**, **n**, and a space. It can set the word **On** with no missing characters.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 1000">
  <defs>
    <path id="capital-O" data-char="O" data-advance="720" fill-rule="evenodd"
      d="M360 85C540 85 680 220 680 450S540 815 360 815 40 680 40 450 180 85 360 85Z
         M360 175C215 175 145 293 145 450S215 725 360 725 575 607 575 450 505 175 360 175Z"/>
    <path id="lower-n" data-char="n" data-advance="585"
      d="M60 800V290H155V355Q210 280 318 280Q515 280 515 491V800H415V496
         Q415 370 306 370Q160 370 160 516V800Z"/>
    <path data-char=" " data-advance="250" d=""/>
  </defs>
  <use href="#capital-O"/>
  <use href="#lower-n" x="720"/>
</svg>
```

Save as `proof.svg`. Run the following with `uv`, substituting the installed skill's absolute script path for `<skill>`. The script declares its own dependencies. Open the TTF in a font viewer, or load the WOFF2 into a local specimen and set **On On**. Check that the O has a clear center, the arch of n opens properly, and the word space has width.

```text
uv run "<skill>/scripts/svg_proof_font.py" proof.svg --family "Harbour Proof" --baseline 800 --out out
```

Save this as `try.html` beside `proof.svg` and open it directly. Click the sample to edit it using the two drawn letters and a space.

```html
<!doctype html>
<meta charset="utf-8">
<title>Harbour Proof</title>
<style>
  @font-face {
    font-family: "Harbour Proof";
    src: url("./out/HarbourProof-Regular.woff2") format("woff2");
    font-weight: 400;
    font-style: normal;
  }
  p { font: 48px/1.3 "Harbour Proof", sans-serif; font-synthesis: none; }
</style>
<p contenteditable="true" aria-label="Editable font sample">On On</p>
```

The inputs are final local path coordinates on a 1000-unit em. Each glyph starts at x = 0. The example maps SVG y = 800 to font y = 0. Flatten transforms, expand strokes, resolve references, and give each glyph its own filled path before using the starter. Multiple subpaths can share that path. Winding or an explicit `fill-rule="evenodd"` determines holes. A production source can keep reusable components and anchors in SVG groups, UFO or another editable format. Adapt the source reader to that representation. The starter produces two proof files for Regular. It supplies no accents, kerning, extra weights or language coverage on its own.

## Build the family

**Coordinates and spacing.** Pick an em size and a fixed transform. For SVG coordinates that increase downward, use `fontX = x × scale` and `fontY = (baselineY − y) × scale`. Apply it to points and anchors, and scale advances the same way. Draw round letters slightly past the baseline and cap or lowercase height if they look undersized beside flat letters. Compare repeated strings such as **HHOO**, **nnonn** and **nonono** before adjusting individual pairs like **Av** or **Ta**. Keep accents inside the font's clipping bounds and line spacing consistent across faces.

**Repertoire and shaping.** Write down the Unicode code points the brief needs. Add visible ink for letters, digits, punctuation, currency and symbols in scope. A space generally has width and no ink. A combining accent normally has ink and zero advance. Share accent drawings and anchors to place marks above, below, and on other marks. Handle exceptions such as dotless **i** before an above-mark and the right-side ogonek attachment. Where supported by the design, compose prebuilt letters from the same parts. OpenType `ccmp` can select compositions, `mark` attaches a mark to a letter, `mkmk` stacks marks and `kern` handles specific spacing pairs. Choose features appropriate to the script being designed. Clear Coast's Latin recipe covers neither the repertoire nor the shaping needs of every writing system.

**Weight.** Choose the named instances the user requested. For an evenly labeled nine-weight static family the usual mapping is 100 Thin, 200 Extra Light, 300 Light, 400 Regular, 500 Medium, 600 Semi Bold, 700 Bold, 800 Extra Bold and 900 Black. Compare real drawings for the endpoints and Regular. Compatible masters can be interpolated. For an existing static family, controlled stroke expansion and thinning can work if each instance receives optical corrections. Retune widths and spacing. Eroding a finished outline can erase a fraction slash or loosen a cedilla. Expanding it can fill the gap in **ð**, close the hole in **e**, or merge paired quotation marks. Look at the smallest enclosed spaces and actual paragraphs. A variable font requires compatible master contours, a designspace and an axis build. Nine static instances alone deliver nine selectable weights.

**Italic.** Decide which letters change construction. Clear Coast redrew **a**, **f** and **t** and used a common 10-degree lean. Transform positioning anchors and the outlines together exactly once. Check accent stacks and left and right overhangs. Give every italic a distinct face name and record its angle and caret slope consistently.

**Export and link.** Build each face from the same geometry, advance widths, Unicode map and feature definitions. With fontTools, `FontBuilder` can write quadratic TTF outlines (`Cu2QuPen` with `TTGlyphPen`) and cubic CFF OTF outlines (`T2CharStringPen`). Normalize contour direction for each target and preserve holes. Save WOFF2 from the corresponding finished font with Brotli available. Set a distinct PostScript name and the numeric weight class for every face. Keep family-wide metrics and weights reproducible. Stage outputs and check them before replacing a known working family.

Desktop menu names matter independently of filenames. Use name IDs 16/17 for the typographic family and full style, and IDs 1/2 for legacy menu grouping. For example, a Medium Italic can have typographic names **Harbour / Medium Italic** and legacy names **Harbour Medium / Italic**. Keep the legacy Bold/Italic bits consistent with that grouping, and set the actual numeric weight independently. Exporting 18 files with conflicting names can leave only a few selectable faces. [OpenType naming table](https://learn.microsoft.com/en-us/typography/opentype/spec/name)

## Check the compiled files

- Reopen every TTF, OTF and WOFF2. Compare the character map against a separately defined repertoire, inspect advance widths, check clipping bounds, and verify unique style identities. Check expected shapes such as two counters in **8**, the dot inside **0** when the brief calls for it, and genuine zero-width combining marks.
- Shape real words with HarfBuzz. Where the family supports both spellings, compare precomposed and decomposed text such as **Å** and **A + U+030A**. Exercise a sequence without a prebuilt letter, such as **q + acute + diaeresis**, to test attachment and stacking. Compare **Av** or another designed pair with kerning enabled and disabled. Inspect the resulting positions as well as missing glyphs.
- Measure ink area on an unchanged-construction letter such as **n** across weights, and inspect the rendered family at text and display sizes. Expect small rounding differences across the cubic and quadratic exports. For an extension, compare the existing outline, metrics and layout tables with the previous release. Where desktop behavior matters, open or load the result in a target application and select the actual styles.
