# Scientific thumbnail art direction

A reader should recognize the subject from its silhouette and see the feature that distinguishes
this page from its neighbors. At phone size a flask can show a convincing rim, liquid surface and
glass wall. A proton-transfer diagram needs its own space.

Apply these rules to every new or revised unit, chapter and section thumbnail. Compare neighbors
in [gallery.md](gallery.md). Keep its entries in book order when adding a page or changing a
path or title. Replacing an SVG in place updates its preview directly.
See [the biochemistry revision plan](active_plans/active/biochemistry_thumbnail_revision.md).

## Choose one visual claim

Read the page heading, summary and relevant lesson figure. Write one sentence naming the feature
the drawing must preserve. Sketch two views at 48 px with just the silhouette and largest internal
opening. Choose the one that makes that feature easiest to see.

- **Unit.** Choose one representative structure or encounter. A folded protein can stand for the
  unit. Its helix and sheet must belong to the same fold.
- **Chapter.** Show the object or relation that unites its sections. Give it a different silhouette
  from the unit and adjacent chapters.
- **Section.** Move closer. For affinity chromatography, show a tethered ligand meeting a target.
  A full instrument is useful when the lesson is about the instrument.

Use the [Servier Medical Art beaker](https://smart.servier.com/smart_image/smart-beaker/) as the
finish reference. The lip turns into a pouring spout, the far rim stays visible through the opening,
and the pale liquid surface sits above a deeper body of color. A narrow light edge separates the
liquid from the wall. At thumbnail size keep those distinctions before graduation marks or labels.
Use a subject-specific reference for the geometry.

## Construct the view

1. Choose the view before drawing paths. For equipment use a slightly elevated parallel projection
   by default. Show a second face when it reveals construction. Draw a box around each major mass.
   Align all corresponding depth edges, including the lid, base, display and fasteners. For a
   perspective view, mark one horizon and share vanishing points across parallel edge families.
2. Place round parts on a common axis. In orthographic projection the minor axis of a projected
   circular rim follows the projected cylinder axis. Parallel circles share an opening ratio.
   At 15 degrees above horizontal, a level 80-unit diameter projects to about 80 by 21 units
   (`height / width = sin(15 degrees)`). A 40-unit neck then opens about 10 units. This example
   applies to level circles in that view. Reproject tilted parts and true perspective views.
3. For glass, draw the rear lip, inner wall, contents, near wall and front lip in depth order.
   Join sides tangentially to the curved base where the vessel is rounded. Clip the liquid to
   the inner contour. Its free surface stays level under gravity even in a tilted vessel. Fit
   the ellipse to the local diameter in an upright flask. A meniscus turns up or down at the wall.
4. Check every overlap. Trace the nearer contour uninterrupted across a crossing. Interrupt or
   attenuate the rear edge according to opacity. Project graduations onto the wall and follow the
   curvature with reflections. Remove tangencies that make separate parts look fused.
5. Use a frontal projection for plots, structural formulas and topology diagrams. Keep a diagram
   in its own plane. Use a section or cutaway when an internal relation is the subject. Keep one
   physical scale per view and separate any magnification explicitly.

## Control edges and light

- Light solids from the upper left. Block in light, local color and shadow before highlights.
  Make the largest value change describe the important opening, contact or near edge. Check in
  grayscale. Every highlight must follow a surface. Every cast shadow needs a receiving surface.
- Reserve the strongest contour for the near silhouette. Use lighter or thinner lines inside
  and quiet far edges. Start with 3.5 and 2 units respectively in a 160-unit drawing. In a
  46 px image those become about 1 and 0.6 px. Reinforce essential structure with filled shapes
  or gaps. Remove details that dissolve. Never let a disappearing stroke change a bond or charge.
- Keep unit color in the field or a secondary accent. Follow
  [REPO_COLOR_PALETTE.md](REPO_COLOR_PALETTE.md). Keep element and functional colors consistent
  across units. Use position, shape or value as a second cue. Test on light and dark surfaces.
- Omit decorative orbits, sparkles, speed lines, floating floor shadows and repeated white glints.
  Use arrows only for a defined direction, reaction, motion or strand convention. Reserve lettered
  keys, numeric scales and multi-step explanations for lesson figures.

## Verify the science

Record whether the image shows an observed structure, computed model, idealized geometry or
conceptual scheme. Use the simplest representation that preserves the claim. When evidence is
missing, reduce the claim to a verified feature or choose another subject. Calling a drawing
schematic never excuses a false bond, reversed orientation or invented binding pose.

| Subject | Required comparison before acceptance |
| --- | --- |
| Protein fold | Compare with a saved view of the specified assembly, model and chains. Trace each chain from N to C. Follow strand arrows toward C, preserve sheet order, helix handedness, loop connections and gaps in the data. |
| Protein surface or complex | Use the coordinate silhouette and major lobes. Verify partner identity, pocket side, interface and state. Distinguish a bound inhibitor from a reacting substrate. Show inferred contacts only in an explicitly identified scheme. |
| Small molecule or peptide | Check an identified chemical structure. Count neighbors, bond orders, formal charges and stereocenters at the stated protonation state. Keep noncovalent contacts visually distinct from bonds. Verify the peptide carbonyl and C-N connection. |
| Carbohydrate | Choose chemical notation or a named symbol convention. Check ring size, ring oxygen, anomer, linkage positions and branch order for each specific sugar claim. |
| DNA or RNA | Trace both backbones through crossings. Check handedness for the named form, strand polarity, paired bases, groove spacing and loop continuity against the reference. Preserve handedness when exporting. |
| Membrane or receptor | Mark both aqueous sides and the hydrophobic core. Check head and tail orientation, spanning segments, loop sides, partner placement, pore continuity and state. Distinguish a bilayer vesicle from a single-layer micelle. |
| Graph or reaction | Derive landmarks from the lesson equation or data. Check axis direction, shared endpoints, asymptotes and marked values. Balance any explicit reaction. Compare each arrow with the process it claims. |

For a named structure save the same-view reference alongside the review proof. Overlay the
silhouette and trace the defining parts against it. A trace across a missing segment, a mirrored
fold or a ligand moved for composition requires a redraw. For proteins use the Goodsell rendering
workflow in [JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md) where applicable. Simplify the
projected masses into editable vector shapes. Keep the scientific source distinct from the style
reference.

## Keep the source editable

- Follow [FILE_FORMATS.md](FILE_FORMATS.md). Edit the subject-named SVG under the page's
  `thumbnails/` folder. Keep `viewBox="0 0 160 160"`. Use self-contained vector geometry, named
  groups in depth order, unique IDs and local references. Share repeated parts with `defs` and
  `use` when helpful. Keep paths readable and construction guides out of the visible image.
- Include a standalone `title` and `desc` linked with `aria-labelledby` on the SVG. Describe what
  is visible and identify simplifications. The page supplies the topic in text and embeds the
  redundant preview with `alt=""`. Put essential teaching information in accessible lesson content.
- Record the following information in an SVG source comment. Omit fields that do not apply.
  Keep existing attributions with retained artwork. Record adaptations, creator, source link,
  exact license and changes in the SVG and [books/biochem/credits.md](../books/biochem/credits.md).
  Follow the item credit format in [FILE_FORMATS.md](FILE_FORMATS.md#item-credits) for external
  material on the owning page. Check the specific item and edition before reusing art.

Example construction note for an original plot based on the local lesson

```xml
<!--
Subject: Initial rate at half maximum, ch07/07.04.md
Evidence: Ideal Michaelis-Menten model, v/Vmax = S/(Km + S)
View: Linear axes, origin (27,128), Vmax at y=32, Km at x=48
Preserve: Curve and guides meet at (48,80)
Omitted: Units, numerical labels and experimental data
-->
```

## Accept or return

Return the drawing for revision if any check fails. Include the failed size, feature and correction.

1. **Science.** A reviewer can locate the source, reproduce the view or calculation, and trace
   the claimed relationship. Record source ID, selection, orientation, omissions and review result.
2. **Drawing.** Inspect the construction overlay at 160 px or larger. Check axes, openings,
   intersections, hidden edges, light direction, clipping and the host's rounded corners.
3. **Recognition.** Hide labels and compare with adjacent subjects at 48 px. A second reader
   must identify the object or relation and point to the distinguishing feature. If they need
   the title or zoom to see it, crop closer or simplify. Repeat in grayscale.
4. **Delivery.** Parse XML, resolve IDs, paint references and accessible names. Inspect the
   actual built page at 390 x 844 and 1366 x 768 in both themes. Check 48 and 64 px summaries
   and applicable 72 px cards. Recheck sizes if CSS changes. Keep section lists compact.
5. **Proof.** Save before and after views, a labeled contact sheet, source comparison and reviewer
   findings with the batch. Verify credits against the final art. A clean build alone cannot
   establish perspective or scientific accuracy.
