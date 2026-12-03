# 01 — Heuristic Evaluation: Legacy EduLib Portal

## Overview

Before redesigning **EduLib** (University Digital Library & Course Reserves Portal), we conducted a structured **Heuristic Evaluation** against **Jakob Nielsen's 10 Usability Heuristics** on the legacy desktop interface (`01-before-legacy-desktop.svg`).

Severity Scale:
- **0**: Not a usability problem
- **1**: Cosmetic problem only
- **2**: Minor usability problem
- **3**: Major usability problem (high priority to fix)
- **4**: Usability catastrophe (imperative to fix)

---

## Identified Usability Issues

| # | Heuristic Violated | Severity | Legacy UI Observation | Redesign Solution |
| :---: | :--- | :---: | :--- | :--- |
| **1** | **Aesthetic & Minimalist Design** | **4** | Cluttered 3-column layout with 11 top-bar links, sidebar announcements, and dense text tables competes for attention. | Streamlined 4-item primary navigation, generous whitespace, and scannable 3-column resource cards. |
| **2** | **Flexibility & Efficiency of Use** | **4** | Primary catalog search bar is buried inside a cramped left sidebar (`180 px` wide) below login widgets. | Prominent `680 px` centered Hero Search Bar with instant category filter chips (`All`, `Books`, `Journals`, `Course Reserves`). |
| **3** | **Consistency & Standards** | **3** | Inconsistent link colors, mixed serif/sans-serif fonts, and non-standard button styles (`Submit` vs `GO!`). | Unified Design System with consistent Indigo primary CTAs, `Inter` typography scale, and clear status badges. |
| **4** | **Visibility of System Status** | **3** | Resource availability (`Checked Out` vs `Available`) is hidden inside small text columns; no feedback on active filters. | High-contrast Emerald (`Available`) and Amber (`Waitlist`) status pills + active filter count indicator. |
| **5** | **Match Between System & Real World** | **2** | Jargon-heavy menu labels (`OPAC Query`, `ILL Request`, `Serials Holdings`). | Plain-language labels (`Search Catalog`, `Interlibrary Loan`, `Journals`, `My Loans`). |
| **6** | **Error Prevention & Recovery** | **3** | Attempting to reserve a book while signed out throws a generic `401 Session Expired` page and loses search context. | Auth-gated reservation modal preserves context and prompts inline sign-in. |
| **7** | **Responsive & Mobile Support** | **4** | Fixed `1024 px` table layout forces horizontal scrolling and tiny `10 px` tap targets on mobile devices. | Mobile-first responsive grid (`1440 px` → `768 px` → `390 px`) with `44 × 44 px` minimum touch targets. |

---

## Summary of Redesign Priorities

1. **Elevate Search**: Make catalog search and quick filters the primary visual anchor above the fold.
2. **Establish Visual Hierarchy**: Use typography scale (`32 px` → `18 px` → `14 px`), card elevation, and contrast (`≥ 4.5:1` WCAG AA) to guide the eye.
3. **Unify Navigation & Auth**: Collapse 11 legacy links into 4 clear top-level items + an explicit Sign In / My Account flow.
4. **Design Responsively**: Ensure zero horizontal overflow and effortless thumb navigation on `390 × 844` mobile screens.
