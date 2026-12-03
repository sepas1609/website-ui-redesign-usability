# 03 — Visual Hierarchy & Responsive Layout Architecture

## Visual Hierarchy Improvements (Before vs. After)

1. **Primary Focal Point**: Replaced the legacy 3-column clutter with a centered Hero Search section (`#4F46E5` CTA + instant filter chips).
2. **Scannable Card Pattern**: Each resource card groups **Cover Thumbnail → Category Badge → Title → Author & Call Number → Availability Pill → Reserve CTA** in a predictable top-to-bottom reading order.
3. **Progressive Disclosure**: Detailed abstracts, ISBNs, and location shelves are moved into a clean Resource Detail modal rather than crowding the catalog grid.

---

## Responsive Breakpoints & Grid System

| Breakpoint | Target Viewport | Columns | Gutter | Navigation Pattern |
| :--- | :--- | :---: | :---: | :--- |
| **Desktop** | `≥ 1024 px` (`1280 × 800` / `1440`) | 12-col (3-card grid) | `24 px` | Full horizontal `64 px` top navbar + inline Sign In |
| **Tablet** | `768 px – 1023 px` | 8-col (2-card grid) | `20 px` | Condensed top navbar + collapsible filters |
| **Mobile** | `≤ 767 px` (`390 × 844`) | 4-col (1-card stack) | `16 px` | Compact `56 px` top bar + horizontal scroll chips + sticky `64 px` bottom nav |

---

## Mobile Ergonomics & Accessibility

- **Minimum Touch Target**: All buttons, filter chips, and bottom-nav items maintain at least `44 × 44 px`.
- **Zero Horizontal Overflow**: Tables are replaced with stacked cards on mobile; filter chips scroll cleanly within their own container.
- **Keyboard & Screen Reader Support**: Semantic `<header>`, `<nav>`, `<main>`, `<article>`, and `aria-label` attributes on interactive controls in the live responsive prototype (`prototype/index.html`).
