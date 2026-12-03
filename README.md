# EduLib — Website UI Redesign & Usability Improvement

A complete UI/UX redesign of **EduLib** (University Digital Library & Course Reserves Portal), transforming a cluttered legacy table-based website into a modern, accessible, and responsive web experience across **Desktop (`1280px`)**, **Tablet (`768px`)**, and **Mobile (`390px`)**.

## 1. Heuristic Evaluation (Before)

Evaluated against **Jakob Nielsen's 10 Usability Heuristics** ([full report](docs/01-heuristic-evaluation.md)), identifying 7 key issues including buried search, 11 competing nav links, low-contrast metadata, and non-responsive fixed-width tables.

![Before Legacy Desktop UI](assets/svg/01-before-legacy-desktop.svg)

## 2. Mood Board & Style Guide

Established a **Modern Academic Clarity** visual system ([full style guide](docs/02-moodboard-and-style-guide.md)) with WCAG AA/AAA verified contrast tokens, `Inter` + `JetBrains Mono` typography scale, and `4px` spacing rules.

![Mood Board and Style Guide](assets/svg/02-moodboard-style-guide.svg)

## 3. High-Fidelity Mockups (Desktop & Mobile)

### Desktop Redesign (`1280 × 800`)
![High-Fidelity Desktop Redesign](assets/svg/03-hifi-desktop-redesign.svg)

### Mobile Redesign (`390 × 844`) & Responsive Grid
| Mobile (`390 × 844`) | Responsive Grid (`12-Col` vs `4-Col`) |
| :---: | :---: |
| ![High-Fidelity Mobile Redesign](assets/svg/04-hifi-mobile-redesign.svg) | ![Responsive Comparison](assets/svg/05-responsive-comparison.svg) |

## Repository Structure

```text
website-ui-redesign-usability/
├── assets/
│   └── svg/
│       ├── 01-before-legacy-desktop.svg
│       ├── 02-moodboard-style-guide.svg
│       ├── 03-hifi-desktop-redesign.svg
│       ├── 04-hifi-mobile-redesign.svg
│       └── 05-responsive-comparison.svg
├── docs/
│   ├── 01-heuristic-evaluation.md
│   ├── 02-moodboard-and-style-guide.md
│   └── 03-responsive-architecture.md
├── prototype/
│   ├── index.html          # Live responsive site + Before/After gallery
│   ├── styles.css
│   └── app.js
├── scripts/
│   └── generate_redesign_assets.py
└── tests/
    └── validate_redesign.py
```

## Live Responsive Prototype & Validation

Open `prototype/index.html` (or serve locally) to test the live responsive layout across **Desktop**, **Tablet (`768px`)**, and **Mobile (`390px`)**, filter catalog resources, and test the auth-gated reservation flow:

```bash
python3 -m http.server 8000
# Open http://localhost:8000/prototype/
```

Run the validation suite:

```bash
python3 tests/validate_redesign.py
```
