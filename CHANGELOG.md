# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [4.0.0] - 2026-12-29

### Changed

- **Timetable is now a real calendar** — 5-day × 3-week grid where every day cell lists all sessions (start time + topic), colour-barred by activity type, with venue line and a `<details>` for teachers. The count-only chips calendar and the separate timetable panel were merged into one detailed view.
- **Tab bar back to the pill style** — single row of rounded pills (active = filled teal), matching the earlier look, sticky at the top; on phones the pills scroll horizontally in one line instead of wrapping into a 2-row grid.
- **7 tabs** — ภาพรวม · ตารางเรียน · ต้องทำ · Workshop · กฎ · ประเมิน · ลิงก์ (the separate ปฏิทิน tab is gone because the timetable itself now shows the detail).
- Calendar day cards keep natural height (no stretched empty cards), day anchors (`#d-4` …) highlight the target day.
- Rebuilt `icc-ethics-2569.pdf` (6 A4 pages, all panels + open `<details>`) and `docs/preview.png`.

## [3.0.0] - 2026-12-29

### Changed

- **Tabbed navigation replaces the single stacked page** — 8 tabs (`ภาพรวม · ปฏิทิน · ตารางเรียน · ต้องทำ · Workshop · กฎ · ประเมิน · ลิงก์`) with one panel visible at a time, ARIA `tablist`/`tab`/`tabpanel`, arrow-key navigation, deep links (`#overview`, `#week2`, `#d-13`, legacy `#open`/`#todo`) and print fallback that shows every panel.
- **New application chrome** — compact app bar (mark, title, date/group, PDF button) plus a sticky tab bar; on phones the tabs reflow into a 4 × 2 grid instead of a sideways-scrolling strip.
- **Visual system refresh** — warmer neutral surfaces, hairline dividers instead of drop-shadowed card stacks, one 14/10/8 radius scale, IBM Plex Mono for numbers and times, 44 px minimum tap targets on phones.
- **Calendar day cells open the schedule tab** and scroll straight to that day's card.
- Rebuilt `icc-ethics-2569.pdf` (8 A4 pages, every panel + open `<details>`) and `docs/preview.png`.

## [2.0.0] - 2026-12-29

### Changed

- **Redesigned the guide into three layers**: at-a-glance overview (stat tiles, course cards, week calendar), an action layer (pre-class checklist), and a detail layer behind `<details>` folds.
- **New 3-week calendar graphic** — 5-day × 3-week grid with colour-coded activity chips (บรรยาย · workshop · ภาคสนาม · สอบ · SDL · อื่น ๆ), a legend, and `!` markers for days that need preparation; each day links to its schedule card.
- **Added "ต้องทำก่อน" checklist** — 9 pre-class items sorted by deadline; ticks persist in `localStorage` (`plub.icc.todo`).
- **Week 1–3 became day cards** — time + topic/activity + venue + warning badges; teacher names moved into per-day `<details>`.
- **Workshops condensed to "ที่ไหน · เตรียม · ประเมิน"** (3-row cards) with the full instructions in `<details>`.
- **Rules and assessment became graphics** — stat tiles (`≤16` ชม. / `0` ขาด / `80%`), score weight bars (ICC 70 / 20 / 10; Ethics 100 MCQ) and fail-condition callouts.
- **Links reorganised into cards** (เอกสารรายวิชา · Instruction 8 ฉบับ · Handouts/Materials · Recordings · ติดต่อ) showing short labels instead of full Drive/Docs IDs; file name lists and contacts are folded.
- **Responsive rebuild** — 1 column on mobile, 2 columns on tablet/desktop for day cards, workshop and link cards; tap targets ≥ 44px; no horizontal scroll at 320–1440px; dark theme and print CSS kept.
- Rebuilt `icc-ethics-2569.pdf` (9 pages A4, all `<details>` expanded) and `docs/preview.png`; added `scripts/build_pdf.py` (Playwright) for reproducible PDF builds.

## [1.0.0] - 2026-12-29

### Added

- Single-page Thai guide `index.html` for ICC (3000591) and Clinical Ethics (3000457), 4–22 January 2027 (ม.ค. 2570), MDCU Year 5 group A.
- Three-week timetable with 38 calendar events, workshop preparation rules, leave and dress-code rules, assessment criteria, and all course document links.
- Confirmation summary data checked 29 December 2026 (group A, Hospital workflows presentation, Reschedule sheet, Emotional wellbeing room, ICC MCQ count).
- Print-ready A4 PDF `icc-ethics-2569.pdf` (7 pages).
- GitHub Pages deploy workflow, validation CI workflow, 1280×640 OG card, 1440px preview screenshot, README, hand-written release notes, and a data-fix issue form.
