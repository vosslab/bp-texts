# pH and buffers

*BCHM 355/455 Biochemistry &middot; Lecture 02C and 02D*

An enzyme's activity can depend on whether a single side chain carries a proton. To study that
enzyme, we need to know how pH affects protonation and how to keep the pH steady during a reaction.
A buffer helps by taking up or releasing protons as the reaction proceeds.

## Reading the pH scale

Water molecules exchange protons, producing a small amount of hydronium and hydroxide.

**2 H<sub>2</sub>O &rightleftharpoons; H<sub>3</sub>O<sup>+</sup> + OH<sup>&minus;</sup>**

In dilute aqueous solutions, **pH &asymp; &minus;log<sub>10</sub>[H<sub>3</sub>O<sup>+</sup>]**,
using the molar concentration as the numerical input. The formal definition uses hydrogen ion
activity. We use H<sup>+</sup> as shorthand for a proton in water.

At 25 &deg;C, the product [H<sub>3</sub>O<sup>+</sup>][OH<sup>&minus;</sup>] is about
10<sup>&minus;14</sup> M<sup>2</sup>. A neutral solution has equal hydronium and hydroxide
concentrations, each about 10<sup>&minus;7</sup> M at this temperature. That gives pH 7.
At other temperatures, the concentrations for neutrality can change together.

To compare two solutions, subtract their pH values in the order **higher pH minus lower pH**.
The result is the exponent in the hydronium ratio. For example, pH 5.2 is 1.5 units below pH 6.7,
so the pH 5.2 solution has 10<sup>1.5</sup> &asymp; 32 times as much hydronium.

## From pH to protonation

A Br&oslash;nsted acid donates a proton and a Br&oslash;nsted base accepts one. When the weak acid
HA donates a proton to water, the resulting A<sup>&minus;</sup> is its conjugate base.

**HA + H<sub>2</sub>O &rightleftharpoons; H<sub>3</sub>O<sup>+</sup> + A<sup>&minus;</sup>**

The dissociation constant *K*<sub>a</sub> describes this equilibrium. Using the numerical values
of the equilibrium concentrations in mol/L gives the dilute-solution approximation
*K*<sub>a</sub> &asymp; [H<sub>3</sub>O<sup>+</sup>][A<sup>&minus;</sup>]/[HA].
The negative base-10 logarithm of *K*<sub>a</sub> is p*K*<sub>a</sub>. A stronger acid has a larger
*K*<sub>a</sub> and a lower p*K*<sub>a</sub>.

Solving the equilibrium expression for hydronium and taking the negative logarithm gives the
**Henderson&ndash;Hasselbalch equation** in concentration form.

**pH &asymp; p*K*<sub>a</sub> + log<sub>10</sub>([A<sup>&minus;</sup>]/[HA])**

Put the **conjugate base above the acid** in the ratio. At pH = p*K*<sub>a</sub>, the logarithm
is zero and the two forms are equally abundant. One pH unit above p*K*<sub>a</sub>, the conjugate
base is ten times as abundant as the acid. One unit below, the acid is ten times as abundant.
The same logic applies to positively charged acids such as protonated histidine. For a
histidine side chain with p*K*<sub>a</sub> 6.0 at pH 7.0, about ten side chains are neutral for
every one that is positively charged. The surroundings of a side chain in a protein can shift
its p*K*<sub>a</sub> and change that ratio.

## How a buffer responds

A buffer uses both members of a conjugate pair. Added hydronium converts A<sup>&minus;</sup>
to HA. Added hydroxide converts HA to A<sup>&minus;</sup> and forms water. In both cases the
buffer consumes much of the added strong acid or base, and the pH changes as the ratio shifts.

![Acetic acid titration curve showing a shallow region around half-equivalence and a steep rise at equivalence.](titration.svg)

*Figure 1.* Calculated titration of 0.100 M acetic acid with 0.100 M NaOH at 25 &deg;C.
The horizontal axis counts moles of hydroxide added per mole of acetic acid initially present.
At 0.50 equivalents, acetic acid and acetate are present in nearly equal amounts and the pH is
about 4.76. The shaded band spans p*K*<sub>a</sub> &plusmn; 1, where adding hydroxide changes
pH relatively slowly. At 1.00 equivalent, the added hydroxide matches the starting amount of
acid. The pH there is about 8.7 because acetate accepts protons from water, producing hydroxide.
Beyond equivalence, excess hydroxide sets the pH.

A conjugate pair buffers most effectively near its p*K*<sub>a</sub>. The range
p*K*<sub>a</sub> &plusmn; 1 is a rule of thumb, where the ratio of conjugate base to acid runs
from 1:10 to 10:1. At the same pH, a more concentrated buffer can absorb more added acid
or base because it contains more of both forms. Once one form is nearly depleted, pH changes
more rapidly.

## Choosing and making a buffer

For an enzyme assay near pH 7, the phosphate pair H<sub>2</sub>PO<sub>4</sub><sup>&minus;</sup> /
HPO<sub>4</sub><sup>2&minus;</sup> has a p*K*<sub>a</sub> near the target. In blood, the
bicarbonate system couples proton transfer to dissolved CO<sub>2</sub>. The lungs regulate
CO<sub>2</sub> and the kidneys regulate bicarbonate, helping maintain blood pH.

Suppose you need 100 mL of 0.12 M acetate buffer at pH 5.06. How much acetic acid should you
convert to acetate?

1. With p*K*<sub>a</sub> 4.76, the target acetate-to-acid ratio is 10<sup>5.06&minus;4.76</sup>
   &asymp; 2.0. That is two parts acetate for one part acetic acid.
2. The solution needs 0.12 mol/L &times; 0.100 L = 0.012 mol of the pair. Two-thirds of that
   total, 0.008 mol, must end up as acetate.
3. Start with 0.012 mol acetic acid and add 0.008 mol hydroxide. Each mole of hydroxide converts
   one mole of acid. Bring the solution to its final volume and verify the pH at the assay
   temperature.

--8<-- "biochemistry/practice.html"

## Sources and further reading

This lesson follows Neil Voss's BCHM 355/455 lectures 02C (pH) and 02D (Buffers). The lesson,
worked examples, and calculated figure are original BP Texts material released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Read the locally available [section 2.3: pH and Buffers](text/02/2.3.md),
[section 2.4: Weak Acids and Bases, pH and pKa](text/02/2.4.md), and
[section 2.5: Buffering against pH Changes in Biological Systems](text/02/2.5.md)
alongside this lesson.

- Kevin Ahern, Indira Rajagopal, and Taralyn Tan review water ionization, pH, and buffer behavior
  in [LibreTexts section 2.3, pH and Buffers](https://bio.libretexts.org/@go/page/154179).
- Henry Jakubowski and Patricia Flatt develop acid dissociation and titration in
  [LibreTexts section 2.4, Weak Acids and Bases, pH and pKa](https://bio.libretexts.org/@go/page/154180)
  and describe physiological buffers in
  [section 2.5, Buffering against pH Changes in Biological Systems](https://bio.libretexts.org/@go/page/154181).
- Apply the protonation rules to amino acids and peptides in Henry Jakubowski's
  [LibreTexts section 3.2, Amino Acid Charges](https://bio.libretexts.org/@go/page/154186).
