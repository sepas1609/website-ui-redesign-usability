#!/usr/bin/env python3
"""Generate high-fidelity redesign mockups, mood board, and responsive comparison SVGs."""

from pathlib import Path
from xml.sax.saxutils import escape

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "svg"
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"


def callout(x: int, y: int, num: str, label: str) -> str:
    return (
        f'  <circle cx="{x}" cy="{y}" r="14" fill="#DC2626" stroke="#FFFFFF" stroke-width="2"/>\n'
        f'  <text x="{x}" y="{y + 4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">{escape(num)}</text>\n'
        f'  <rect x="{x + 18}" y="{y - 13}" width="{len(label) * 7 + 16}" height="26" rx="6" fill="#1E293B"/>\n'
        f'  <text x="{x + 26}" y="{y + 4}" font-size="11" font-weight="600" fill="#FFFFFF">{escape(label)}</text>\n'
    )


def gen_01_before() -> str:
    w, h = 1280, 800
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
        '  <title>01 Before Legacy Desktop UI (Heuristic Evaluation)</title>',
        f'  <rect width="{w}" height="{h}" fill="#E5E5E5"/>',
        # Legacy cramped header
        '  <rect x="0" y="0" width="1280" height="86" fill="#1F3A60"/>',
        '  <text x="24" y="34" font-size="18" font-weight="700" fill="#FFFFFF" font-family="Georgia, serif">UNIV. LIBRARY PORTAL v2.1</text>',
        '  <rect x="0" y="50" width="1280" height="36" fill="#2C4D75"/>',
        '  <text x="24" y="72" font-size="11" fill="#CBD5E1">Home | OPAC Query | ILL Request | Serials Holdings | E-Journals | Theses | Fines | Hours | Staff | FAQ | Site Map</text>',
        # Left cluttered sidebar
        '  <rect x="16" y="102" width="210" height="670" fill="#F3F4F6" stroke="#9CA3AF"/>',
        '  <rect x="28" y="116" width="186" height="96" fill="#FFFFFF" stroke="#9CA3AF"/>',
        '  <text x="38" y="136" font-size="11" font-weight="700" fill="#374151">PATRON LOGIN</text>',
        '  <rect x="38" y="146" width="166" height="22" fill="#FFFFFF" stroke="#9CA3AF"/>',
        '  <rect x="38" y="174" width="166" height="22" fill="#FFFFFF" stroke="#9CA3AF"/>',
        '  <rect x="28" y="226" width="186" height="86" fill="#FFFBEB" stroke="#D97706"/>',
        '  <text x="38" y="246" font-size="11" font-weight="700" fill="#92400E">QUICK SEARCH (Buried)</text>',
        '  <rect x="38" y="256" width="118" height="24" fill="#FFFFFF" stroke="#9CA3AF"/>',
        '  <rect x="160" y="256" width="44" height="24" fill="#D1D5DB" stroke="#6B7280"/>',
        '  <text x="182" y="272" text-anchor="middle" font-size="10" font-weight="700" fill="#111827">GO!</text>',
        # Center dense table
        '  <rect x="242" y="102" width="760" height="670" fill="#FFFFFF" stroke="#9CA3AF"/>',
        '  <rect x="258" y="118" width="728" height="32" fill="#E5E7EB"/>',
        '  <text x="270" y="138" font-size="12" font-weight="700" fill="#4B5563">CATALOG RESULTS (FIXED 1024px TABLE - NO MOBILE WRAP)</text>',
    ]
    for i in range(8):
        ry = 166 + i * 68
        bg = "#FAFAFA" if i % 2 == 0 else "#F3F4F6"
        s.append(f'  <rect x="258" y="{ry}" width="728" height="58" fill="{bg}" stroke="#D1D5DB"/>')
        s.append(f'  <text x="270" y="{ry + 22}" font-size="12" fill="#1D4ED8" text-decoration="underline">CS-30{i+1}: Introduction to Algorithms &amp; Data Structures (2019)</text>')
        s.append(f'  <text x="270" y="{ry + 42}" font-size="11" fill="#9CA3AF">Call#: QA76.73 • Shelf B-12 • Status: Available (Low contrast #9CA3AF)</text>')
        s.append(f'  <rect x="896" y="{ry + 16}" width="76" height="24" fill="#E5E7EB" stroke="#9CA3AF"/>')
        s.append(f'  <text x="934" y="{ry + 32}" text-anchor="middle" font-size="10" fill="#374151">Reserve</text>')
    # Right announcements clutter
    s.append('  <rect x="1018" y="102" width="246" height="670" fill="#F3F4F6" stroke="#9CA3AF"/>')
    s.append('  <text x="1032" y="128" font-size="12" font-weight="700" fill="#374151">NOTICES &amp; LINKS</text>')
    for j in range(6):
        ny = 146 + j * 86
        s.append(f'  <rect x="1032" y="{ny}" width="218" height="72" fill="#FFFFFF" stroke="#D1D5DB"/>')
        s.append(f'  <rect x="1044" y="{ny + 14}" width="160" height="8" fill="#D1D5DB"/>')
        s.append(f'  <rect x="1044" y="{ny + 30}" width="190" height="8" fill="#E5E7EB"/>')
        s.append(f'  <rect x="1044" y="{ny + 46}" width="140" height="8" fill="#E5E7EB"/>')
    # Red heuristic callouts
    s.append(callout(640, 68, "1", "11 cluttered jargon links"))
    s.append(callout(196, 268, "2", "Search buried in sidebar"))
    s.append(callout(520, 290, "3", "Low contrast & dense table"))
    s.append(callout(934, 386, "4", "401 error loses context"))
    s.append(callout(1090, 200, "5", "Competing 3-col noise"))
    s.append("</svg>")
    return "\n".join(s) + "\n"


def gen_02_style_guide() -> str:
    w, h = 1280, 760
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
        '  <title>02 Mood Board and Style Guide</title>',
        '  <rect width="1280" height="760" fill="#F8FAFC"/>',
        '  <rect x="40" y="32" width="1200" height="72" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="68" y="66" font-size="22" font-weight="700" fill="#0F172A">EduLib Redesign — Mood Board &amp; Style Guide</text>',
        '  <text x="68" y="88" font-size="13" fill="#475569">Theme: Modern Academic Clarity • WCAG AA/AAA Verified • 4px Spacing System</text>',
        # Color Palette Section
        '  <rect x="40" y="124" width="584" height="300" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="68" y="158" font-size="16" font-weight="700" fill="#0F172A">Color Tokens &amp; Contrast</text>',
    ]
    swatches = [
        ("#4F46E5", "Brand Primary", "6.3:1 AA+", "#FFFFFF"),
        ("#0F172A", "Text Primary", "17.4:1 AAA", "#FFFFFF"),
        ("#475569", "Text Secondary", "7.5:1 AAA", "#FFFFFF"),
        ("#059669", "Available", "Status Pill", "#FFFFFF"),
        ("#B45309", "Waitlist", "5.0:1 AA", "#FFFFFF"),
        ("#F8FAFC", "Canvas BG", "Surface", "#0F172A"),
    ]
    for idx, (hx, name, badge, tc) in enumerate(swatches):
        col = idx % 3
        row = idx // 3
        sx = 68 + col * 180
        sy = 180 + row * 114
        s.append(f'  <rect x="{sx}" y="{sy}" width="164" height="96" rx="10" fill="{hx}" stroke="#CBD5E1"/>')
        s.append(f'  <text x="{sx + 12}" y="{sy + 28}" font-size="13" font-weight="700" fill="{tc}">{name}</text>')
        s.append(f'  <text x="{sx + 12}" y="{sy + 48}" font-size="12" font-family="{MONO}" fill="{tc}">{hx}</text>')
        s.append(f'  <text x="{sx + 12}" y="{sy + 76}" font-size="11" font-weight="600" fill="{tc}">{badge}</text>')

    # Typography Section
    s.extend([
        '  <rect x="656" y="124" width="584" height="300" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="684" y="158" font-size="16" font-weight="700" fill="#0F172A">Typography Scale (Inter + JetBrains Mono)</text>',
        '  <text x="684" y="206" font-size="28" font-weight="700" fill="#0F172A">Display H1 — 32px Bold</text>',
        '  <text x="684" y="244" font-size="20" font-weight="700" fill="#0F172A">Section H2 — 20px Bold</text>',
        '  <text x="684" y="280" font-size="16" font-weight="600" fill="#0F172A">Card Title — 16px SemiBold</text>',
        '  <text x="684" y="314" font-size="14" fill="#475569">Body Copy — 14px Regular (Line-height 20px)</text>',
        f'  <text x="684" y="348" font-size="12" font-family="{MONO}" fill="#4F46E5">CALL#: QA76.73.C66 • ISBN 978-0262046305</text>',
        '  <text x="684" y="388" font-size="12" font-weight="600" fill="#64748B">Spacing Scale: 4px • 8px • 12px • 16px • 24px • 32px • 48px</text>',
        # Components & Mood Section
        '  <rect x="40" y="444" width="1200" height="280" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="68" y="478" font-size="16" font-weight="700" fill="#0F172A">UI Components &amp; Visual Mood</text>',
        # Buttons
        '  <rect x="68" y="504" width="156" height="44" rx="10" fill="#4F46E5"/>',
        '  <text x="146" y="531" text-anchor="middle" font-size="14" font-weight="600" fill="#FFFFFF">Primary CTA</text>',
        '  <rect x="240" y="504" width="156" height="44" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>',
        '  <text x="318" y="531" text-anchor="middle" font-size="14" font-weight="600" fill="#0F172A">Secondary</text>',
        '  <rect x="412" y="510" width="96" height="32" rx="16" fill="#EEF2FF" stroke="#C7D2FE"/>',
        '  <text x="460" y="530" text-anchor="middle" font-size="12" font-weight="600" fill="#4F46E5">Active Chip</text>',
        '  <rect x="524" y="510" width="96" height="32" rx="16" fill="#ECFDF5" stroke="#A7F3D0"/>',
        '  <text x="572" y="530" text-anchor="middle" font-size="12" font-weight="600" fill="#065F46">Available</text>',
        '  <rect x="636" y="510" width="96" height="32" rx="16" fill="#FFFBEB" stroke="#FDE68A"/>',
        '  <text x="684" y="530" text-anchor="middle" font-size="12" font-weight="600" fill="#B45309">Waitlist</text>',
        # Moodboard Keywords
        '  <rect x="68" y="576" width="540" height="120" rx="12" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '  <text x="88" y="606" font-size="13" font-weight="700" fill="#0F172A">Mood Board Keywords</text>',
        '  <text x="88" y="632" font-size="13" fill="#475569">Crisp Editorial • Calm Academic • High-Contrast Accessibility</text>',
        '  <text x="88" y="656" font-size="13" fill="#475569">Soft 1px Borders • Generous Whitespace • Zero Table Clutter</text>',
        # Sample Card Preview
        '  <rect x="640" y="566" width="568" height="130" rx="12" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <rect x="660" y="584" width="68" height="94" rx="8" fill="#EEF2FF" stroke="#C7D2FE"/>',
        '  <rect x="674" y="602" width="40" height="6" rx="3" fill="#4F46E5"/>',
        '  <rect x="674" y="616" width="28" height="6" rx="3" fill="#818CF8"/>',
        '  <text x="748" y="608" font-size="15" font-weight="700" fill="#0F172A">Designing Data-Intensive Applications</text>',
        '  <text x="748" y="630" font-size="13" fill="#475569">Martin Kleppmann • Call# QA76.9.D3</text>',
        '  <rect x="748" y="646" width="84" height="24" rx="12" fill="#ECFDF5"/>',
        '  <text x="790" y="662" text-anchor="middle" font-size="11" font-weight="600" fill="#065F46">Available</text>',
        '  <rect x="1074" y="636" width="114" height="38" rx="8" fill="#4F46E5"/>',
        '  <text x="1131" y="660" text-anchor="middle" font-size="13" font-weight="600" fill="#FFFFFF">Reserve</text>',
        "</svg>",
    ])
    return "\n".join(s) + "\n"


def gen_03_hifi_desktop() -> str:
    w, h = 1280, 800
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
        '  <title>03 High-Fidelity Desktop Redesign</title>',
        '  <rect width="1280" height="800" fill="#F8FAFC"/>',
        # Navbar
        '  <rect x="0" y="0" width="1280" height="64" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <rect x="64" y="16" width="32" height="32" rx="8" fill="#4F46E5"/>',
        '  <text x="80" y="37" text-anchor="middle" font-size="15" font-weight="800" fill="#FFFFFF">E</text>',
        '  <text x="108" y="38" font-size="18" font-weight="700" fill="#0F172A">EduLib</text>',
        '  <text x="240" y="37" font-size="14" font-weight="600" fill="#4F46E5">Catalog</text>',
        '  <text x="328" y="37" font-size="14" font-weight="500" fill="#475569">Course Reserves</text>',
        '  <text x="468" y="37" font-size="14" font-weight="500" fill="#475569">My Loans</text>',
        '  <text x="564" y="37" font-size="14" font-weight="500" fill="#475569">Study Rooms</text>',
        '  <rect x="1108" y="14" width="108" height="36" rx="8" fill="#4F46E5"/>',
        '  <text x="1162" y="37" text-anchor="middle" font-size="13" font-weight="600" fill="#FFFFFF">Sign In</text>',
        # Hero Search Banner
        '  <rect x="64" y="92" width="1152" height="206" rx="18" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="640" y="144" text-anchor="middle" font-size="30" font-weight="700" fill="#0F172A">Find Academic Resources in Seconds</text>',
        '  <text x="640" y="172" text-anchor="middle" font-size="14" fill="#475569">Search 120,000+ textbooks, peer-reviewed journals, and course reserves</text>',
        '  <rect x="290" y="196" width="580" height="48" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>',
        '  <text x="314" y="225" font-size="14" fill="#94A3B8">Search by title, author, course code, or ISBN...</text>',
        '  <rect x="882" y="196" width="108" height="48" rx="10" fill="#4F46E5"/>',
        '  <text x="936" y="225" text-anchor="middle" font-size="14" font-weight="600" fill="#FFFFFF">Search</text>',
    ]
    chips = [("All Resources", True), ("Textbooks", False), ("Journals", False), ("Course Reserves", False), ("Available Now", False)]
    cx = 340
    for lbl, act in chips:
        cw = len(lbl) * 7 + 28
        fill = "#EEF2FF" if act else "#F8FAFC"
        stroke = "#4F46E5" if act else "#E2E8F0"
        tc = "#4F46E5" if act else "#475569"
        s.append(f'  <rect x="{cx}" y="256" width="{cw}" height="28" rx="14" fill="{fill}" stroke="{stroke}"/>')
        s.append(f'  <text x="{cx + cw // 2}" y="274" text-anchor="middle" font-size="12" font-weight="600" fill="{tc}">{lbl}</text>')
        cx += cw + 10

    s.append('  <text x="64" y="338" font-size="18" font-weight="700" fill="#0F172A">Popular Course Reserves</text>')
    s.append('  <text x="1216" y="338" text-anchor="end" font-size="13" font-weight="600" fill="#4F46E5">Showing 6 of 42</text>')

    cards = [
        ("Introduction to Algorithms", "T. Cormen • QA76.6", "Available", "#ECFDF5", "#065F46", "#EEF2FF"),
        ("Designing Data-Intensive Apps", "M. Kleppmann • QA76.9", "Available", "#ECFDF5", "#065F46", "#E0E7FF"),
        ("Pattern Recognition & ML", "C. Bishop • Q327.B5", "Waitlist", "#FFFBEB", "#B45309", "#FEF3C7"),
        ("Operating System Concepts", "A. Silberschatz • QA76.7", "Available", "#ECFDF5", "#065F46", "#DCFCE7"),
        ("Human-Computer Interaction", "A. Dix • QA76.9.H85", "Available", "#ECFDF5", "#065F46", "#F3E8FF"),
        ("Database System Concepts", "H. Korth • QA76.9.D3", "Waitlist", "#FFFBEB", "#B45309", "#FCE7F3"),
    ]
    for i, (title, meta, st, sbg, stc, cbg) in enumerate(cards):
        col = i % 3
        row = i // 3
        x = 64 + col * 392
        y = 358 + row * 204
        s.extend([
            f'  <rect x="{x}" y="{y}" width="368" height="184" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>',
            f'  <rect x="{x + 20}" y="{y + 20}" width="64" height="90" rx="8" fill="{cbg}" stroke="#CBD5E1"/>',
            f'  <rect x="{x + 32}" y="{y + 36}" width="40" height="6" rx="3" fill="#4F46E5"/>',
            f'  <rect x="{x + 32}" y="{y + 48}" width="26" height="5" rx="2.5" fill="#94A3B8"/>',
            f'  <text x="{x + 100}" y="{y + 38}" font-size="15" font-weight="700" fill="#0F172A">{escape(title)}</text>',
            f'  <text x="{x + 100}" y="{y + 60}" font-size="12" fill="#475569">{escape(meta)}</text>',
            f'  <rect x="{x + 100}" y="{y + 76}" width="78" height="24" rx="12" fill="{sbg}"/>',
            f'  <text x="{x + 139}" y="{y + 92}" text-anchor="middle" font-size="11" font-weight="600" fill="{stc}">{st}</text>',
            f'  <line x1="{x + 20}" y1="{y + 126}" x2="{x + 348}" y2="{y + 126}" stroke="#F1F5F9"/>',
            f'  <rect x="{x + 20}" y="{y + 138}" width="154" height="32" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>',
            f'  <text x="{x + 97}" y="{y + 158}" text-anchor="middle" font-size="12" font-weight="600" fill="#0F172A">Details</text>',
            f'  <rect x="{x + 190}" y="{y + 138}" width="158" height="32" rx="8" fill="#4F46E5"/>',
            f'  <text x="{x + 269}" y="{y + 158}" text-anchor="middle" font-size="12" font-weight="600" fill="#FFFFFF">Reserve Copy</text>',
        ])
    s.append("</svg>")
    return "\n".join(s) + "\n"


def gen_04_hifi_mobile() -> str:
    w, h = 390, 844
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
        '  <title>04 High-Fidelity Mobile Redesign</title>',
        '  <rect width="390" height="844" rx="28" fill="#F8FAFC" stroke="#334155" stroke-width="2"/>',
        # Status bar
        '  <text x="26" y="28" font-size="13" font-weight="600" fill="#0F172A">9:41</text>',
        '  <rect x="344" y="17" width="22" height="11" rx="2.5" fill="none" stroke="#0F172A" stroke-width="1.4"/>',
        '  <rect x="346" y="19" width="15" height="7" rx="1" fill="#0F172A"/>',
        # Mobile Header
        '  <rect x="1" y="42" width="388" height="54" fill="#FFFFFF"/>',
        '  <line x1="1" y1="96" x2="389" y2="96" stroke="#E2E8F0"/>',
        '  <rect x="20" y="53" width="28" height="28" rx="7" fill="#4F46E5"/>',
        '  <text x="34" y="72" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">E</text>',
        '  <text x="56" y="73" font-size="17" font-weight="700" fill="#0F172A">EduLib</text>',
        '  <rect x="294" y="52" width="76" height="32" rx="8" fill="#4F46E5"/>',
        '  <text x="332" y="72" text-anchor="middle" font-size="12" font-weight="600" fill="#FFFFFF">Sign In</text>',
        # Hero + Search
        '  <text x="20" y="128" font-size="22" font-weight="700" fill="#0F172A">Find Academic Resources</text>',
        '  <rect x="20" y="144" width="350" height="44" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>',
        '  <text x="36" y="171" font-size="13" fill="#94A3B8">Search title, author, or ISBN...</text>',
        # Scrollable filter pills
        '  <rect x="20" y="202" width="66" height="32" rx="16" fill="#EEF2FF" stroke="#4F46E5"/>',
        '  <text x="53" y="222" text-anchor="middle" font-size="12" font-weight="600" fill="#4F46E5">All</text>',
        '  <rect x="94" y="202" width="90" height="32" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="139" y="222" text-anchor="middle" font-size="12" font-weight="600" fill="#475569">Textbooks</text>',
        '  <rect x="192" y="202" width="84" height="32" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="234" y="222" text-anchor="middle" font-size="12" font-weight="600" fill="#475569">Journals</text>',
        '  <rect x="284" y="202" width="86" height="32" rx="16" fill="#FFFFFF" stroke="#E2E8F0"/>',
        '  <text x="327" y="222" text-anchor="middle" font-size="12" font-weight="600" fill="#475569">Reserves</text>',
        '  <text x="20" y="264" font-size="15" font-weight="700" fill="#0F172A">Popular Course Reserves</text>',
    ]
    mcards = [
        ("Introduction to Algorithms", "T. Cormen • QA76.6", "Available", "#ECFDF5", "#065F46", "#EEF2FF"),
        ("Designing Data-Intensive Apps", "M. Kleppmann • QA76.9", "Available", "#ECFDF5", "#065F46", "#E0E7FF"),
        ("Pattern Recognition & ML", "C. Bishop • Q327.B5", "Waitlist", "#FFFBEB", "#B45309", "#FEF3C7"),
    ]
    for i, (title, meta, st, sbg, stc, cbg) in enumerate(mcards):
        y = 280 + i * 156
        s.extend([
            f'  <rect x="20" y="{y}" width="350" height="142" rx="14" fill="#FFFFFF" stroke="#E2E8F0"/>',
            f'  <rect x="34" y="{y + 16}" width="54" height="72" rx="8" fill="{cbg}" stroke="#CBD5E1"/>',
            f'  <text x="102" y="{y + 34}" font-size="14" font-weight="700" fill="#0F172A">{escape(title)}</text>',
            f'  <text x="102" y="{y + 54}" font-size="12" fill="#475569">{escape(meta)}</text>',
            f'  <rect x="102" y="{y + 66}" width="74" height="22" rx="11" fill="{sbg}"/>',
            f'  <text x="139" y="{y + 81}" text-anchor="middle" font-size="11" font-weight="600" fill="{stc}">{st}</text>',
            f'  <rect x="34" y="{y + 98}" width="154" height="32" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>',
            f'  <text x="111" y="{y + 118}" text-anchor="middle" font-size="12" font-weight="600" fill="#0F172A">Details</text>',
            f'  <rect x="198" y="{y + 98}" width="158" height="32" rx="8" fill="#4F46E5"/>',
            f'  <text x="277" y="{y + 118}" text-anchor="middle" font-size="12" font-weight="600" fill="#FFFFFF">Reserve</text>',
        ])
    # Sticky Bottom Nav
    s.extend([
        '  <rect x="1" y="760" width="388" height="83" fill="#FFFFFF"/>',
        '  <line x1="1" y1="760" x2="389" y2="760" stroke="#E2E8F0"/>',
    ])
    for idx, (lbl, act) in enumerate([("Catalog", True), ("Reserves", False), ("Loans", False), ("Account", False)]):
        cx = 48 + idx * 98
        fill = "#4F46E5" if act else "#94A3B8"
        s.append(f'  <rect x="{cx - 10}" y="772" width="20" height="20" rx="5" fill="{fill}"/>')
        s.append(f'  <text x="{cx}" y="808" text-anchor="middle" font-size="11" font-weight="600" fill="{fill}">{lbl}</text>')
    s.append('  <rect x="128" y="828" width="134" height="5" rx="2.5" fill="#475569"/>')
    s.append("</svg>")
    return "\n".join(s) + "\n"


def gen_05_responsive() -> str:
    w, h = 1280, 640
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
        '  <title>05 Responsive Layout Comparison</title>',
        '  <rect width="1280" height="640" fill="#F8FAFC"/>',
        '  <text x="48" y="48" font-size="22" font-weight="700" fill="#0F172A">Responsive Grid Architecture: Desktop (12-Col) vs. Mobile (4-Col)</text>',
        # Desktop frame
        '  <rect x="48" y="80" width="780" height="500" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>',
        '  <text x="72" y="114" font-size="14" font-weight="700" fill="#4F46E5">DESKTOP (≥ 1024px) • 12-Column Grid • 3-Card Row</text>',
        '  <rect x="72" y="132" width="732" height="40" rx="8" fill="#EEF2FF"/>',
        '  <rect x="72" y="188" width="732" height="110" rx="10" fill="#F8FAFC" stroke="#E2E8F0"/>',
    ]
    for r in range(2):
        for c in range(3):
            cx = 72 + c * 250
            cy = 318 + r * 122
            s.append(f'  <rect x="{cx}" y="{cy}" width="232" height="106" rx="10" fill="#EEF2FF" stroke="#C7D2FE"/>')
    # Mobile frame
    s.extend([
        '  <rect x="896" y="80" width="336" height="500" rx="24" fill="#FFFFFF" stroke="#334155" stroke-width="2"/>',
        '  <text x="920" y="114" font-size="14" font-weight="700" fill="#4F46E5">MOBILE (390px) • 4-Col Stack</text>',
        '  <rect x="920" y="132" width="288" height="36" rx="8" fill="#EEF2FF"/>',
        '  <rect x="920" y="182" width="288" height="72" rx="10" fill="#F8FAFC" stroke="#E2E8F0"/>',
        '  <rect x="920" y="270" width="288" height="76" rx="10" fill="#EEF2FF" stroke="#C7D2FE"/>',
        '  <rect x="920" y="358" width="288" height="76" rx="10" fill="#EEF2FF" stroke="#C7D2FE"/>',
        '  <rect x="920" y="446" width="288" height="76" rx="10" fill="#EEF2FF" stroke="#C7D2FE"/>',
        '  <rect x="920" y="534" width="288" height="34" rx="8" fill="#0F172A"/>',
        '  <text x="1064" y="555" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">Sticky Bottom Navigation (44px+ targets)</text>',
        "</svg>",
    ])
    return "\n".join(s) + "\n"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = {
        "01-before-legacy-desktop.svg": gen_01_before(),
        "02-moodboard-style-guide.svg": gen_02_style_guide(),
        "03-hifi-desktop-redesign.svg": gen_03_hifi_desktop(),
        "04-hifi-mobile-redesign.svg": gen_04_hifi_mobile(),
        "05-responsive-comparison.svg": gen_05_responsive(),
    }
    for name, content in files.items():
        (OUT_DIR / name).write_text(content, encoding="utf-8")
    print(f"Generated {len(files)} SVG assets in {OUT_DIR}")


if __name__ == "__main__":
    main()
