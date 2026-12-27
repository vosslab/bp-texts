# JSmol and PDB imaging

Use a Goodsell illustration to show where a ligand sits on a protein. Keep a labeled close-up
when students need individual contacts. Add a rotatable view when changing the viewing angle
helps students answer a question.

In the [taste lesson](../books/biochem/ch14/14.08.md), choose **Explore in 3D** beside
TAS1R3. Switch to **Binding site** and rotate the sugar. **Back to lesson** returns to the
same figure. The reader downloads JSmol only when opening a model. All files are served by
the textbook, including the illustration and PDB that remain available without JavaScript.

## Add a model

1. Put a PDB and a WebP with the same basename in the lesson's `_assets/` directory.
   Add a `_state.txt` file only to preserve an iCn3D exercise.
2. Add one annotated Markdown link on its own line, separated from other text by blank lines.
   The text becomes the model title. A plain PDB link remains an ordinary download.

   ```markdown
   [Phospholipid nanodisc](13.06_assets/phospholipid_nanodisc_icn3d.pdb){: .bp-model data-view="nanodisc" }
   ```

3. When reusing an illustration with another name, add `data-poster="sucrose_bound_tas1r3.webp"`
   after `data-view="sucrose"`. Give the WebP filename only. The build reads both files from
   the same lesson folder. Put the attribution beside the figure.
4. Choose a view from [molecular_views.yml](../devel/molecular_views.yml). Review the atom
   names and model numbers before reusing a view. To add a view, supply an ordered list of
   scenes with a button `label`, heading `name`, question in `detail` and Jmol `script`.
   The first scene opens automatically. The controller clears previous representations and
   resets the camera before each scene. Keep data loading in the controller.

| View key | Intended coordinates and selections |
| --- | --- |
| `protein` | A single protein with a sequence-colored ribbon and space-filling model |
| `capsid` | Chlorella capsid domains on chain A, residues 25-146 and 185-319 versus 326-515 |
| `silk` | Silk trimer or hexamer, with chain colors and Arg and Tyr side chains |
| `binder` | Thrombin on chain A and the smaller predicted binder on chain B |
| `dna` | Clr with nucleic acid strands and a base-stick view |
| `alignment` | Two superposed structures, colored by model even when chain IDs match |
| `plp` | Docked pyridoxal phosphate, identified by `[LIG]` or `[UNL]` in either frame |
| `lipid` | Bicelle with `[DMP]` and `[C6D]`, plus a phosphorus-only view |
| `nanodisc` | Lipids in frame 1, scaffold proteins in frames 2 and 3 |
| `lps`, `peptidoglycan` | Chemical structures composed entirely of HETATM records |
| `sucrose` | TAS1R3 with sucrose and three labeled residues |

The build reports the lesson and line for an unknown view, broken marker, missing file or
duplicate viewer. Correct the source in that lesson. To refer to the same viewer from another
page, link to the lesson with the fragment `#model-` followed by the PDB basename without its
extension. See [Interactive models](../books/biochem/front/interactive_models.md).

## Choose the source files

These files serve different purposes in the TAS1R3 example.

| File | Use |
| --- | --- |
| [sucrose_bound_tas1r3_icn3d.pdb](../books/biochem/ch14/14.08_assets/sucrose_bound_tas1r3_icn3d.pdb) | Original coordinates for the illustration, viewer and download |
| [sucrose_bound_tas1r3.json](../devel/illustrations/sucrose_bound_tas1r3.json) | Editable Goodsell camera, colors, atom sizes and outlines |
| [sucrose_bound_tas1r3.webp](../books/biochem/ch14/14.08_assets/sucrose_bound_tas1r3.webp) | Illustration students see on the page |
| [sucrose_bound_tas1r3_icn3d_state.txt](../books/biochem/ch14/14.08_assets/sucrose_bound_tas1r3_icn3d_state.txt) | Optional iCn3D commands for restoring the original close-up |

The PDB works on its own. JSmol reads the coordinates and uses Jmol commands for its views.
The Goodsell JSON and iCn3D text file each belong to their own renderer.

For a new figure, identify the student question first. Check the assembly, model, chains,
residue numbers and ligand names against the source. Keep the original coordinates with the
lesson and the rendering scene in [devel/illustrations/](../devel/illustrations/). Record the
source, authors, reuse terms and any changes beside the figure as described in
[FILE_FORMATS.md](FILE_FORMATS.md#item-credits).

## Render a Goodsell illustration

The example uses the AlphaFold model for UniProt Q7RTX0 with sucrose docked using SwissDock
and AutoDock Vina. The lesson credits Henry Jakubowski and Patricia Flatt. The source model's
license is unstated. Preserve the docked coordinates when rebuilding the figure. The protein
sequence alone cannot recover the position of the sugar.

Build `illustrate` with `cargo build --release --locked` in the local
`goodsell-oxillustrate-rs` checkout. Run the example below from the textbook repository root.
Adjust the executable path if the renderer lives elsewhere.

This PDB has 31 blank B-factor fields. The renderer needs numeric values there, so the
command fills only the blanks in a temporary copy. The download retains all original values.
Other PDB files with complete fields can go straight to `illustrate`.

```sh
assets=books/biochem/ch14/14.08_assets
illustrate="$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate"
mkdir -p LOCAL_ONLY
work=$(mktemp -d LOCAL_ONLY/tas1r3.XXXXXX)
awk '/^(ATOM  |HETATM)/ && substr($0,61,6) ~ /^ +$/ {
    $0 = substr($0,1,60) "  0.00" substr($0,67)
} { print }' "$assets/sucrose_bound_tas1r3_icn3d.pdb" > "$work/model.pdb"
"$illustrate" "$work/model.pdb" --style goodsell \
    --scene devel/illustrations/sucrose_bound_tas1r3.json \
    --output "$work/sucrose_bound_tas1r3.webp"
printf 'Review %s\n' "$work/sucrose_bound_tas1r3.webp"
```

Select `--style goodsell` explicitly. With `illustrate` 26.12.0 the 1200 by 900 scene trims to
a 996 by 812 WebP at quality 90. Use quality 90 or 95 for book rasters. Render again from the
coordinates when changing the scene to avoid recompressing an existing WebP.

The scene rotates the model by `[180, 45, 0]` and colors the protein purple. It enlarges the
gold carbon and red oxygen atoms of sucrose so students can find the pocket. Explain this
scale change in the caption. Compare the result with the lesson at phone and desktop sizes.
Once reviewed, copy the WebP into the lesson's `_assets/` directory.

## Explore the binding pocket

The viewer adapts the representation choices in Neil Voss's Biology Problems example,
`problems/biochemistry-problems/protein_structure/lysozyme_jsmol_representation.pgml`.
Students choose a view to answer a question about the same PDB.

| View | What to look for |
| --- | --- |
| Ribbon | Follow the backbone to the sugar. |
| Space-fill | Rotate the surface to find the pocket. |
| Binding site | Compare the positions of Cys499, Ser500 and Cys521 with the sugar's oxygen atoms. |

<!-- screenshots:begin (managed by screenshot-docs) -->
[![TAS1R3 binding site showing Cys499, Ser500 and Cys521 near docked sucrose](screenshots/tas1r3_jsmol_binding_site.webp)](screenshots/tas1r3_jsmol_binding_site.webp)
<!-- screenshots:end -->

To preview the same page locally, build the site and serve the output over HTTP.

```bash
./devel/build_github_pages.sh
source source_me.sh && python3 -m http.server 8123 --bind 127.0.0.1 --directory dist
```

Visit `http://127.0.0.1:8123/biochem/ch14/14.08/#model-sucrose_bound_tas1r3_icn3d`.
Switching views or returning from the illustration reuses the same loaded coordinates.

## Recreate the binding site

The published viewer offers the three buttons above. To experiment with different selections,
open the linked PDB in a separate Jmol console and run the following commands. The camera
and selections apply specifically to this model.

```text
select all; label off; spacefill off; wireframe off; cartoon off
reset; set zoomLarge false
select protein and (499:A or 500:A or 521:A)
wireframe 0.17; spacefill 19%; color atoms [x8569B4]
select (499:A and *.SG) or (500:A and *.O) or (521:A and *.CB)
label %n%r; color labels [x362652]; font label 15 SansSerif Bold
set labelOffset 0 14; set labelFront
select 499:A and *.SG; set labelOffsetExact -23 -34
select [LIG] and not hydrogen; color atoms [xF4AE1D]
select [LIG] and oxygen; color atoms [xE83222]
select [LIG] and not hydrogen; spacefill 25%; wireframe 0.13
rotate y -38; rotate x 10
center {[LIG] or 499:A or 500:A or 521:A}; zoom 1580
select all
```

**Check the ligand selection.** In this PDB, both Met1 and sucrose use chain A, residue 1.
Selecting `1:A` includes 39 atoms. Selecting `[LIG]` isolates the 31 sucrose atoms. The
command `print {[LIG]}.count` checks that selection. For another structure, inspect the
residue names and chain IDs before reusing the script.

The complete model has 6,595 atoms, including 6,564 protein atoms. The close-up displays
23 nonhydrogen atoms of sucrose and 18 atoms from the three labeled residues. These positions
come from a docking prediction. The script shows proximity and makes no hydrogen-bond
calculation.

## Check a replacement

- Compare the original and replacement at lesson size. Verify the ligand, orientation, labels,
  scale and source credit. Retain labeled diagrams that supply evidence for a question.
- Check the WebP and PDB download with JavaScript disabled. For a saved iCn3D view, follow
  [interactive_models.md](../books/biochem/front/interactive_models.md#open-a-saved-model).
- Exercise view changes, drag rotation, keyboard controls, zoom, reset and return to the
  illustration. Check labels at phone width and controls at 200% text size.
- Build the site and run the [browser checks](../tests/playwright/molecular_viewer.spec.ts).
  They cover the TAS1R3 selection, membrane models, navigation and loading failures.
  For a new scene check its visible atoms and inspect the image. Jmol interprets an integer
  sphere radius in different units than a decimal radius. Use `spacefill 2.0` for two angstroms.

```bash
source source_me.sh && python3 -m mkdocs build --strict
source source_me.sh && ./node_modules/.bin/playwright test molecular_viewer.spec.ts
```

## Maintain the local runtime

The Python build uses [jsmol-16.5.11.zip](../devel/vendor/jsmol-16.5.11.zip) directly.
It requires no renderer, Java installation or network access. The HTML5 loader, readable
loader source, matching `j2s/` JavaScript tree and notices are published under
`assets/jsmol/`. Each viewer links to `NOTICE.txt`, which includes the upstream Jmol
copyright and LGPL text and the jQuery license.

To reproduce the archive, get the binary distribution described in
[Download Jmol](https://jmol.sourceforge.net/download/). The packaging script checks the
release and jQuery license against pinned SHA-256 values before reading the nested
`jsmol.zip`. Run from the repository root.

```bash
mkdir -p LOCAL_ONLY/jsmol
base=https://downloads.sourceforge.net/project/jmol/Jmol/Version%2016.5/Jmol-16.5.11
curl -fL "$base/Jmol-16.5.11-binary.zip" -o LOCAL_ONLY/jsmol/release.zip
curl -fL https://registry.npmjs.org/jquery/-/jquery-3.7.1.tgz -o LOCAL_ONLY/jsmol/jquery.tgz
tar -xzOf LOCAL_ONLY/jsmol/jquery.tgz package/LICENSE.txt > LOCAL_ONLY/jsmol/jquery.txt
source source_me.sh && python3 devel/package_jsmol.py LOCAL_ONLY/jsmol/release.zip LOCAL_ONLY/jsmol/jquery.txt
```

For upgrades, review the [Jmol release files](https://sourceforge.net/projects/jmol/files/)
and bundled dependencies, update the pins and notices in
[package_jsmol.py](../devel/package_jsmol.py), then change the archive path in
[textbook_models.py](../devel/textbook_models.py). Check all views over HTTP. Confirm
that every runtime request stays under the site prefix and all controls still work after
navigating away and back. Restore the previous matched archive if those checks fail.
