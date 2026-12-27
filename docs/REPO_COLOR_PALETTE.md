# Repository color palette

Biochemistry Lecture purple `#6B638F` anchors the masthead in both modes and colors the catalog and
unnumbered book headings in light mode. Bright purple `#A719DB` marks the current sidebar item and
focus outlines in light mode. Dark mode uses lighter accents for links, current items, and focus.
The stylesheet defines the color roles and applies them to the textbook and Material controls.
[books/assets/textbook-colors.css](../books/assets/textbook-colors.css)

## Unit colors

Unit accents color headings, links, card titles, and breadcrumb links. Each unit keeps its number
and title in the navigation. [Unit cards](../books/assets/textbook-cards.css) fade from
the unit wash to the light or dark surface. Chapter and section cards mix equal parts wash
and page background. Hovering or focusing a heading brings the full wash behind the card.
The table measures each accent against the full wash, the least contrasting card background.

| Biochemistry unit | Light accent | Light wash | Dark accent | Dark wash | Card title contrast (light / dark) |
| --- | --- | --- | --- | --- | --- |
| 1. Proteins | `#4D5189` | `#EFEDF8` | `#B3B6E6` | `#302D43` | 6.36:1 / 6.80:1 |
| 2. Enzymes | `#5F587E` | `#F2EFF8` | `#BCB3E6` | `#352D45` | 5.80:1 / 6.65:1 |
| 3. Macromolecules | `#794D89` | `#F6EFF8` | `#D8B3E6` | `#3B2D45` | 5.75:1 / 6.99:1 |
| 4. Other | `#7A486D` | `#F8EEF5` | `#E6B3D8` | `#3E2D3E` | 6.23:1 / 7.16:1 |

## Text and interaction contrast

The house text target is 5.5:1. The ratios below use the foreground and background assigned to each
role in the stylesheet. [COLOR_CONTRAST_ACCESSIBILITY.md](COLOR_CONTRAST_ACCESSIBILITY.md)

| Use | Light foreground / background | Ratio | Dark foreground / background | Ratio |
| --- | --- | ---: | --- | ---: |
| Masthead text | `#FFFFFF` / `#6B638F` | 5.52:1 | `#FFFFFF` / `#6B638F` | 5.52:1 |
| Reading text | `#272334` / `#FFFFFF` | 15.26:1 | `#EEEBF5` / `#211E2B` | 13.88:1 |
| Card description, lowest contrast | `#555064` / `#EFEDF8` | 6.67:1 | `#C4BDD2` / `#3E2D3E` | 7.01:1 |
| Active card link, lowest contrast | `#8215A8` / `#EFEDF8` | 6.92:1 | `#EDBAFF` / `#3E2D3E` | 7.92:1 |
| Current sidebar text | `#A719DB` / `#FFFFFF` | 5.52:1 | `#E4A9FA` / `#211E2B` | 8.83:1 |
| Current breadcrumb text | `#8215A8` / `#F2E8FA` | 6.75:1 | `#EDBAFF` / `#412C4C` | 7.74:1 |

The card focus outline measures at least 4.77:1 in light mode and 6.88:1 in dark mode against
the unit washes. Print uses black and dark gray text on white. Forced-colors mode uses system
colors for text, links, and focus.
