# Molecular views in the textbook

This work completes model viewing for the local coordinates identified in
[the textbook plan](../active/student_first_independent_textbook.md#m4-independent-reading-and-models). A student can open a structure from a figure, explore it
and return to that exact place in the lesson. The ordinary reading path needs no molecular
runtime. The book retains downloads and the original views used by iCn3D exercises.

## Implementation and acceptance checks

| Task | Implementation | Proof of completion |
| --- | --- | --- |
| Connect lessons | Mark one PDB link per model in the five affected lessons. Supply Goodsell views for the two structures without a still. | Each of the 21 local PDBs has one entry, a usable image and a direct download. |
| Build the viewer pages | Generate a separate HTML page beside each PDB. Validate the scene, image, path and return anchor during the Python build. | Strict builds succeed from a fresh copy, including at the Pages subpath. Broken inputs fail with the source location. |
| Package JSmol | Include a versioned local runtime, provenance, license notices and a repeatable packaging command. | The site builds offline. Loading a lesson requests no JSmol files. The viewer uses local scripts and coordinates. |
| Author views | Define shared scenes for proteins, assemblies, alignments, docking results, membrane models and carbohydrates. Keep the sugar close-up specific to TAS1R3. | Open every view. Check all model frames and the expected selections, including multi-model files and structures without protein atoms. |
| Cover interaction | Provide drag and keyboard controls, scene reset, illustration toggle and a visible error state. | Test returning to the figure, reusing coordinates, small screens, zoom, script failures and reading without JavaScript. |
| Document use | Update the book instructions, authoring guide, example, credits and local verification record. | A maintainer can add a model and reproduce the rendering and viewer checks without the prototype directory. |

## Completed implementation

- **Lesson authors** can use [the model link format](../../JSMOL_AND_PDB_IMAGING.md#add-a-model)
  for all five lessons. The two supplementary single-chain models have their own editable
  [Goodsell scenes](../../../devel/illustrations/). The 19 saved iCn3D views remain optional.
- **Build maintainers** own [the hook](../../../devel/textbook_models.py),
  [runtime packaging](../../../devel/package_jsmol.py) and the
  [invalid-input checks](../../../tests/test_textbook_models.py). A marker generates one HTML
  page, its return link and the lesson controls. All runtime files come from the local archive.
- **Science editors** own [12 sets of views](../../../devel/molecular_views.yml). The
  [browser checks](../../../tests/playwright/molecular_viewer.spec.ts) protect the
  sugar and membrane selections. Inspect new scenes at lesson scale and check their
  selections against the coordinates before accepting new artwork.
- **Interface maintainers** own the [page](../../../overrides/partials/molecule.html)
  and [controls](../../../books/assets/molecules/). Test the static page, keyboard controls
  and camera reset whenever changing the viewer or the runtime.

## Local verification

The clean preview follows the [historical page record](student_first.md#historical-pages).
It builds with strict link checking. Its 176 HTML documents include 21 viewer pages.
Each viewer uses one PDB request across its scenes. Chromium rendered all 51 scenes under
`/bp-texts/` with off-site requests blocked. The check included nonempty canvases and
visible atom selections. The bicelle view displayed 84 phosphorus atoms per species.
The nanodisc retained both scaffold chains. The TAS1R3 close-up showed 23 sucrose atoms
and 18 atoms from three residues.

Checked the taste lesson and viewer at 320, 375, 768 and 1160 CSS pixels and with 200% text.
The [guide](../../JSMOL_AND_PDB_IMAGING.md) includes the built screenshot, reproduction
commands, and the runtime update procedure. The [download test](../../../tests/playwright/molecular_viewer.spec.ts)
opens the local lesson, downloads both the TAS1R3 PDB and its saved view, and checks
the selected atom against the ligand coordinates. This verifies the pair locally.
It makes no claim about playback in the external iCn3D application.
