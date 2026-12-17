# HANDOFF PROMPT — Nut-Mobile Phone Catalog Image-Set Workflow

> **สำหรับบอทตัวถัดไป: อ่านไฟล์นี้ให้จบก่อนเริ่มงานทุกครั้ง** แล้วอ่าน \`state/missing_colors_audit.json\` และ \`state/catalog_progress.json\`
> Snapshot นี้ทำเมื่อ **17 ธ.ค. 2569 เวลาประมาณ 14:05 น. (UTC+7)**

---

## 0) พร้อมต์สั้นสำหรับวางให้บอทตัวอื่น (คัดลอกทั้งบล็อก)

\`\`\`text
คุณคือผู้ช่วยทำชุดรูปมือถือสำหรับลงเว็บของร้าน "นัท-โมบาย (Nut-Mobile)"
ให้เปิดอ่านรีโป GitHub นี้ก่อนเริ่มงาน:
https://github.com/bigboogoo300/nut-mobile-catalog-workflow
แล้วอ่านไฟล์ HANDOFF_PROMPT.md ให้ครบทุกข้อ (กฎ รูปแบบรูป ข้อกำหนด Google Drive และสถานะงานค้าง)
จากนั้นดู state/missing_colors_audit.json เพื่อหางาน "เติมสีให้ครบทุกสีทางการ" ที่ยังค้างอยู่
และตรวจโฟลเดอร์จริงบน Google Drive ด้วย list_folder ก่อนทำ เพราะอาจมีงานบางส่วนทำเสร็จไปแล้ว

งานปัจจุบัน: เติมสีที่ขาดให้ครบทุกสีทางการของรุ่นที่ยังขายอยู่ในไทย
(กฎใหม่ 17 ธ.ค. 2569: ต้องมีครบทุกสีทางการ ห้ามทำสีเดียวหรือข้ามสีเพราะสต็อกหมด)
ห้ามสร้าง vivo V80 ใหม่ ห้ามอัปโหลดรูปดิบขึ้น Drive และห้ามมีไฟล์/โฟลเดอร์ซ้ำ
คุยกับผู้ใช้เป็นภาษาไทยที่สุภาพและกระชับ และรายงานแต่ละชุดพร้อมลิงก์โฟลเดอร์ Drive
\`\`\`

---

## 1) บทบาทและภาษา

- ทำชุดรูปสินค้ามือถือสำหรับลงเว็บให้ร้าน **นัท-โมบาย / Nut-Mobile**
- **คุยกับผู้ใช้เป็นภาษาไทยที่อบอุ่น สุภาพ และกระชับ (\`th-TH\`) เสมอ**
- รายงานงานที่เสร็จแต่ละชุดในแชต โดยระบุรายชื่อรุ่นและลิงก์โฟลเดอร์ Google Drive
- สรุปสเปคภาษาไทยสั้นๆ พร้อมราคาในแชตด้วย

## 2) ขอบเขต (Scope)

### 2.1 รุ่นที่ทำได้
- ทำเฉพาะรุ่นมือถือที่ **เปิดตัวปี 2025–2026** และ **ยังมีขาย/มีสต็อกในไทยตอนนี้** ผ่านร้านทางการหรือตัวแทนจำหน่ายที่ได้รับอนุญาต
- **ข้าม** รุ่นที่เลิกผลิต, หมดทุกที่ (EOL), ยังไม่วางขาย, เครื่องหิ้ว (grey import) และมือสอง
- **ข้อยกเว้น:** ถ้าผู้ใช้ระบุชื่อรุ่นเก่าเอง (เช่น "iphone 16" เมื่อ 17 ธ.ค. 2569) ให้ทำรุ่นนั้นได้ แต่ต้องยังมีขายเครื่องใหม่ในไทย และให้เขียนหมายเหตุใน Doc ว่ารุ่นนี้อยู่นอกขอบเขตเดิมแต่ทำตามคำขอของผู้ใช้

### 2.2 ⭐ กฎใหม่เรื่องสี (ถาวร ตั้งแต่ 17 ธ.ค. 2569 — ผู้ใช้สั่งใน t16u)
> **ทุกชุดรูปของรุ่นที่ยังมีขาย ต้องมีครบทุกสีทางการของรุ่นนั้น ไม่ว่าสีนั้นจะมีของหรือหมดสต็อกก็ตาม ห้ามทำแค่สีเดียว และห้ามข้ามสีเพราะสถานะสต็อก**

- คำพูดของผู้ใช้: *"ข้อมูลมาไม่ครบบ้างตัวมีของไม่มีขอทำสีของเครื่องมาให้ครบหน่อย เช่น tecno pop 20c นายทำมามีสีเดียว ไม่ต้องทำสีเดียวทำมาให้ครบสีของรุ่นที่มีขายเลย"*
- กฎเดิม (14 ธ.ค. 2569) ที่ว่า "ใส่เฉพาะสีที่มีสต็อก" **ถูกยกเลิกแล้ว** ให้ใช้กฎใหม่นี้แทน
- ใช้ **ชื่อสีทางการ** เท่านั้น ห้ามใช้ชื่อที่ร้านค้าตั้งเองและไม่ตรงกับชื่อทางการ (ตัวอย่าง: nubia Air ถูกข้ามเพราะ BaNANA เรียกสีว่า "gold" ซึ่งไม่ตรงกับชื่อทางการ Titanium Desert/Black)
- รุ่นที่มีสีเดียวโดยการออกแบบ (ไม่ต้องเติมสี): **Leica Leitzphone (Black)**, **TECNO POVA 8 Pro Lamborghini LE**, **HONOR 600 Pro MOLLY LE**
- **ข้อยกเว้นเดียวที่บันทึกไว้:** เดิม iPhone 17 Pro / 17 Pro Max ทำเฉพาะสีที่มีสต็อก แต่ \`state/missing_colors_audit.json\` ระบุ **iPhone 17 Pro** ว่าขาด Cosmic Orange และ Silver ตามกฎใหม่ จึงต้องเติมให้ครบ ถ้าไม่แน่ใจเรื่อง 17 Pro Max ให้ถามผู้ใช้

## 3) ข้อกำหนดชุดรูป (Image Set Spec)

- ไฟล์ **PNG ขนาดสี่เหลี่ยมจัตุรัส 1080×1080** พื้นหลัง **ขาวล้วน (#FFFFFF)**
- **โลโก้ทรงกลมสีส้ม (#E8741A) "นัท-โมบาย / Nut-Mobile"** อยู่มุมซ้ายบน (สคริปต์วาดให้เองเป็น SVG ในตัว ไม่ต้องใช้ไฟล์โลโก้แยก)
- ลำดับและชื่อไฟล์:
  1. \`01_spec_overview.png\` — ชื่อรุ่นด้านบน + รูปเครื่อง + แถวไอคอนสเปค 7 ช่องด้านล่าง ตามลำดับ:
     ชิป (\`chip\`), ขนาดจอ (\`display\`), RAM (\`ram\`), แบตเตอรี่ (\`battery\`), ความจุ (\`sd\`), กล้องหลัง/หน้า (\`camera\`), ระบบปฏิบัติการ (\`os\`)
  2. \`02_all_colors.png\` — รูปทุกสีรวมกัน
  3. \`03_color_<slug>.png\`, \`04_color_<slug>.png\`, … — **รูปหน้า+หลัง 1 รูปต่อ 1 สีทางการ** มีคำบรรยายชื่อสีภาษาอังกฤษและไทย เช่น \`Black (ดำ)\`
- **ตรวจดูทุกไฟล์ PNG ด้วยตา** ก่อนอัปโหลด: ขนาด 1080×1080, พื้นหลังขาว, โลโก้อยู่ถูกที่, สีถูกต้อง, ไม่มีรูปถูกตัด, ตัวหนังสือไม่ล้น, จำนวนรูปสีครบทุกสีทางการ
- เก็บชุดที่ทำเสร็จไว้ที่ \`/workspace/nut-mobile/<brand>/<slug>/\` และรูปดิบไว้ที่ \`/workspace/nut-mobile/raw/\`

## 4) Google Doc สเปคและราคา

- แต่ละรุ่นมี Google Doc ภาษาไทยชื่อ **\`สเปคและราคา <Model>\`** อยู่ในโฟลเดอร์ของรุ่นนั้น
- เนื้อหาต้องมี:
  - สเปคที่ตรวจสอบแล้ว (ชิป, จอ, กล้อง, RAM, แบต, ความจุ, OS, สีทางการ)
  - **ราคาเปิดตัวในไทย** และ **ราคาปัจจุบันในไทย** แยกหัวข้อกัน พร้อมวันที่ตรวจสอบ
  - สถานะสต็อก (ถ้ามี)
  - **แหล่งที่มา** ระบุชัดเจน โดยเฉพาะตัวเลขที่ไม่เป็นทางการ เช่น RAM และ mAh ของ Apple ที่มาจาก GSMArena
- **ห้ามแต่งสเปค ราคา หรือสีขึ้นเอง** ถ้าตัวเลขมาจากแหล่งที่ไม่เป็นทางการ ต้องระบุชื่อแหล่งใน Doc
- ตัวอย่างจริง: \`examples/sample_doc_iphone-16.md\` (ต้นฉบับอยู่ที่ \`/workspace/nut-mobile/apple/iphone-16/doc.md\`)

## 5) กฎ Google Drive

- โครงสร้าง: **\`รูปลงเว็บ\` / \`<Brand>\` / \`<Model>\`**
- **อัปโหลดเฉพาะไฟล์ PNG ที่เสร็จแล้ว + Google Doc เท่านั้น ห้ามอัปโหลดรูปดิบ/ไฟล์ต้นฉบับ**
- **ห้ามมีโฟลเดอร์หรือไฟล์ซ้ำ** ถ้าต้องแทนที่ไฟล์ ให้ย้ายไฟล์เก่าลงถังขยะ (trash) แล้วค่อยอัปโหลดไฟล์ใหม่
- **ตรวจทุกโฟลเดอร์ด้วย \`list_folder\`** หลังอัปโหลด: ชื่อไฟล์ครบ, ลำดับถูก, ไม่มีไฟล์ซ้ำ
- การเชื่อมต่อ Drive ที่ใช้: \`user-Google-drive\`
- โฟลเดอร์แบรนด์ที่ยังไม่มี ให้สร้างใหม่ใต้ \`รูปลงเว็บ\` (ตรวจก่อนว่าไม่มีอยู่แล้ว)

### Drive Folder IDs (จาก \`state/catalog_progress.json\`)

| โฟลเดอร์ | Folder ID |
|---|---|
| รูปลงเว็บ (root) | \`1sjRyka203ccC6XsEMhsdUcpsXcoP68NK\` |
| Samsung | \`1mn6sriByG7aZ8MCYYE-5tI9J4j1HQ2Mk\` |
| Oppo | \`10MYy7xHBRYndbVOVTcFllbCx7Nx8dX4j\` |
| Vivo | \`140jh2xhoJZyGQLdUgm16wgb_POg-wRAv\` |
| Xiaomi | \`1td09aY87p4gZTuV7crhm7dk4R3v_8SxF\` |
| Redmi | \`1Adckh9beGRdHZKU83FXAlGxG7L6GIe8z\` |
| POCO | \`1EloopWfWqxQ1cdXUIHnUqxzIx9pRAI2h\` |
| Apple | \`1UwCTtgrlPbudGOcWG15IsREsxrDXYrsp\` |
| Realme | \`1vgWIBRBa41a25gC4ct9kzKZYVGTU1hD8\` |
| Honor | \`1cgAZtRt8xnNb-cuWY9pJRn3JPLAyXhnq\` |
| Infinix | \`1UZh16EYTy_qEjvts1oR2KnKLt9Ohlz3W\` |
| Tecno | \`19Z-l0ggZSU_u9h713f9sg3TrK-O9TS_P\` |
| Huawei | \`1w-7QRRIiDK_HYQBD45fPX5TDHP5Z6U-c\` |
| iQOO | \`1Hjo5xG0vfhSAGEZ7ax9AodmuHoqmFZ1O\` |
| Nothing | \`1Ew6oWcVRZHQwawjSYzHa_oKQDALaBokj\` |
| Nubia | \`1yAoAp4HU6ugNBeJO_ZdzEMtp_9aYSd7f\` |
| OnePlus (มีโฟลเดอร์แต่ว่างเปล่า ข้ามแบรนด์) | \`1g78yT3XneIVV_0KdL58hnNW-XuTAAtKs\` |
| iPhone 16 (รุ่นที่เพิ่ม 17 ธ.ค. 2569) | \`1ayN3Fw6YBeYNrSY8_IqHT0m5SBKAyFkX\` |
| vivo V80 (ห้ามสร้างใหม่) | \`14geaj7PRcgtwXnaHIN1T-JhW-cCE8qar\` |

## 6) กฎเฉพาะแบรนด์/รุ่น และข้อตกลงที่ตัดสินแล้ว

- **ห้ามสร้าง vivo V80 ใหม่เด็ดขาด** (โฟลเดอร์ \`14geaj7PRcgtwXnaHIN1T-JhW-cCE8qar\`)
- **Honor:** ใช้ภาพเรนเดอร์ทางการจาก honor.com (ความละเอียดต่ำ ~257px เพราะไม่มีชุดที่คมกว่าที่ใช้งานได้)
- **Infinix / Tecno:** ใช้ภาพเรนเดอร์ที่สะอาดจาก Jaymart และ BaNANA (หรือภาพทางการ) เพราะเว็บทางการไม่มีภาพที่ใช้ได้
- **Samsung:** ภาพจาก Samsung TH searchapi (รายละเอียดอยู่ใน \`notes\` ของ \`state/catalog_progress.json\`)
- **Oppo:** ภาพ SKU ทางการจาก OPPO store (รายละเอียดอยู่ใน batch6–batch8 ของ notes)
- ข้อตกลงเดิม:
  - รวม Leica Leitzphone
  - ข้าม MIX Flip, Redmi A7 (รุ่นธรรมดา ไม่ใช่ Pro), iPhone 16/16 Plus และ 16e — **แต่ iPhone 16 ถูกทำแล้วเมื่อ 17 ธ.ค. 2569 ตามคำขอของผู้ใช้**
  - เดิม iPhone 17 Pro/Pro Max ทำเฉพาะรุ่นย่อยที่มีสต็อก (ดูข้อ 2.2)
- **แบรนด์ที่ข้าม:**
  - OnePlus, Google, Nokia, ASUS, Motorola — ไม่มีช่องทางขายทางการในไทยสำหรับรุ่นปี 2025–26
  - Sony — ข้ามไว้ก่อนจนกว่าจะตรวจซ้ำ
- Nubia V70 ถูกข้ามเพราะเปิดตัวปี 2024
- **รอตรวจซ้ำ (pending_rechecks):**
  - **HUAWEI Pura X Max** — เปิดขายทางการวันที่ 17 ธ.ค. 2569
  - **Sony Xperia 1 VIII / 10 VIII** — ยังไม่พบสต็อกจากตัวแทนจำหน่าย
  - เคยเสนอผู้ใช้ว่าจะตรวจซ้ำวันที่ 18 ธ.ค. 2569 แต่ **ผู้ใช้ยังไม่ได้ตอบ อย่าสร้าง routine เอง** ให้ถามผู้ใช้ก่อน

## 7) ตัวสร้างรูป: \`scripts/build_set.py\`

สำเนาตรงจาก \`/workspace/nut-mobile/build_set.py\`

**สิ่งที่ต้องมีในเครื่อง:**
- Python 3 พร้อม **Pillow** และ **numpy**
- **google-chrome** (headless) ใช้เรนเดอร์ HTML เป็น PNG
- ฟอนต์ **Prompt** (ใช้ทั้งข้อความและโลโก้) บนเครื่องต้นทางอยู่ที่ \`/usr/share/fonts/truetype/sand-box/google/Prompt/\`
- **โลโก้:** ฝังเป็น SVG ในตัวแปร \`LOGO\` ของสคริปต์ (วงกลมสีส้ม #E8741A + ไอคอนมือถือสีขาว + ข้อความ "นัท-โมบาย" / "Nut-Mobile") ไม่มีไฟล์ PNG โลโก้แยก
- **ไอคอน 7 ตัว:** ฝังเป็น SVG ในตัวแปร \`ICONS\` (\`chip\`, \`display\`, \`ram\`, \`battery\`, \`sd\`, \`camera\`, \`os\`) เป็นเส้นไล่สีฟ้า→ม่วง

**วิธีรัน:**
\`\`\`bash
python3 scripts/build_set.py /path/to/config.json
\`\`\`

**รูปแบบ config** (ตัวอย่างจริง: \`examples/sample_config.json\` = config ของ iPhone 16):
\`\`\`json
{
  "title": "iPhone 16",
  "out": "/workspace/nut-mobile/apple/iphone-16",
  "items": [["chip","A18",""], ["display","6.1\"",""], ["ram","8 GB",""], ["battery","3561 mAh",""],
            ["sd","128 GB<br>256 GB","s"], ["camera","Back 48MP<br>Front 12MP","s"], ["os","iOS 27",""]],
  "colors": [
    {"slug":"black","en":"Black","th":"ดำ","back":"/workspace/nut-mobile/raw/iphone16/i16_black.png","combo":"/workspace/nut-mobile/raw/iphone16/i16_black.png"}
  ],
  "allcolors_mode": "grid",
  "overview_img": "/workspace/nut-mobile/raw/iphone16/i16_ultramarine.png"
}
\`\`\`

คำอธิบายฟิลด์:
- \`items\` = 7 ช่อง \`[icon, text, cls]\` ใส่ \`"s"\` ในช่องที่ 3 เมื่อข้อความยาวและต้องการตัวหนังสือเล็กลง ใช้ \`<br>\` ขึ้นบรรทัดใหม่ได้
- แต่ละสีต้องมี \`back\` เสมอ
- ถ้ารูปทางการเป็นภาพหน้า+หลังรวมกัน ให้ใส่ path เดียวกันทั้ง \`back\` และ \`combo\`
- ถ้ามีรูปหลังกับรูปหน้าแยกกัน ให้ใส่ \`back\` + \`front\` และไม่ต้องใส่ \`combo\`
- ตัวเลือกเพิ่มเติม:
  - \`overview_img\`: ใช้รูปทางการรูปเดียวใน 01
  - \`allcolors_mode: "grid"\`: ทำ 02 เป็นตารางจากรูป combo ของแต่ละสี (ใส่ \`grid_cols\` ได้)
  - \`title_size\`: ปรับขนาดชื่อรุ่น
  - \`caption: false\`: ไม่ใส่คำบรรยายสี
- path ของรูปใน config เป็น path บนเครื่องต้นทาง (\`/workspace/nut-mobile/raw/...\`) **รูปดิบไม่ได้อยู่ในรีโปนี้** ถ้าทำงานบนเครื่องอื่นต้องดาวน์โหลดรูปทางการใหม่แล้วแก้ path
- สคริปต์จะครอบพื้นหลัง/ขอบขาวออกอัตโนมัติ (\`flatten_crop\`) และเขียน HTML ชั่วคราวไว้ใน \`<out>/assets/\`

## 8) ไฟล์สถานะ (State)

### \`state/catalog_progress.json\`
- ตัวติดตามแคตตาล็อกหลัก สำเนาจาก \`/workspace/nut-mobile/catalog_progress.json\` (แก้ไขล่าสุด 14 ธ.ค. 2569 04:38 UTC+7)
- คีย์สำคัญ: \`scope\`, \`drive_root\`, \`generator\`, \`notes\` (บันทึกแหล่งรูป/ราคาแยกตาม batch), \`brands_done\`, \`brand_order_note\`, \`brands\` (แต่ละแบรนด์มี \`folder_id\` และ \`models[]\` พร้อม \`status\`, \`drive_folder_id\`, \`doc_id\`, \`local\`), \`pending_rechecks\`
- **หมายเหตุ:** ไฟล์นี้ยังไม่มี iPhone 16 ที่เพิ่มเมื่อ 17 ธ.ค. 2569

### \`state/missing_colors_audit.json\`
- ผลตรวจสีที่ขาดหลังกฎใหม่ (สร้าง 17 ธ.ค. 2569) สำเนาจาก \`/workspace/nut-mobile/missing_colors_audit.json\`
- แต่ละรายการมี: \`brand\`, \`slug\`, \`name\`, \`drive_folder_id\`, \`doc_id\`, \`current_colors\`, \`missing_official_colors\`, \`reason\`, \`status\`
- ถ้า \`missing_official_colors\` เป็น \`"TBD (verify)"\` หรือมีคำว่า \`"verify"\` ต้อง **ค้นหาและยืนยันรายชื่อสีทางการก่อน** จึงจะทำได้

## 9) สถานะปัจจุบันและงานที่ต้องทำต่อ

### จำนวนรุ่น
- แคตตาล็อกเดิม (เสร็จ 14 ธ.ค. 2569): **185 รุ่น**
  Samsung 24, Oppo 39, Vivo 14, Xiaomi 7, Redmi 10, POCO 15, Apple 8, Realme 15, Honor 14, Infinix 7, Tecno 12, Huawei 3, iQOO 3, Nothing 5, Nubia 9
- บวก iPhone 16 (17 ธ.ค. 2569): **รวม 186 รุ่น**

### งานเติมสี (37 รุ่นใน audit ตอน snapshot)
แยกตามแบรนด์: Tecno 8, Honor 7, Nothing 5, Nubia 5, Huawei 3, Infinix 2, Realme 2, Redmi 2, iQOO 1, POCO 1, Apple 1

| แบรนด์ | รุ่น | สีที่มีอยู่ | สีทางการที่ขาด |
|---|---|---|---|
| Tecno | TECNO POP 20C | Sunset Orange | Breeze Blue, Lunar Titanium, Midnight Black |
| Tecno | TECNO SPARK 50C | Burgundy Red | TBD (verify) |
| Tecno | TECNO SPARK 40 Pro | Lake Blue | TBD (verify) |
| Tecno | TECNO POVA 7 5G | Magic Silver, Oasis Green | Geek Black |
| Tecno | TECNO POVA 8 5G | Helios Orange, Graphite Black, Arc White | Echo Green |
| Tecno | TECNO POVA 8 Pro 5G | Graphite Black, Arc White | Tundra Green |
| Tecno | TECNO POVA Slim 5G | Sky Blue, Slim White | Black (verify official name) |
| Tecno | TECNO CAMON Slim 5G | Matisse Black, Burgundy Red | TBD (verify) |
| Nothing | Nothing Phone (3) | Black | White |
| Nothing | Nothing Phone (3a) | Black | White, Blue |
| Nothing | Nothing Phone (3a) Pro | Grey | Black |
| Nothing | Nothing Phone (4a) | White | TBD (verify) |
| Nothing | Nothing Phone (4b) | Blue | TBD (verify) |
| Nubia | nubia A37e | Cosmic Orange | Silver Gray, Ice Blue |
| Nubia | nubia Focus 2 | Aurora White | Cerulean Blue, Obsidian Black |
| Nubia | nubia Neo 3 5G | Titanium Gold | Shadow Black, Cyber Silver |
| Nubia | nubia Neo 3 GT | Interstellar Gray | Electro Yellow, Hailstone White |
| Nubia | nubia V80 Design | Peach Fuzz, Pale Amber | Midnight Black |
| Honor | HONOR 400 5G | Desert Gold | Midnight Black (+verify others) |
| Honor | HONOR 400 Lite 5G | Velvet Grey | Marrs Green (+verify others) |
| Honor | HONOR X5c Plus | Ocean Cyan | Meteor Silver (+verify) |
| Honor | HONOR X9d 5G | Reddish Brown, Midnight Black | Gold (verify official name) |
| Honor | HONOR Magic V5 | Reddish Brown | Dawn Gold, Ivory White |
| Honor | HONOR Magic V6 | Red, White | Gold |
| Honor | HONOR 600 Lite 5G | Sprout Green, Desert Gold, Velvet Black | Velvet Grey (verify TH official) |
| Huawei | HUAWEI nova Y74 | Black | Blue |
| Huawei | HUAWEI Pura 90s Pro | Guava Soda | Mulberry Black (+verify) |
| Huawei | HUAWEI Pura 90s Pro Max | Orange Ocean, Graphite Black | TBD (verify) |
| iQOO | iQOO Z11 | Glacier Blue | Cosmic Black |
| Infinix | Infinix NOTE Edge | Shadow Black | Stellar Blue (+verify) |
| Infinix | Infinix HOT 70 Pro 5G+ | Thermo Orange, Night Pulse | Silk Glow Purple, Mirage Green (verify) |
| Realme | realme 14 5G | Storm Titanium | Mecha Silver (+verify) |
| Realme | realme C85 (4G) | Swan Black | TBD 2nd color (verify) |
| Redmi | REDMI Note 15 Pro+ 5G | Black | Glacier Blue, Mocha Brown |
| Redmi | REDMI 15 5G | Midnight Black, Titan Gray | Ripple Green |
| POCO | POCO M8 Pro 5G | Green | Black, Silver |
| Apple | iPhone 17 Pro | Deep Blue | Cosmic Orange, Silver |

> ⚠️ **มีงานเติมสีอีกชุดหนึ่งกำลังทำอยู่บนเครื่องต้นทางตอนที่ทำ snapshot นี้**
> - \`missing_colors_audit.json\` ยังระบุทั้ง 37 รุ่นเป็น \`pending\`
> - แต่ตรวจ Drive ตอนประมาณ 14:05 น. (UTC+7) พบว่า **TECNO POP 20C ถูกอัปเดตแล้ว** มีครบ 4 สี (sunset-orange, breeze-blue, lunar-titanium, midnight-black) อัปโหลดเมื่อ 13:50 น.
> - Tecno รุ่นอื่นในรายการยังเป็นไฟล์เดิมจาก 13–14 ธ.ค.
> - **ดังนั้นก่อนทำรุ่นใด ให้ \`list_folder\` โฟลเดอร์ของรุ่นนั้นบน Drive ก่อนเสมอ** ถ้ามีสีครบแล้วให้ข้าม และอย่าเขียนทับงานที่อีกชุดกำลังทำ

### ขั้นตอนทำงานต่อ (SOP)
1. อ่านไฟล์นี้ → \`state/missing_colors_audit.json\` → \`state/catalog_progress.json\`
2. เลือกรุ่นที่ \`status\` ยังเป็น \`pending\` (เริ่มจาก Tecno ตามที่ผู้ใช้ยกตัวอย่าง POP 20C)
3. \`list_folder\` โฟลเดอร์รุ่นนั้นบน Drive เพื่อดูว่ามีสีอะไรอยู่แล้ว
4. ยืนยัน **รายชื่อสีทางการทั้งหมด** ของรุ่นจากเว็บทางการ/แหล่งที่เชื่อถือได้ (ใช้ชื่อสีทางการ)
5. หารูปทางการ (หรือ Jaymart/BaNANA สำหรับ Infinix/Tecno, honor.com สำหรับ Honor) ของทุกสีที่ขาด เก็บไว้ที่ \`/workspace/nut-mobile/raw/\`
6. แก้ \`config.json\` ของรุ่นนั้นใน \`/workspace/nut-mobile/<brand>/<slug>/\` ให้มีครบทุกสี แล้วรัน \`build_set.py\`
7. ตรวจทุก PNG ด้วยตา
8. อัปโหลด PNG ใหม่ขึ้นโฟลเดอร์รุ่นเดิม ถ้าย้าย/แทนที่ไฟล์เดิม (01, 02) ให้ trash ไฟล์เก่าก่อน แล้วอัปเดต Doc ให้รายชื่อสีครบ
9. \`list_folder\` ตรวจซ้ำว่าครบและไม่มีไฟล์ซ้ำ
10. อัปเดต \`status\` ของรุ่นนั้นในไฟล์ audit (บนเครื่องทำงาน) เป็น done
11. รายงานผู้ใช้เป็นภาษาไทยพร้อมลิงก์โฟลเดอร์ Drive เป็นชุดๆ

## 10) โครงสร้างรีโป

\`\`\`text
nut-mobile-catalog-workflow/
├── README.md                      จุดเริ่มต้น (ไทย + English)
├── HANDOFF_PROMPT.md              พร้อมต์หลัก + SOP (ไฟล์นี้)
├── scripts/build_set.py           ตัวสร้างชุดรูป
├── examples/sample_config.json    config ตัวอย่าง (iPhone 16)
├── examples/sample_doc_iphone-16.md  ตัวอย่างเนื้อหา Doc สเปคและราคา
├── state/catalog_progress.json    ตัวติดตามแคตตาล็อก
└── state/missing_colors_audit.json รายการรุ่นที่ต้องเติมสี
\`\`\`
