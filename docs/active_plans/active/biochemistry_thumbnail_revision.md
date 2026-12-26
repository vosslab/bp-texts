# Biochemistry thumbnail revision plan

Review date 2026-12-26. The baseline covers 4 unit, 14 chapter and 97 section illustrations.
Four DNA thumbnails have been revised. Browse [gallery.md](../../gallery.md) and apply
[THUMBNAIL_ART.md](../../THUMBNAIL_ART.md) to each revision.

**The DNA correction is complete.** The next two studies cover glassware and protein folds.

## What the reader sees

The page's `thumbnail` field selects an editable SVG. The local build contains byte-identical
copies of all 115. Each has a 160-unit square viewBox, title and description. XML parsing,
unique IDs and local paint, clip and label references passed. I compared the drawings on contact
sheets at 48, 64, 72 and 160 px and sampled the built book in Chromium.

Measured square sizes in CSS pixels on the book, Unit 1, Chapter 2, weak acids and worked examples
pages follow. The 1 px border on each side leaves 46 px for drawing in a phone summary.

| Placement | 390 x 844 | 1366 x 768 | Source |
| --- | ---: | ---: | --- |
| Unit, chapter or section summary | 48 | 64 | [overrides/main.html](../../../overrides/main.html) |
| Unit or chapter card | 72 | 72 | [textbook-cards.html](../../../overrides/partials/textbook-cards.html) |
| Card heading symbol | 24 | 24 | Inline Material icon |
| Breadcrumb symbol | 16.4 | 16.4 | [path.html](../../../overrides/partials/path.html) |
| Subsection summary symbol | 20 | 20 | [subsection.svg](../../../books/assets/icons/subsection.svg) mask |

Keep the small hierarchy symbols flat and single-color. The live mapping uses layers, open book,
document and paragraph in [textbook_structure.py](../../../devel/textbook_structure.py).
Changing the loose protein or chapter icons in the assets folder would miss both the illustrated
cards and the breadcrumb templates. Preserve compact text lists, decorative image semantics and
[the current sizing](../../../books/assets/textbook.css).

## First three drawings

### DNA crossings corrected

The original [Chapter 11](../../../books/biochem/ch11/thumbnails/dna_double_helix.svg) drawing
showed a left-handed duplex. With the axis upright its foreground segments descended from left
to right. The same paths appeared in [Unit 3](../../../books/biochem/unit03/thumbnails/macromolecular_collection.svg),
[the DNA and RNA comparison](../../../books/biochem/ch11/thumbnails/dna_rna_comparison.svg)
and [the extraction tube](../../../books/biochem/ch11/thumbnails/dna_extraction_tube.svg).

The general symbol represents B-DNA. The [lesson on DNA forms](../../../books/biochem/ch11/11.01.md)
distinguishes left-handed Z-DNA. All four redraws use the side view of
[PDB 1BNA](https://www.rcsb.org/structure/1BNA) also discussed in
[the base pairing lesson](../../../books/biochem/ch11/11.02.md). Each SVG records the projection.
The curves interpolate the C4' sugar positions. The bars stand for paired bases, with individual
atoms and sequence omitted. The separate [Genetic Foundations](../../../books/biochem/ch01/thumbnails/genetic_information.svg)
illustration already shows right-handed crossings and remains unchanged.

Verification on 2026-12-26 covered all 24 projected points within 0.05 SVG units per coordinate
and all 12 pairings from A1 with B24 to A12 with B13. Before page rotation, chain B is nearer
at (10.76, -31.95) and chain A at (-15.51, 16.96). Both near segments rise from left to right.
The strict build passed. Chromium loaded all 115 gallery images and showed the redraws at 48,
64 and, where applicable, 72 px in both themes. Individual base pairs merge at phone size.
Use the lesson figure for counting or reading bases.

![Four left-handed originals above the right-handed redraws and phone and laptop previews](../../screenshots/dna_thumbnail_review.webp)

### Establish the glassware standard

In [the buffer flask](../../../books/biochem/ch02/thumbnails/buffer_equilibrium.svg) the lip is a
horizontal stroke, the base is flat, and the liquid has a wavy upper border. The acid and base
centers sit at y=83 above the fill near y=91. At phone size they read as knobs on the shoulders.
Compare [the lipid laboratory flask](../../../books/biochem/ch13/thumbnails/lipid_laboratory.svg)
for the visible mouth and lighter glass walls.

Keep the conical flask. Draw one version upright with a shallow view into the neck and another
from slightly higher up. Use the [Servier beaker](https://smart.servier.com/smart_image/smart-beaker/)
to study how the liquid edge passes behind the near wall. Carry one ellipse ratio through the
neck, surface and foot. Reserve the upper half for clear glass. Try the conjugate pair within
the liquid as a separate planar annotation. If it crowds the contour, use the pair alone for
this page and use the glass study for a laboratory page. The test is whether both the vessel
depth and the intended buffer cue read without magnification.

### Establish a real fold

In [Unit 1](../../../books/biochem/unit01/thumbnails/folded_protein.svg) two broad strokes in
`alpha-helix` cover a strand and its connection. A loose hook ends below the left arrow.
The viewer cannot follow one continuous fold. For a new compact example, try
[ubiquitin, PDB 1UBQ](https://www.rcsb.org/structure/1UBQ). Its mixed five-strand sheet and
main helix give two distinct masses. Record the chain, secondary structure assignment and view.

Compare a Goodsell-style envelope with a simplified ribbon from that same view. Prefer the
envelope for the unit if the sheet closes up at 48 px. Use the ribbon for Chapter 4 if the chain
can be traced. Verify the fold against the uncolored projection, including which face the helix
packs against. Remove the oval floor shadow. Keep a genuine cleft or edge gap open in grayscale.

## Revise the four units

| Unit | Baseline problem | Proposed composition and acceptance test |
| --- | --- | --- |
| 1. Proteins | The isolated arrows and coil compete. | Use the fold study above. Its main masses must survive without colored outlines. |
| 2. Enzymes | [The toothed wedge](../../../books/biochem/unit02/thumbnails/enzyme_catalysis.svg) dominates the tiny incoming and outgoing symbols. | Crop to a molecular cleft with a bound ligand. [Lysozyme, PDB 1HEW](https://www.rcsb.org/structure/1HEW), is a candidate for binding. Its partial-occupancy inhibitor cannot document cleavage. Keep the ligand visible between the lobes. |
| 3. Macromolecules | The duplex, rings and membrane compete at unrelated scales. | Try one membrane glycoprotein with a branched glycan. Verify the tether and extracellular side. Keep the branch distinct from the bilayer. |
| 4. Other | [The eye](../../../books/biochem/unit04/thumbnails/cell_signals_and_senses.svg) loses its lashes and peripheral stimulus marks at reduction. | Use a sectional eye with lens and retinal arc in one plane. Keep a single light path if it improves recognition. Reserve the membrane receptor for Chapter 14. |

## Chapter and section sequence

Work across related pages together. Use the gallery links for all individual sources. Each row
specifies what should distinguish a chapter from its sections after revision.

| Chapter | Direction and section checks |
| --- | --- |
| [1. Molecules](../../gallery.md#11-molecules-of-life) | Replace the anonymous sphere cluster and orbital arcs with an identified molecule from the lesson. Keep the clear double bond in 1.1.2. Check element colors against Chapter 3. |
| [2. Water](../../gallery.md#12-chemistry-of-water) | Reduce the trio of glossy drops to one water surface or a single drop meeting it. Keep the donor and acceptor alignment in 1.2.1. In 1.2.4 favor the titration curve over a miniature burette plus plot. |
| [3. Amino acids](../../gallery.md#13-amino-acids-and-peptides) | Replace the bead string with a short verified backbone. Preserve the two methylene links and sulfur pair in 1.3.3. Enlarge the amide plane in 1.3.5 until its C-N bond is distinct. |
| [4. Protein structure](../../gallery.md#14-protein-structure-and-folding) | Use a traced ribbon. Keep the antiparallel arrows and return loop in 1.4.3. Replace the free squiggle in 1.4.7 with a fold viewed along a recognizable cleft. Distinguish predicted and measured views in 1.4.8. |
| [5. Purification](../../gallery.md#15-protein-purification) | Show a cylindrical packed column with separated bands and outlet. The three rectangular columns in 1.5.6-8 look alike. Enlarge a porous bead, an oppositely charged binding pair and an immobilized ligand respectively. Compare all three without captions. |
| [6. Thermodynamics](../../gallery.md#26-enzyme-thermodynamics) | Keep the energy profile planar. Make the reactant and product levels distinct. Replace the lightning badge in 2.6.4 with a bounded system and meaningful energy arrows. |
| [7. Kinetics](../../gallery.md#27-enzyme-kinetics) | Keep the initial slope in the overview. Retain the common endpoints in 2.7.3 and the half-maximum construction in 2.7.4. Remove floating substrate symbols from inside the data area in 2.7.1. |
| [8. Inhibition](../../gallery.md#28-enzyme-inhibition) | Replace the serrated opening with an occupied pocket. Check chymotrypsin specificity and the scissile bond in 2.8.1. Keep the competitive curves in 2.8.2 tied to a shared limiting rate. |
| [9. Allostery](../../gallery.md#29-enzyme-allostery) | Show the same assembly in matched views with a changed interface. Compare subunit count, orientation and scale. In 2.9.3 use a tetramer view large enough to locate the hemes. |
| [10. Carbohydrates](../../gallery.md#310-carbohydrates) | Use a verified branched glycan. The current ring stubs can suggest unintended chemistry. Use consistent glycan symbols for branching and chemical notation for the ring and linkage close-ups in 3.10.2-3. |
| [11. Nucleic acids](../../gallery.md#311-nucleic-acids) | Keep the corrected duplex and the opposite strand arrows in 3.11.2. Enlarge the two versus three contact marks so they remain countable. Preserve the unpaired loop in 3.11.3. |
| [12. Lipids](../../gallery.md#312-lipids) | Draw a bilayer edge with both leaflets following one plane. Check the three ester linkages in 3.12.1 if chemical bonds are shown. Give the micelle in 3.12.2 a clear hydrophobic core. |
| [13. Membranes](../../gallery.md#313-membranes-and-membrane-proteins) | Replace the floating tubes with a section through a membrane protein. Compare a continuous lumen in 3.13.8 with one-sided access in a carrier state in 3.13.10. Retain the distinct central spaces in 3.13.2. |
| [14. Signaling](../../gallery.md#414-cell-signaling-and-the-senses) | Center a receptor crossing the membrane. For 4.14.4 compare the seven spans and cytosolic partner with [PDB 3SN6](https://www.rcsb.org/structure/3SN6). Use the lesson's channel response in 4.14.9 in place of the thermometer alone. |

## Close each batch

1. Record the source selection and review the science before polishing. For 2.7.4, for example,
   [the existing curve](../../../books/biochem/ch07/thumbnails/michaelis_menten_saturation.svg)
   passes through (48,80), halfway between y=128 and y=32. Keep that geometry. Check against
   [the derivation](../../../books/biochem/ch07/07.04.md).
2. Compare the old and proposed images at the measured sizes. Record what a second reader
   recognized, what failed and the resulting disposition for each page. Retain sound drawings.
   Finish the three pilots before expanding to the other units, chapter covers and section groups.
3. Keep the 25 existing Servier via Bioicons adaptations traceable under their recorded terms in
   [credits.md](../../../books/biochem/credits.md). Reconcile the source list when replacing one.
   A style reference does not change the license on previously adapted paths.
4. Confirm the book builds strictly and each page still resolves its intended SVG. Refresh the
   gallery for any changed paths or topics. Review all neighbors together in book order.
   If layout changes, follow [the three compression passes](../../HUMAN_GUIDANCE.md#final-compression-pass).

## Construction references

The SVG creator skill's local drawing library informed these review criteria. Paths below are
relative to its `references/local-only/` directory. These are technique references.

- `object_construction/How_to_Draw_Drawing_and_Sketching_Objects_and_Environments_from_Your_Imagination-2013.md`,
  lines 1566-1599, ellipse axes and opening angle.
- `scientific_illustration/A_Handbook_of_Biological_Illustration-1988.md`, lines 292-294,
  foreground line weight and interrupting hidden contours.
- `svg_authoring/Generative_Art_with_JavaScript_and_SVG-2024.md`, lines 2349-2355,
  grouping elements for transforms and editing.
