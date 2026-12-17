# Nut-Mobile Catalog Workflow — ชุดคำสั่งงานรูปมือถือ นัท-โมบาย

## 🇹🇭 ภาษาไทย

รีโปนี้เก็บ **ชุดส่งต่องาน (handoff)** สำหรับทำชุดรูปมือถือลงเว็บของร้าน **นัท-โมบาย / Nut-Mobile** เพื่อให้บอท AI ตัวอื่นหรือผู้ช่วยคนอื่นอ่านแล้วทำงานต่อจากจุดเดิมได้ทันที

> **ผู้ช่วย AI ทุกตัว: กรุณาอ่าน [\`HANDOFF_PROMPT.md\`](HANDOFF_PROMPT.md) ก่อนเริ่มงาน** (มีพรอมต์สั้นสำหรับคัดลอกวางอยู่ด้านบนของไฟล์)

### โครงสร้างรีโป
| ไฟล์ | คำอธิบาย |
|---|---|
| [\`HANDOFF_PROMPT.md\`](HANDOFF_PROMPT.md) | พรอมต์หลัก + ขั้นตอนการทำงาน (SOP) ฉบับสมบูรณ์: กฎ, รูปแบบรูป, กฎ Google Drive, Folder IDs, สถานะงานค้าง |
| [\`scripts/build_set.py\`](scripts/build_set.py) | สคริปต์สร้างชุดรูป PNG 1080×1080 (โลโก้และไอคอนฝังเป็น SVG ในสคริปต์) |
| [\`examples/sample_config.json\`](examples/sample_config.json) | config ตัวอย่างจาก iPhone 16 |
| [\`examples/sample_doc_iphone-16.md\`](examples/sample_doc_iphone-16.md) | ตัวอย่างเนื้อหา Google Doc "สเปคและราคา" |
| [\`state/catalog_progress.json\`](state/catalog_progress.json) | ตัวติดตามแคตตาล็อก (185 รุ่น ณ 14 ธ.ค. 2569) |
| [\`state/missing_colors_audit.json\`](state/missing_colors_audit.json) | รายการ 37 รุ่นที่ต้องเติมสีให้ครบทุกสีทางการ (17 ธ.ค. 2569) |

### สรุปกฎสำคัญ
- รูป PNG 1080×1080 พื้นขาว โลโก้ส้มนัท-โมบายมุมซ้ายบน ลำดับ: 01 spec overview → 02 all colors → 03+ รูปแต่ละสี
- **ต้องมีครบทุกสีทางการของรุ่นที่ยังขายอยู่ แม้บางสีจะหมดสต็อก** (กฎใหม่ 17 ธ.ค. 2569)
- อัปโหลดขึ้น Drive \`รูปลงเว็บ/<Brand>/<Model>\` เฉพาะ PNG ที่เสร็จแล้ว + Google Doc ห้ามมีไฟล์ซ้ำ
- ห้ามสร้าง vivo V80 ใหม่ และห้ามแต่งสเปค/ราคา/สีขึ้นเอง

---

## 🇬🇧 English

This repository is a **self-contained handoff package** for the **Nut-Mobile (นัท-โมบาย)** phone catalog image-set workflow, so another AI bot can pick up exactly where the previous one stopped.

> **AI assistants: read [\`HANDOFF_PROMPT.md\`](HANDOFF_PROMPT.md) first.** It is written in Thai and contains a short copy-paste prompt at the top.

- \`scripts/build_set.py\` — generator: \`python3 scripts/build_set.py config.json\`. Needs Python 3 + Pillow + numpy, headless \`google-chrome\`, and the **Prompt** font. The logo and the 7 spec icons are inline SVG, so there are no separate asset files. Raw product images are not in this repo (they live on the original box under \`/workspace/nut-mobile/raw/\`).
- \`examples/\` — sample config and sample Thai spec/price Doc from iPhone 16.
- \`state/\` — progress tracker and the missing-colors audit (37 models).

Key rules: square 1080×1080 white-background PNGs with the orange Nut-Mobile logo top-left; order 01 spec overview, 02 all colors, 03+ one per official color. **Always include ALL official colors of an on-sale model regardless of per-color stock** (new standing rule, 17 Dec 2026). Upload only final PNGs and the Google Doc to Drive \`รูปลงเว็บ/<Brand>/<Model>\`, with no duplicates. Never rebuild vivo V80, and never fabricate specs, prices, or colors.

Snapshot taken 17 Dec 2026 ~14:05 (UTC+7). A separate color-fix job was running at that time; TECNO POP 20C had already been updated on Drive, so always check each Drive folder with \`list_folder\` before working on it.
