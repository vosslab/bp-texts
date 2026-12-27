# Thumbnail overhaul workstream

## Current thumbnail sizes

The [display measurements](../active/biochemistry_thumbnail_revision.md#display-measurements)
cover navigation cards and Learning Objectives cards. The earlier measurements below document
the initial rollout.

## Section cards on chapter pages

All 90 section links across 14 chapters now show the lesson illustration. The first
pass replaced the document icon with a linked thumbnail beside the title and summary.
The second balanced long headings and removed extra link padding. The third capped the
image at 64 px and tightened the gaps. Keyboard focus outlines the complete entry.

Chapter 5 measurements use the first section link as the first task and control.
The last column counts cards fully visible before scrolling.

| Screen | First link Y in px, baseline / passes 1, 2, 3 | Persistent navigation | Complete cards throughout |
| --- | --- | --- | --- |
| 390 x 844 | 274 / 274 / 274 / 273 | 5.7% | 3 |
| 1366 x 768 | 220 / 220 / 220 / 219 | 21% | 5 |

An independent reviewer checked the Chapter 5 and 13 screenshots at both sizes.
Chromium decoded all section thumbnails at widths of 320, 390, 620 and 1366 px.
The [browser tests](../../../tests/playwright/smoke.spec.ts) follow the chromatography
thumbnail to its lesson and check the Chapter 13 list in both themes.

## Chapter 5 update on 2026-12-26

The original 115 illustrations remain in use. The [gallery](../../gallery.md) now includes
a [packed chromatography column](../../../books/biochem/ch05/thumbnails/chromatography_column.svg)
for 5.3. The pellet and supernatant moved to 5.2.1. Blue leads amber down the column, matching
the elution order in the chapter overview. The lesson embeds the SVG as a decorative image
beside the summary. The standalone SVG names both bands and the direction of travel.

Checked the XML, the shared vertical axis of the rim and bed, the outlet, and band separation
at 48, 160 and 320 px and in the phone and laptop lesson views. The construction references
were Robertson's *How to Draw*, "Drawing an ellipse and adding the minor axis" (lines 423-439),
and *Mastering SVG*, "viewBox and viewport in SVG" (lines 635-642). The updated contact
sheet follows the 116 illustrated pages in navigation order.

## Shared brief

Replace all 115 biochemistry thumbnails with fresh, professional SVG compositions. Start each
drawing from the lesson and a subject-specific reference. Use the previous artwork only for the
before-and-after review. Preserve each page's `thumbnail` path. Apply
[THUMBNAIL_ART.md](../../THUMBNAIL_ART.md) and consult the
[biochemistry thumbnail revision plan](../active/biochemistry_thumbnail_revision.md).

- Use the Servier beaker as the reference for depth, glass and finish. When the claim is a plot,
  formula or conceptual relationship, use a planar view and preserve the necessary notation.
- Preserve the scientific findings of the 1BNA correction. Derive new B-DNA views from
  coordinate evidence and check handedness, strand continuity and pairing wherever shown.
- Record each visual claim, source comparison, XML validation and reviewer disposition. Put the
  48 and 160 px contact sheets and supporting proof under `tests/_temp/overhaul/<stream>/`.

## Review by stream

The baseline inventory in `tests/_temp/icon-review/pages.json` matches all 115 SVG files and
their owning pages' thumbnail paths. It contains 4 unit, 14 chapter and 97 lesson illustrations.
The table covers every illustration in each stream. Scientific review assignments were
`spec_a` (Chapters 1-3), `spec_b` (Chapters 4-9), `spec_c` (Chapters 10-13 and Units 3-4),
and `spec_d` (Chapter 14 and Units 1-2). Scientific rechecks were `spec_intro`, `spec_repairs`,
and `spec_last`. Visual quality assignments were `quality_b` (Chapters 4-6, 9, 10 and 12,
and Units 3-4), `quality_a` (the remaining groups), and `quality_last` (07.05 and 11.04 final).
Each stream disposition in the table applies to every image in its gallery group, including
images noted as rechecked. `integration_review` covered the combined result. Separate agents reviewed the
science and visual result before integration.

The group sheets are in `tests/_temp/overhaul/proof/out/`. The other evidence paths are
relative to `tests/_temp/overhaul/`. The full set and the page links are in
[gallery.md](../../gallery.md). The [thumbnail_overhaul.webp](../../screenshots/thumbnail_overhaul.webp)
contact sheet lets readers compare neighbors in book order.

| Stream | SVGs | Science and visual disposition | Proof |
| --- | ---: | --- | --- |
| Units 1 and 2 | 2 | Passed. Compared the 1UBQ fold and the 1HEW inhibitor in the lysozyme groove with same-view projections. | `units.png`, `units12/` |
| Units 3 and 4 | 2 | Passed. Checked the extracellular glycan and the eye section. Rechecked the glycoprotein against the revised Chapter 13 opener. | `units.png`, `units34/` |
| Chapter 1 | 10 | Passed on recheck. Corrected the energy track projection and NaCl geometry, replaced the graphite subject with N2, and clarified the glycerol-phosphate bridge. Independently matched the 1BNA backbone and pair projections. | `ch01.png`, `revise_intro/`, `chemistry/`, `lipid_detail/` |
| Chapter 2 | 9 | Passed on recheck. Clarified HA and A- in the flask, separated bicarbonate bonds and kept the titration curve editable. | `ch02.png`, `revise_intro/`, `chemistry/` |
| Chapter 3 | 6 | Passed on recheck. Corrected the alanine charges, the indole ring and the peptide carbonyls. | `ch03.png`, `chemistry/` |
| Chapter 4 | 9 | Passed. Compared the fold, helices and secondary structure views with their coordinates. | `ch04.png`, `ch04/coordinate-comparison.png` |
| Chapter 5 | 13 | Passed. Checked the column, separated bands, support beads and distinct capture mechanisms. | `ch05.png`, `ch05/` |
| Chapter 6 | 7 | Passed. Checked the shared energy endpoints, different barrier heights and physical direction of piston movement. | `ch06.png`, `ch06/` |
| Chapter 7 | 6 | Passed on recheck. The 07.04 redraw intentionally retains the baseline guide coordinates at the mathematically derived half-rate landmark. Avidin-biotin from 2AVI supersedes the cobalt view returned for donor clarity in 07.05. | `ch07.png`, `biotin/comparison.png` |
| Chapter 8 | 4 | Passed on recheck. A tighter 6PFK crop makes the regulatory pocket and bound ligand distinct in grayscale. | `ch08.png`, `clarify_sites/` |
| Chapter 9 | 4 | Passed. Compared the ATCase subunit assembly and the heme iron contacts with their structures. | `ch09.png`, `ch09/` |
| Chapter 10 | 9 | Passed. Checked the glucose configurations, linked rings and branched glycans against the chemistry and SNFG convention. | `ch10.png`, `ch10/` |
| Chapter 11 | 8 | Passed on recheck. Clarified the RNA pairing gaps and extraction tube rim occlusion. The H and OH at C2' in 11.04 were too small and now use larger labels with direct bonds. | `ch11.png`, `nucleic_detail/`, `sugar_labels/comparison.png` |
| Chapter 12 | 4 | Passed. Checked the opposed bilayer leaflets, the three tricaprylin ester links, the filled micelle core and the position of cholesterol. | `ch12.png`, `ch12/review.md` |
| Chapter 13 | 11 | Passed on recheck. Clarified transporter ion count and access. A nanodisc cutaway replaced an opener too similar to the Unit 3 glycoprotein. | `ch13.png`, `membrane/` |
| Chapter 14 | 11 | Passed on recheck. Darkened the 1A52 estradiol pocket. Clarified the experimental state of capsaicin-bound TRPV1 in 7LPE and corrected its species to rat in the lesson. | `ch14.png`, `ch14/source-comparison.png`, `signal_detail/` |

The independent 1BNA check reproduced 24 sugar coordinates and 12 pairings in the Chapter 1
side view and 486 heavy-atom positions in the Chapter 11 overview within 0.005 SVG units.
Both camera frames and duplex projections passed the right-handed checks.

## First redraw closeout

All 115 illustrations passed scientific and visual review.

The strict build passed. Integration verified all 115 front-matter mappings, parsed all SVGs
and confirmed that each built page received the intended artwork. The geometry report records
a change for every drawing. See
`tests/_temp/overhaul/proof/out/geometry.tsv` and `validation.txt` in the same directory.

The browser pass checked all 115 built thumbnails, 18 cards and 115 gallery entries at
390 x 844 and 1366 x 768 in both themes. It also checked that 45 pages without thumbnail data
had no intro image. All four configurations passed. See
`tests/_temp/overhaul/delivery/results.json`.

The credits review verified 22 PDB entries and 44 unique local credit links. Source
evidence is in each SVG and in [credits.md](../../../books/biochem/credits.md#thumbnail-artwork).
The [CHANGELOG.md](../../CHANGELOG.md) records the overhaul.

## Enzyme surface revision

The instructor found the original surface reductions too cartoonish. The five replacement
views below supersede their earlier reviews. Codex compared each one with the projected
centers from `illustrate` 26.12.0 and inspected the color and grayscale renders. The
[comparison sheet](../../screenshots/enzyme_thumbnails.webp) includes the previous version,
the Goodsell vector export and the revised image. These checks cover the rendered artwork.
They do not establish how students interpret the images.

| View | Correction and recheck |
| --- | --- |
| Unit 2, 1HEW | Kept all 43 inhibitor heavy atoms. Deepened the middle sugar so the chain crosses the blue cleft clearly. |
| 4.1, 5Y02 | Replaced the smooth dimer envelope with projected atoms of chains A and B. The two faces of the interface differ in lightness. |
| Chapter 8, 1CHO | Darkened chymotrypsin under the peach ovomucoid domain. The inhibitor loop remains distinct at 48 px. |
| 8.3, 6PFK | Cut away the foreground through the ligand center. The nine ligand atoms remain in place. The nearest remaining contacts to A and B measure 2.86 and 2.76 angstroms. |
| Chapter 9, 1ZA1 | Compared atomic and residue views. Two catalytic trimers and the lateral regulatory dimers separate in side view. All six CTP molecules retain atomic coordinates. |

Projected centers differ from the renderer by at most 0.05 units per axis on the 160-unit
canvas. The [rebuild](../../THUMBNAIL_ART.md#rebuild-the-five-enzyme-views) reproduced all
five enzyme views from the source structures. The strict build and the four browser configurations passed again.

The SVG creator skill's local references informed the review. Under `references/local-only/`,
`scientific_illustration/A_Handbook_of_Biological_Illustration-1988.md` covers clarity and
depth through edge weight (lines 278-294). The section on grouping and reuse in
`svg_authoring/Generative_Art_with_JavaScript_and_SVG-2024.md` (line 2349) informed the
separate silhouette and surface layers.

## Binding and transport review

The [nine phone review decisions](../active/biochemistry_thumbnail_revision.md#phone-review-and-revisions)
supersede the earlier section notes for 5.3.4, 5.3.5, 7.5, 10.6, 13.8, 13.10, 14.1, 14.3 and
14.4. The [comparison sheet](../../screenshots/binding_thumbnails.webp) shows each previous
image, its scientific reference, the replacement and color and grayscale phone previews.
The [rebuild instructions](../../THUMBNAIL_ART.md#binding-and-transport-views) explain how
to regenerate the eight coordinate views and edit the nickel site.

- Checked the projected endpoints of 33 ATP, 17 biotin and 23 estradiol bonds against the
  deposited connectivity. The ribose spacer in 5.3.4 is illustrative. In 5.3.5 two histidine
  nitrogens and four chelator donors surround the nickel. At phone size the ligand outlines
  and metal center carry the meaning. Use the larger views to count bonds and donors.
- Kept the galactose C1 to GlcNAc O3 connection in the galectin view. The sugar pair
  separates from the protein in grayscale. The avidin and estrogen receptor cutaways
  retain protein contacts with their ligands.
- Rejected a Kv1.2 view that hid the lower opening. The replacement uses the opposing
  pore domains from assembly 1. The four selected sites locate the pore. The LacY
  section through bound thiodigalactoside opens only toward the cytoplasm.
- Compared the coarse EGF receptor and G protein complex views with full heavy-atom
  projections. Both preserve the interface and the location of the partner. The
  simplified surface communicates overall arrangement. It omits side-chain detail.
- Rechecked both DNA projections against 1BNA. The 11 successive steps on each strand
  have right-handed twist. Both cameras preserve that handedness. The 24 paired sugar
  positions and the 486 depth-ordered atom positions agree to SVG rounding precision.
- Rebuilt the five enzyme views after sharing the projection and residue-centroid code.
  The strict local build and SVG checks passed for all 115 page mappings. The updated
  credits cover 25 PDB entries. Local gallery and documentation links resolved.
- After [retiring the historical pages](student_first.md#historical-pages), Chromium
  checked 153 built pages, including 115 summaries, 18 cards and 38 pages without
  intro images, plus all 115 gallery entries. Phone and laptop layouts passed
  in both themes. Inspected the nine revised thumbnails beside their phone headings.
  Local browser results are in `tests/_temp/overhaul/delivery/results.json`.

## Unit and chapter overview review

The [comparison sheet](../../screenshots/overview_thumbnails.webp) pairs each of the 18
previous overviews with its revision and 72 and 48 px previews. The
[composition tables](../active/biochemistry_thumbnail_revision.md#unit-illustrations)
describe the subjects. The 97 lesson illustrations retain their close focus.

- Connected structure to experimental evidence in the protein and enzyme units. The gel
  lanes and rate plot are illustrative. The purification column, peaks and tubes preserve
  blue-before-amber elution order. The collection rims and menisci share the column view.
- Checked both L stereocenters and the trans peptide bond in the Ala-Ser model. Projected
  all three crambin disulfides with the backbone camera. The chymotrypsin inset uses the
  deposited 1CHO contact between Ser195 OG and the Leu18 carbonyl carbon. The dotted
  line indicates proximity. Rebuilt the five enzyme SVGs and checked that the overview
  plots and contact inset survive regeneration.
- Separated the micelle from the bilayer and the RNA hairpin from the B-DNA duplex at
  phone size. Rechecked 1BNA against the projected 486 atoms and all 11 steps per strand.
  The duplex group uses translation and uniform positive scaling. The nanodisc channel
  is schematic. The rhodopsin cutaway projects retinal and Lys296 NZ from 1U19.
- Reviewed the strict build and all 115 SVGs. Chromium checked 153 pages, 18 cards and
  115 gallery entries at 390 and 1366 px in both themes. Inspected the rendered phone
  cards, summary views and the overview comparisons. At phone size the contact inset
  locates the interaction. Open the SVG to inspect individual atoms.

The SVG creator skill references under `references/local-only/` informed this pass.
`scientific_illustration/A_Handbook_of_Biological_Illustration-1988.md` (lines 285-295)
informed lighting and overlaps. The ellipse construction in
`object_construction/How_to_Draw_Drawing_and_Sketching_Objects_and_Environments_from_Your_Imagination-2013.md`
(lines 1566-1578) guided the tube rims. The grouping discussion in
`svg_authoring/Generative_Art_with_JavaScript_and_SVG-2024.md` (lines 2346-2354)
guided separation of molecular projections and diagrams.

## Overlapping sectors

The [sector comparison](../../screenshots/sector_thumbnails.webp) shows the next revision
of the same 18 overviews. The [gallery](../../gallery.md) shows them with the 97 unchanged
section drawings. Each overview uses curved divisions behind independently scaled views.
The illustrator can move the named groups in the SVG without changing the page layout.

- Reviewed the boundaries at 160, 72 and 48 px. Shifted the glucose chair away from
  membrane sugars in Unit 3. Kept the paired bases and RNA loop clear of the DNA surface
  in Chapter 11. Moved the assay pipette clear of the lysozyme groove in Unit 2.
- Rechecked both 1BNA sugar traces, the 486 projected atoms and the right-handed steps of
  both strands. Unit 3 and Chapter 11 use translations and positive uniform scale for DNA.
- Regenerated all five enzyme views and inspected the results. The independent inset
  colors in Chapter 8 survive regeneration alongside the reciprocal plot and contact leader.
- The strict build and SVG validation passed. Chromium loaded all 115 gallery entries,
  115 summary images and 18 cards across 153 built pages in both themes on phone and laptop.
  The small previews show the subjects and their arrangement. The linked SVGs show the
  chemistry in detail.

The same illustration handbook passage on overlap and SVG grouping passage cited above
guided the continuous foreground edges and independently editable sector views.
