# Scientific thumbnail art direction

A reader should recognize the subject and see the feature that distinguishes the page from its
neighbors at phone size. Use a dimensional illustration for physical objects and a clear planar
diagram when the page is about a formula, plot or relationship.

Apply these rules to every new or revised textbook thumbnail. Compare neighbors
in [gallery.md](gallery.md). Keep its entries in book order when adding a page or changing a
path or title. Replacing an SVG in place updates its preview directly.
See [the biochemistry revision plan](active_plans/active/biochemistry_thumbnail_revision.md).

## Match the illustration to the scope of the page

Read the page heading, summary and relevant lesson figure. Write one sentence naming the feature
the drawing must preserve. Compose from that feature and the scientific reference. When the
view is unclear, compare rough alternatives at the current phone size.

- **Unit.** Connect ideas across the unit. Let one subject lead and use the surrounding space
  to show how it is studied or where it functions. A gel beside a folded protein connects
  purification with structure. An eye in section leads to the discs of a retinal rod.
- **Chapter.** Show a relationship that runs through the sections. Pair an apparatus with
  its output, compare related structures or reveal another scale with a cutaway. Follow the
  blue and amber bands from the column to the peaks and collection tubes in Chapter 5.
- **Section or subsection.** Move closer. For affinity chromatography, show how the ligand
  is tethered to the bead.
  A full instrument is useful when the lesson is about the instrument.

### Overlapping sectors

Use the [card and phone comparisons](screenshots/sector_thumbnails.webp) to judge how much
information fits. Sketch the main subject at its intended size first. Place the junction
of the sectors behind it, then curve the boundaries toward the available space. Let an
unbroken foreground contour cross a seam. In Chapter 4 the fold overlaps the corner of
the contact map. In Chapter 8 the enlarged contact sits in front of the enzyme.

Choose the number and shape of the sectors around the subject. A quiet field and narrow
light seam can separate scales without boxing in every object. Leave visible air between
unrelated molecules. Keep bonds, binding sites, graph intercepts and vessel openings clear.
Use a leader when the detail comes from a specific point on the main object. Identify
independent examples and illustrative plots in the description.

Keep the background in a `sectors` group and the subjects in separate named groups. When
bringing in a lesson drawing, carry over its source note and local definitions, qualify
IDs and references, and scale the whole view uniformly. Inspect the overlap at phone size.
If two subjects appear bonded, move the drawings or change the seam.

Use the beaker's treatment of depth as the finish reference. The far rim stays visible through
the opening, the lip turns into the spout, and the pale liquid surface sits above a deeper body of
color. A narrow light edge separates the liquid from the wall. Keep those distinctions before
adding graduations or labels. Draw original geometry from subject-specific evidence.
[Servier Medical Art beaker](https://smart.servier.com/smart_image/smart-beaker/)

## Construct the view

1. Choose the view before drawing paths. For equipment use a slightly elevated parallel projection
   by default. Show a second face when it reveals construction. Draw a box around each major mass.
   Align corresponding depth edges, including the lid, base, display and fasteners. In
   perspective, receding parallel edges share a vanishing point. Level edges converge on the
   horizon.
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
- Use restrained slate-blue contours and reserve the strongest edges for the near silhouette and
  essential marks. Start around 1.4-2.4 units for secondary edges in a 160-unit SVG. A 3.5-unit
  stroke becomes about 1 px inside a bordered phone thumbnail. Set weight by the rendered result.
  Reinforce essential detail with solid shapes or gaps. If a bond, charge or crossing changes at
  thumbnail size, crop closer or simplify the claim.
- Use a quiet near-white field (`#F8FAFC`) or pale overview sectors, muted blue or cyan glass and sparing amber or coral
  accents. Preserve chemical and diagram color conventions across units. Use shape, position or
  value as a second cue and leave clear space between parts. Use unit color as a secondary or
  surrounding accent. Test on light and dark surfaces. [REPO_COLOR_PALETTE.md](REPO_COLOR_PALETTE.md)
- Omit decorative orbits, sparkles, speed lines, floating floor shadows, puzzle forms and repeated
  white glints. Use arrows for a defined direction, reaction, motion or strand convention.
  Keep scientific notation and plot guides essential to the claim. Put keys, numeric scales and
  multi-step explanations in lesson figures.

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
| DNA or RNA | Trace backbones through crossings. Check handedness for the named form, strand polarity, paired bases, groove spacing and loop continuity as applicable. Use a verified right-handed B-DNA view (for example PDB 1BNA) for a generic DNA duplex. Preserve handedness when exporting. |
| Membrane or receptor | Mark both aqueous sides and the hydrophobic core. Check head and tail orientation, spanning segments, loop sides, partner placement, pore continuity and state. Distinguish a bilayer vesicle from a single-layer micelle. |
| Graph or reaction | Derive landmarks from the lesson equation or data. Check axis direction, shared endpoints, asymptotes and marked values. Balance any explicit reaction. Compare each arrow with the process it claims. |

For a named structure, keep a same-view reference with the review proof. Compare the
defining parts and use an overlay when an overlap or orientation is uncertain. A trace across a missing segment, a mirrored
fold or a ligand moved for composition requires a redraw. For proteins use the Goodsell rendering
workflow in [JSMOL_AND_PDB_IMAGING.md](JSMOL_AND_PDB_IMAGING.md) where applicable. Simplify the
projected masses into editable vector shapes. Keep the scientific source distinct from the style
reference.

## Enzyme surfaces

Start enzyme surfaces with a vector rendering from `goodsell-oxillustrate-rs`. Compare the
[previous art, renderer output and finished thumbnails](screenshots/enzyme_thumbnails.webp).
Keep contact diagrams for individual bonds and plots for measured relationships.

1. Verify the assembly, chain IDs, alternate conformers and ligand against the deposited
   coordinates. Choose a view that exposes the relevant cleft, interface or subunit arrangement
   at phone size. Use the same camera when comparing a simplified view with its source export.
2. Use heavy-atom centers for small proteins. For a large assembly, compare a residue-centroid
   rendering with the atomic view. Use the coarser view only if the subunits, contacts and
   openings needed for the lesson survive. Keep bound ligands at their deposited positions.
   For a cutaway, record the clipping plane and identify the cutaway in the description.
3. Keep the projected centers, depth order and subunit boundaries. Remove internal ink that
   merges into speckle. Share a few light and shadow values per material. Preserve the
   irregular silhouette and the actual pocket walls. Reject a smooth envelope that erases
   surface relief or a coarse sphere that covers a binding partner.
4. Compare the revised SVG against the raw projection. The instructor should be able to
   point to the interface at phone size without relying on hue. Check
   for lost ligands, sealed clefts, altered stoichiometry and reversed overlaps.

### Rebuild the five enzyme views

Use the `illustrate` executable described in [JSmol and PDB imaging](JSMOL_AND_PDB_IMAGING.md#render-a-goodsell-illustration).
Place the deposited PDB files `1HEW.pdb`, `5Y02.pdb`, `1CHO.pdb` and `6PFK.pdb` in
`LOCAL_ONLY/enzyme_pdb/`. For ATCase use biological assembly 1, `1ZA1.pdb1.gz`, with
all three symmetry copies. See the [structure records](../books/biochem/credits.md#thumbnail-artwork).
Run from the textbook root with the vector renderer on the command path.

```bash
source source_me.sh && PATH="$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release:$PATH" \
    python3 devel/render_enzyme_thumbnails.py LOCAL_ONLY/enzyme_pdb LOCAL_ONLY/enzyme_review
```

The [rendering script](../devel/render_enzyme_thumbnails.py) writes the selected coordinates,
scene JSON, raw SVG and reduced SVG to the review directory. It replaces the gradient
definitions immediately before `silhouette` through the end of `molecular-surface`.
Keep overview charts, inset definitions and contact details outside that span.
The containing transform, titles, descriptions
and source notes stay in place. When changing the selection or view, check those notes and
reposition any leader that points to a particular residue.
For comparisons restore the raw SVG's full `0 0 640 640` frame before scaling it to 160 px.
Copy the reviewed SVGs into their respective `thumbnails/` folders and refresh the gallery.

## Binding and transport views

Use the [comparison sheet](screenshots/binding_thumbnails.webp) to compare the two capture
methods, surface and pocket binding, membrane access and receptor partners. The
[rendering script](../devel/render_binding_thumbnails.py) shares the enzyme renderer.
Place the original PDB files for 1ATP, 2AVI, 4XBL, 3LUT, 1PV7, 1IVO, 1A52 and 3SN6 in
`LOCAL_ONLY/binding_pdb/` under their uppercase identifiers with the `.pdb` extension.
Keep the original atom serial numbers and connectivity records.

```bash
source source_me.sh && PATH="$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release:$PATH" \
    python3 devel/render_binding_thumbnails.py LOCAL_ONLY/binding_pdb LOCAL_ONLY/binding_review
```

The script writes eight review copies. It keeps the book SVG above the projection marker,
including source and accessibility notes and the hand-drawn resin in 5.3.4. Update those
notes when changing the view. The ninth image, the [nickel site](../books/biochem/ch05/thumbnails/histidine_tag_purification.svg),
is an editable coordination diagram. Its dashed contacts identify the two ring nitrogens
and four chelator donors. It represents idealized geometry.

- For ATP, biotin and estradiol, use the deposited connectivity and the same camera for
  every atom and bond. Inspect ring closures and the spacer attachment at large size.
- For pocket sections, check the cut depth against the ligand center. For membrane sections,
  inspect the opening from each aqueous side. Show selected ion sites as positions.
  Avoid implying that every site is occupied at once.
- For large receptor complexes, compare residue centers with the atom view. Check which
  partner is visible on each side of the interface. Keep the bilayer schematic and identify
  omitted chains. Save the chosen review copies under the existing thumbnail names.
- Refresh the gallery image descriptions and contact sheet when a composition changes.

## Keep the source editable

- Follow [FILE_FORMATS.md](FILE_FORMATS.md). Edit the subject-named SVG under the page's
  `thumbnails/` folder. Keep `viewBox="0 0 160 160"`. Use self-contained vector geometry, named
  groups in depth order, unique IDs and local references. Share repeated parts with `defs` and
  `use` when helpful. Keep paths readable and construction guides out of the visible image.
- Include standalone `title` and `desc` elements with IDs referenced by `aria-labelledby` on the
  SVG. Describe what is visible and identify simplifications. The page supplies the topic in text
  and embeds the redundant preview with `alt=""`. Put essential teaching information in accessible
  lesson content.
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

## Review the result

Revise when the image misstates the science, loses its defining feature at the size students
see, or fails to display accessibly in the book. Identify the concrete problem and recheck
that feature after the fix. Preserve attribution and verify credits when sources change.

Check the edited SVG's markup, viewBox, accessible name and local references. Inspect it with
the page heading and neighboring artwork. At default text size, the Learning Objectives card uses
72 px on a 390 px phone and 96 px on a laptop. Unit and chapter cards allow up to 128 px.
Section and illustrated subsection cards allow up to 96 px. Narrow cards scale the image down.
A student can use the heading to identify a particular protein. The drawing should make the
relevant pocket, partner or shape visible.

Choose additional checks to suit the risk. An overlay helps resolve a doubtful crossing.
Grayscale helps reveal a ligand that depends entirely on hue. A second reader can help
when the subject is ambiguous. A contact sheet helps compare a series. Recheck both themes
when contrast or transparency changes. Previous renders and file comparisons can reveal
unexpected changes. Visual improvement is expected to change the drawing.
