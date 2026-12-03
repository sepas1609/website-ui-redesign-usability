# 02 — Mood Board & Style Guide

## Mood Board Direction

**Visual Theme**: *Modern Academic Clarity* — calm, trustworthy, editorial, and effortless to scan.

- **Keywords**: Crisp, Structured, Trustworthy, High-Contrast, Airy
- **Layout Inspiration**: Modern editorial catalogs and developer documentation portals (generous `24–32 px` card padding, soft `1 px` borders over heavy drop shadows, pill-shaped filter chips).
- **Imagery & Cover Art**: Clean geometric book/journal cover thumbnails with subtle category accents rather than noisy stock banners.

---

## Color System (WCAG AA/AAA Verified)

| Token | Hex | Role | Contrast on `#FFFFFF` |
| :--- | :--- | :--- | :---: |
| `--bg-canvas` | `#F8FAFC` | Page background canvas | — |
| `--bg-surface` | `#FFFFFF` | Card, modal, and navbar surface | — |
| `--border-subtle` | `#E2E8F0` | Hairline dividers and card borders | — |
| `--text-primary` | `#0F172A` | Headings and primary body copy | `17.4 : 1` (AAA) |
| `--text-secondary` | `#475569` | Metadata, authors, captions | `7.5 : 1` (AAA) |
| `--brand-primary` | `#4F46E5` | Primary CTAs, active chips, focus rings | `6.3 : 1` (AA+) |
| `--brand-hover` | `#4338CA` | Hover / pressed CTA state | `7.9 : 1` (AAA) |
| `--brand-tint` | `#EEF2FF` | Active nav pill / subtle highlight | — |
| `--status-available` | `#059669` | "Available" resource badge | `3.8 : 1` (Large/Bold) / `#065F46` text `7.9 : 1` |
| `--status-waitlist` | `#B45309` | "Waitlist" / due-soon badge | `5.0 : 1` (AA) |

---

## Typography Scale

- **Primary Font**: `Inter`, `system-ui`, `-apple-system`, sans-serif
- **Monospace Font** (Call Numbers / ISBNs): `JetBrains Mono`, monospace

| Level | Size / Line-Height | Weight | Usage |
| :--- | :--- | :---: | :--- |
| **Display H1** | `32 px / 40 px` | `700` | Hero headline (`Find Academic Resources Fast`) |
| **Section H2** | `20 px / 28 px` | `700` | Section headers (`Popular Course Reserves`) |
| **Card Title** | `16 px / 24 px` | `600` | Book / journal title |
| **Body** | `14 px / 20 px` | `400` | Descriptions, author names |
| **Caption / Meta** | `12 px / 16 px` | `600` | Call numbers, availability pills, tags |

---

## Spacing, Radii & Elevation

- **Base Grid**: `4 px` unit (`4, 8, 12, 16, 24, 32, 48 px`)
- **Border Radii**:
  - Cards: `14 px`
  - Inputs & Primary Buttons: `10 px`
  - Filter Chips & Status Badges: `999 px` (pill)
- **Elevation**:
  - Default Card: `0 1px 3px rgba(15, 23, 42, 0.06)` + `1px solid #E2E8F0`
  - Modal / Drawer: `0 20px 40px rgba(15, 23, 42, 0.14)`
