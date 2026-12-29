<div align="center">
  <img src="docs/preview.png" alt="หน้าแรกคู่มือ ICC &amp; Clinical Ethics 2569" width="100%" />
  <h1>ICC &amp; Clinical Ethics 2569</h1>
  <p><strong>คู่มือหน้าเดียวสำหรับนิสิตแพทย์ จุฬาฯ</strong> — ตารางเรียน 3 สัปดาห์ กติกา workshop การประเมิน และลิงก์เอกสาร</p>
  <p>
    <a href="https://plub-supanut.github.io/mdcu-icc-2569/"><img src="https://img.shields.io/badge/live-online-0f6b6f?style=flat-square" alt="Live site"></a>
    <a href="https://github.com/Plub-Supanut/mdcu-icc-2569/commits/main"><img src="https://img.shields.io/github/last-commit/Plub-Supanut/mdcu-icc-2569?style=flat-square&label=last%20update" alt="Last commit"></a>
    <img src="https://img.shields.io/badge/static-single%20html-0a5154?style=flat-square" alt="Static single HTML">
  </p>
  <p>
    <a href="https://plub-supanut.github.io/mdcu-icc-2569/"><strong>เปิดเว็บ</strong></a>
    &nbsp;·&nbsp;
    <a href="icc-ethics-2569.pdf">PDF</a>
    &nbsp;·&nbsp;
    <a href="https://github.com/Plub-Supanut/plub-standard/blob/main/GITHUB_STANDARD.md">Project standard</a>
    &nbsp;·&nbsp;
    <a href="https://github.com/Plub-Supanut/mdcu-icc-2569">GitHub</a>
  </p>
</div>

---

## Overview

คู่มือรายวิชา **3000591 Introduction to Clinical Clerkship (ICC)** และ **3000457 Clinical Ethics and Laws** ระยะ 3 สัปดาห์ **4–22 ม.ค. 2570 (4–22 Jan 2027)** ปีการศึกษา 2569 ของนิสิตแพทย์ชั้นปีที่ 5 **กลุ่ม A** — รวมตารางเรียน กติกา workshop การประเมิน ลิงก์เอกสาร และสรุปการยืนยันไว้หน้าเดียว เปิดจากมือถือได้ทันที (38 calendar events · ข้อมูลตรวจสอบ 29 ธ.ค. 2569)

## What's inside

หน้าเว็บเป็น **แท็บ (tabs) 8 ส่วน** — แสดงทีละส่วน ใช้แป้นลูกศรซ้าย-ขวาได้ และเปิดตรงได้ด้วย hash เช่น `#week2`, `#d-22`, `#assess`

- **ภาพรวม** — ตัวเลขสำคัญ (3 สัปดาห์ · 25 ชม. บรรยาย · 13 ชม. กลุ่มย่อย · 21 ชม. คลินิก), การ์ด 2 วิชา, ห้องเรียน W1, กลุ่ม A, ที่ตั้งทุกอาคาร (พับ) และสถานะการยืนยัน 5 ข้อ
- **ปฏิทิน** — กริด 5 วัน × 3 สัปดาห์ ชิปสีตามประเภทกิจกรรม + legend + `!` เตือนวันต้องเตรียม; กดวันแล้วสลับไปแท็บตารางเรียนที่วันนั้นทันที
- **ตารางเรียน** — การ์ดรายวันของ W1–W3 (เวลา · หัวข้อ/กิจกรรม · สถานที่ · ป้ายเตือน) ชื่อผู้สอนพับใน `<details>` ของแต่ละวัน
- **ต้องทำ** — checklist 9 ข้อเรียงตามเดดไลน์ ติ๊กแล้วจำใน `localStorage` (`plub.icc.todo`)
- **Workshop** — การ์ด "ที่ไหน · เตรียม · ประเมิน" ทั้ง 9 workshop + รายละเอียดเต็มใน `<details>`
- **กฎ** — stat tile (`≤16 ชม.`, `0 ขาด`, `80%`) + กฎการลา/แต่งกาย
- **ประเมิน** — weight bar 70 / 20 / 10 ของ ICC, 100 คะแนน MCQ ของ Ethics, เงื่อนไข F/U
- **ลิงก์** — การ์ดจัดกลุ่ม (เอกสารรายวิชา · Instruction 8 ฉบับ · Handouts/Materials · Recordings · ติดต่อ · สำเนาบนเครื่อง)
- **Navigation:** app bar + sticky tab bar; มือถือเป็นกริด 4 × 2 (ไม่เลื่อนแนวนอน) · tap target ≥ 44px · dark mode ตามระบบ · print แสดงทุกแท็บ
- **A11y:** ARIA `tablist`/`tab`/`tabpanel`, roving tabindex, ลูกศร + Home/End, axe-core 0 violations ทั้ง light/dark ทุกแท็บ

## Screenshot

![ภาพรวมคู่มือ ICC & Clinical Ethics 2569](docs/preview.png)

## Quick start

1. เปิดเว็บ: **https://plub-supanut.github.io/mdcu-icc-2569/** — เลือกส่วนจากแถบแท็บด้านบน (ภาพรวม · ปฏิทิน · ตารางเรียน · ต้องทำ · Workshop · กฎ · ประเมิน · ลิงก์)
2. ดาวน์โหลด [icc-ethics-2569.pdf](icc-ethics-2569.pdf) ถ้าต้องการเปิดแบบออฟไลน์หรือพิมพ์
3. ตรวจสอบกลุ่มของตัวเองก่อนใช้ตาราง — หน้านี้เป็น **กลุ่ม A** เท่านั้น

## Print / PDF

กด `Ctrl + P` / `Cmd + P` ในเบราว์เซอร์ — เลือก A4 (เปิด Background graphics ถ้าต้องการพื้นหลังครบ)
ไฟล์ [icc-ethics-2569.pdf](icc-ethics-2569.pdf) ที่แนบมาใช้ได้เลยไม่ต้องพิมพ์เอง (8 หน้า A4 · ครบทุกแท็บ + เปิด `<details>` ทั้งหมด)
ตอนกดพิมพ์จากเบราว์เซอร์ สคริปต์จะเปิด `<details>` ทั้งหมดให้อัตโนมัติ (`beforeprint`)

## Project structure

```text
index.html                    หน้าเว็บทั้งหมด (HTML + CSS ไฟล์เดียว)
icc-ethics-2569.pdf           PDF สำหรับพิมพ์/แชร์ (A4)
assets/og-card.png            OG / social preview 1280×640
docs/preview.png              ภาพ preview จาก index.html (1440px)
docs/releases/                Release notes (v1.0.0.md, v2.0.0.md, v3.0.0.md)
scripts/build_pdf.py          สร้าง icc-ethics-2569.pdf จาก index.html (Playwright)
.github/workflows/pages.yml   GitHub Pages deploy
.github/workflows/ci.yml      ตรวจไฟล์และเนื้อหาหลักก่อน merge
.github/ISSUE_TEMPLATE/
  data-fix.yml                ฟอร์มแจ้งข้อมูลวัน/ห้อง/ผู้สอนผิด
CHANGELOG.md                  Keep a Changelog
.nojekyll                     ปิด Jekyll บน GitHub Pages
.gitignore                    ไฟล์ local/OS ที่ไม่ควร commit
.gitattributes                line endings + binary-safe assets
.editorconfig                 รูปแบบไฟล์สำหรับ editor
README.md                     ไฟล์นี้
```

## Development

```bash
git clone https://github.com/Plub-Supanut/mdcu-icc-2569.git
cd mdcu-icc-2569
python -m http.server 8080
# เปิด http://127.0.0.1:8080
```

ไม่มี dependency/build — แก้ `index.html` แล้ว commit ได้เลย
ก่อน commit ตรวจ 3 อย่าง: สารบัญเลื่อนตามหัวข้อได้ · responsive 1440/834/390 (tap target ≥44px, ไม่มี horizontal scroll) · พิมพ์ A4 ผ่าน (ธีมมืดตามระบบอ่านง่าย)

สร้าง PDF ใหม่จาก `index.html` (เปิด `<details>` ทั้งหมดก่อนพิมพ์):

```bash
pip install playwright && playwright install chromium
python scripts/build_pdf.py
```

## Notes

- เนื้อหารวบรวมจากเว็บรายวิชา (sites.google.com/chula.md/icc), ตารางเรียน 2569 (Google Sheets), ชีตแบ่งกลุ่ม, syllabus/study guide, instruction 8 ฉบับ, เอกสารประกาศรายวิชา และ Teams «MDCU77 Call Centre»
- เป็น unofficial study notes — ใช้ประกอบการเรียนเท่านั้น ไม่ใช่เอกสารทางการของคณะแพทยศาสตร์ จุฬาลงกรณ์มหาวิทยาลัย
- ตารางเรียน/ห้องเรียน/ผู้สอนอาจเปลี่ยน — ยึดประกาศล่าสุดของรายวิชาเป็นหลัก
- ข้อมูลตรวจสอบล่าสุด **29 ธ.ค. 2569 (29 Dec 2026)** · **38 calendar events** · หน้านี้สำหรับ **กลุ่ม A** (กลุ่มอื่นสลับวัน/เวลา)
- ไม่มีข้อมูลผู้ป่วยหรือข้อมูลระบุตัวตน

## Standard

โปรเจกต์นี้ทำตาม [Plub-Supanut Project Standard](https://github.com/Plub-Supanut/plub-standard/blob/main/GITHUB_STANDARD.md)

## Attribution/Disclaimer

เนื้อหาและเอกสารอ้างอิงเป็นของรายวิชา 3000591 และ 3000457 คณะแพทยศาสตร์ จุฬาลงกรณ์มหาวิทยาลัย และผู้สอนตามที่ระบุในหน้าเว็บ คู่มือนี้เป็นสรุปส่วนตัวเพื่อช่วยการเรียน ไม่ใช่เอกสารทางการของรายวิชา และไม่ใช่คำแนะนำทางการแพทย์หรือกฎหมาย — โปรดยึดประกาศรายวิชาและคำชี้แจงของอาจารย์ผู้สอนเป็นหลัก

## License decision

License — Personal study notes; not for redistribution as official course material

repo นี้ไม่มี open-source license เนื่องจากเนื้อหาเป็นสรุปจากรายวิชา — เงื่อนไขการใช้งานอยู่ใน [LICENSE](LICENSE) และดู [Attribution/Disclaimer](#attributiondisclaimer)
