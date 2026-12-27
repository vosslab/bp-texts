# Biochemistry thumbnail revision plan

The full redraw supersedes the pilot and its selective retention plan. The 116 current illustrations
span 4 units, 14 chapters, 90 sections and 8 illustrated subsections. The
[Chapter 5 map](../../CHAPTER_5_MAP.md) tracks the regrouped lessons.
Physical subjects use dimensional views where depth helps
explain them. Plots and structural diagrams use a planar view.

Browse the final compositions in [gallery.md](../../gallery.md). The
[thumbnail overhaul ledger](../workstreams/thumbnail_overhaul.md) records review status and
proof. Use [THUMBNAIL_ART.md](../../THUMBNAIL_ART.md) for drawing and acceptance criteria
and [credits.md](../../../books/biochem/credits.md#thumbnail-artwork) for sources.

The [sector comparison](../../screenshots/sector_thumbnails.webp) shows how the four
units and fourteen chapters connect ideas across their lessons. The 98 lesson views retain
their narrower focus. Inspect the relationship at card size and the main subject at phone size.

The [enzyme surface revision](../../screenshots/enzyme_thumbnails.webp) replaces five
smoothed views with simplified Goodsell SVGs. Use the
[enzyme workflow](../../THUMBNAIL_ART.md#enzyme-surfaces) for future surface views. Keep
the contact detail in 6.1 and the kinetic plots in their existing representations.

The [phone review](#phone-review-and-revisions) led to nine further redraws. All nine are
in the book and [comparison sheet](../../screenshots/binding_thumbnails.webp). The
[final checks](../workstreams/thumbnail_overhaul.md#binding-and-transport-review) cover
the revised artwork, gallery and built pages.

## Display measurements

The page's `thumbnail` field selects an editable SVG with a 160-unit square viewBox. These
baseline measurements in CSS pixels come from the book, Unit 1, Chapter 2, weak acids and
worked examples pages. The 1 px border on each side leaves 46 px for drawing in a phone summary.

| Placement | 390 x 844 | 1366 x 768 | Source |
| --- | ---: | ---: | --- |
| Unit, chapter or section summary | 48 | 64 | [overrides/main.html](../../../overrides/main.html) |
| Unit or chapter card | 72 | 72 | [textbook-cards.html](../../../overrides/partials/textbook-cards.html) |
| Section card on a chapter page | 64 | 64 | [textbook-cards.html](../../../overrides/partials/textbook-cards.html) |
| Card heading symbol | 24 | 24 | Inline Material icon |
| Breadcrumb symbol | 16.4 | 16.4 | [path.html](../../../overrides/partials/path.html) |
| Subsection summary symbol | 20 | 20 | [subsection.svg](../../../books/assets/icons/subsection.svg) mask |

Section thumbnails share the title link. Keep their empty alt text so the link name
comes from the title. Check the [responsive sizing](../../../books/assets/textbook-navigation.css)
when reviewing narrow cards.
The small hierarchy symbols remain flat and single-color. The live mapping of layers, open
book, document and paragraph is in [textbook_structure.py](../../../devel/textbook_structure.py).

## Unit illustrations

| Unit | Composition |
| --- | --- |
| [1. Proteins](../../gallery.md#unit-1-proteins) | [1UBQ](https://www.rcsb.org/structure/1UBQ) ubiquitin ribbon overlaps the purification gel. Other sectors show L-alanine and an absorbance cuvette. |
| [2. Enzymes](../../gallery.md#unit-2-enzymes) | [1HEW](https://www.rcsb.org/structure/1HEW) lysozyme groove holding a three-sugar inhibitor between its lobes. Other sectors show a color assay, activation barriers and a saturation curve. |
| [3. Macromolecules](../../gallery.md#unit-3-macromolecules) | B-DNA and glucose sit above a membrane carrying a GM3 glycolipid and a protein with a branched Man3GlcNAc2 core. |
| [4. Other](../../gallery.md#unit-4-other) | Rays converge on the retina in an eye section. Rod discs and rhodopsin accompany the eye. Separate views show the EGF receptor and Piezo1. |

## Chapter and section illustrations

The chapter views establish the subject. The section illustrations distinguish related ideas
through the structures, contacts and plots below.

| Chapter | Composition and distinguishing features |
| --- | --- |
| [1. Molecules](../../gallery.md#1-molecules-of-life) | Pyramidal ammonia, tetrahedral methane, linear carbon dioxide and bent water compare molecular shapes alongside a salt lattice, a mitochondrion and a model protocell. Formaldehyde keeps its carbonyl double bond. The phospholipid shows the glycerol, phosphate and two ester-linked chains as connectivity, with hydrogens and bond orders omitted. |
| [2. Water](../../gallery.md#2-chemistry-of-water) | Two enlarged water molecules over a drop show a donor H aligned with an acceptor O. Separate waters orient their oxygens toward a cation. The buffer pair sits inside a conical flask with an open mouth and level liquid surface. The titration uses a planar curve. |
| [3. Amino acids](../../gallery.md#3-amino-acids-and-peptides) | L-alanyl-L-serine contrasts two side chains around a planar peptide bond. A separate curve shows glycine charge versus pH. A methylene group separates each sulfur from its alpha carbon in cystine. The peptide-plane detail isolates the carbonyl and the C-N bond. |
| [4. Protein structure](../../gallery.md#4-protein-structure-and-folding) | Crambin shows its atomic envelope, fold and three disulfide bridges beside a helix and an independent contact map. Section views distinguish a right-handed alpha helix, a collagen triple helix, insulin disulfides, a dimer interface and a contact map of a predicted fold. |
| [5. Purification](../../gallery.md#5-protein-purification) | Two colored bands in a column correspond to successive peaks and collected fractions. A separate conical tube shows a pellet. Section details distinguish access to a porous bead, capture by opposite charges, and capture by an immobilized ligand. |
| [6. Thermodynamics](../../gallery.md#6-enzyme-thermodynamics) | Catalyzed and uncatalyzed energy profiles share reactant and product levels and compare barrier heights with the net free energy change. Melting ice and a heated gas lifting a piston illustrate changes in energy. |
| [7. Kinetics](../../gallery.md#7-enzyme-kinetics) | A four-well assay, stopwatch, initial tangent and common sampling time compare three progress curves. The Michaelis-Menten construction places half the limiting initial rate at the Michaelis constant. |
| [8. Inhibition](../../gallery.md#8-enzyme-inhibition) | [1CHO](https://www.rcsb.org/structure/1CHO) shows ovomucoid bound to chymotrypsin and a detail of Ser195 facing the inhibitor carbonyl. The cleavage detail marks the bond after phenylalanine. Competitive lines share the reciprocal-rate intercept. [6PFK](https://www.rcsb.org/structure/6PFK) locates phosphoglycolate at the chain A/B regulatory pocket. |
| [9. Allostery](../../gallery.md#9-enzyme-allostery) | [1ZA1](https://www.rcsb.org/structure/1ZA1) shows catalytic tiers and lateral regulatory subunits in ATCase above the shifted ATP and CTP response curves. The heme detail shows bent oxygen bound to iron opposite the proximal histidine. |
| [10. Carbohydrates](../../gallery.md#10-carbohydrates) | A wheat ear and glucose chair accompany the branched glycan. SNFG symbols trace both arms of a complex N-glycan from the Man3GlcNAc2 core to terminal sialic acids. The section views distinguish a D-glucose Fischer projection, a beta-D-glucopyranose chair, and the alpha(1 to 4) oxygen bridge of maltose. |
| [11. Nucleic acids](../../gallery.md#11-nucleic-acids) | The oblique B-DNA surface exposes unequal grooves beside a separate RNA hairpin and a G-C base pair. Section details show a deoxyguanosine nucleotide, three G-C contacts, H versus OH at sugar C2', and a continuous stem-loop backbone. |
| [12. Lipids](../../gallery.md#12-lipids) | A round micelle and curved bilayer compare single-tail and double-tail packing. Tricaprylin has three eight-carbon acyl chains. A cylindrical micelle shows a single layer around its hydrophobic core. |
| [13. Membranes](../../gallery.md#13-membranes-and-membrane-proteins) | A schematic ion channel spans the cut face of a two-belt nanodisc beside a liposome and transport curves. The sections distinguish a nested bilayer, a phospholipid monolayer around oil, a continuous aqueous channel and inward-open lactose permease. |
| [14. Signaling](../../gallery.md#14-cell-signaling-and-the-senses) | [1U19](https://www.rcsb.org/structure/1U19) places retinal within the seven rhodopsin spans. A wave marks the incoming light. Other sectors show a taste bud and a neuronal action potential. The GPCR complex places its G protein on the cytoplasmic face. The temperature section depicts TRPV1 observed with capsaicin at 48 degrees Celsius. |

## DNA correction and redraw

The December 26 pilot corrected left-handed B-DNA artwork in the then-current Chapter 11
overview, Unit 3 composition, DNA and RNA comparison, and extraction tube. The four pilot
drawings interpolated C4' positions and showed 12 base pairs from [PDB 1BNA](https://www.rcsb.org/structure/1BNA).
The pilot check matched all 24 projected points within 0.05 SVG units per coordinate and all
12 pairings from A1 with B24 to A12 with B13. The strict build and gallery image load passed
for that revision. Base pairs merged at phone size.

![Historical pilot proof with four left-handed originals, right-handed replacements and built previews](../../screenshots/dna_thumbnail_review.webp)

Five current illustrations use 1BNA. The [Unit 3 montage](../../../books/biochem/unit03/thumbnails/macromolecular_collection.svg) includes the side view. The [Chapter 1 side view](../../../books/biochem/ch01/thumbnails/genetic_information.svg)
traces antiparallel sugar backbones around the paired bases. Chapter 11 features an oblique
[duplex surface](../../../books/biochem/ch11/thumbnails/dna_double_helix.svg), an isolated
[G-C pair](../../../books/biochem/ch11/thumbnails/dna_base_pairing.svg), and the
[deoxyguanosine nucleotide](../../../books/biochem/ch11/thumbnails/nucleotide_building_blocks.svg).
The [DNA forms lesson](../../../books/biochem/ch11/11.01.md) distinguishes right-handed B-DNA
from left-handed Z-DNA. Use the [base pairing lesson](../../../books/biochem/ch11/11.02.md)
for labels and individual base chemistry.

## Phone review and revisions

The [nine revised illustrations](../../screenshots/binding_thumbnails.webp) address the
features that were hard to distinguish beside their lesson headings. The
[rendering guide](../../THUMBNAIL_ART.md#binding-and-transport-views) explains how to
recreate the views. The comparison sheet includes enlarged views for checking chemistry.

| Section | What changed | What to look for at reading size |
| --- | --- | --- |
| [5.3.4](../../../books/biochem/ch05/05.03.04.md) | Projected ATP from 1ATP and attached a schematic spacer to the ribose on a curved support. | The ligand stands clear of the bead. |
| [5.3.5](../../../books/biochem/ch05/05.03.05.md) | Drew an idealized Ni-NTA site with two histidine rings and four chelator donors. | The two rings converge on one metal center. |
| [7.5](../../../books/biochem/ch07/07.05.md) | Cut the avidin pocket in 2AVI and overlaid the deposited biotin bonds. | The fused rings and bent tail separate from the pale wall. |
| [10.6](../../../books/biochem/ch10/10.06.md) | Framed 4XBL around the disaccharide on galectin-1. | A light, two-part ligand lies on a dark, exposed surface. |
| [13.8](../../../books/biochem/ch13/13.08.md) | Viewed two opposite Kv1.2 pore domains from 3LUT in profile. | Follow the potassium sites along the passage between the two aqueous sides. |
| [13.10](../../../books/biochem/ch13/13.10.md) | Sectioned lactose permease in 1PV7 through the bound sugar analog. | The cavity opens below the binding site and closes above it. |
| [14.1](../../../books/biochem/ch14/14.01.md) | Isolated one EGF and receptor pair from 1IVO. | A protein partner fits between two extracellular domains. |
| [14.3](../../../books/biochem/ch14/14.03.md) | Cut into the estrogen receptor in 1A52 and turned the view to expose the steroid rings. | The elongated ring system crosses the pocket. |
| [14.4](../../../books/biochem/ch14/14.04.md) | Placed the receptor and its three G protein subunits from 3SN6 in a schematic bilayer. | The receptor spans the membrane with the partner on the cytoplasmic side. |

For 13.10 the illustration uses the lactose permease example from Figure 12.10.7. The
lesson covers multiple transporters. This choice lets the reader compare one-sided
access with the open passage in 13.8 using structures from both lessons. The previous
sodium and glucose counts belonged to a different transporter.

## Acceptance checks

Judge each change by what the student can see and what the science supports. A revision
can change the framing, colors, paths and file size. Byte or pixel equality with an earlier
drawing is unnecessary. Use the measurements above to reproduce the current reading context.
If the layout changes, use the new display sizes.

The manager assigns an illustrator and an independent review agent. The reviewer checks
the scientific evidence and rendered result. Run the [local textbook checks](student_first_independent_textbook.md#local-verification)
for SVG references, gallery previews, card rendering and both themes. For a lesson outside
the browser samples, the reviewing agent opens its local route at the affected sizes.
Record the lesson, feature checked, observed result and any correction in the
[workstream record](../workstreams/thumbnail_overhaul.md).

1. Check the scientific relationship the drawing conveys. For a named structure, compare
   the relevant feature with the source in the chosen orientation. For a plot, check the
   relationship against its equation or data. The
   [Michaelis-Menten curve](../../../books/biochem/ch07/thumbnails/michaelis_menten_saturation.svg)
   should show half the limiting rate at the Michaelis constant wherever the axes sit. See
   [the derivation](../../../books/biochem/ch07/07.04.md).
2. Inspect the changed image beside its heading at the smallest size readers encounter.
   Check that the defining feature survives. Use a larger view to inspect an overlap or
   grayscale to diagnose a color distinction. If the subject is ambiguous, the
   illustrator revises it and the independent agent repeats the comparison.
3. Check the edited SVG's validity, accessible name, references and placement on its page
   and in the gallery. Expand review to the affected set when a shared renderer, layout or
   navigation change could affect multiple pages. Use the strict build for site integration.
4. Reconcile any externally sourced geometry with the book's credits. The
   [Servier beaker](https://smart.servier.com/smart_image/smart-beaker/) informs treatment of
   depth, glass and liquid. Subject evidence is recorded with each drawing.
5. The layout agent runs the [three compression passes](../../HUMAN_GUIDANCE.md#final-compression-pass) when
   making a layout revision. The reviewer compares the measurements and screenshots
   with the reading task, and the manager closes the change after corrections pass.

## Construction references

These references in the SVG creator skill's `references/local-only/` directory informed the
drawing criteria.

- `object_construction/How_to_Draw_Drawing_and_Sketching_Objects_and_Environments_from_Your_Imagination-2013.md`,
  lines 1566-1599, ellipse axes and opening angle.
- `scientific_illustration/A_Handbook_of_Biological_Illustration-1988.md`, lines 292-294,
  foreground line weight and interrupting hidden contours.
- `svg_authoring/Generative_Art_with_JavaScript_and_SVG-2024.md`, lines 2349-2355,
  grouping elements for transforms and editing.
