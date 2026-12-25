from pathlib import Path
import re

# مسار مجلد الكتب (اللي فيه ملفات الـ PDF)
PDF_DIR = Path(r"C:\Personal\Books\Books\Books\Books")

# مسار مجلد الأغلفة (اللي طلعنا فيه الصور)
COVERS_DIR = Path(r"C:\Personal\Books\Books\Covers")

# المسار اللي هتتحفظ فيه النوتس جوه الـ Vault بتاع Obsidian
NOTES_DIR = Path(r"C:\Personal\Books\Books\Book Notes")
NOTES_DIR.mkdir(parents=True, exist_ok=True)


def clean_title(filename: str) -> str:
  # شيل كل علامات z-library والمسافات الزيادة عشان الاسم يبقى نضيف في Bookshelf
  name = filename.strip()
  name = re.sub(
      r"\s*\((z-library|Z-Library|1lib|z-lib).*?\)",
      "",
      name,
      flags=re.IGNORECASE,
  )
  name = name.replace("_", " ").strip()
  return re.sub(r"\s+", " ", name)


for pdf_path in PDF_DIR.glob("*.pdf"):
  stem = pdf_path.stem

  # تخطي النسخة المكررة بالعربي
  if "نسخة" in stem:
    continue

  cover_path = COVERS_DIR / f"{stem}.jpg"
  title = clean_title(stem)
  note_path = NOTES_DIR / f"{title}.md"

  # لو النوت موجودة قبل كده، متمسحش اللي كاتبه جواها
  if note_path.exists():
    print(f"Skipped (already exists): {note_path.name}")
    continue

  cover_link = f"[[{cover_path.name}]]" if cover_path.exists() else ""
  pdf_link = f"[[{pdf_path.name}]]"

  content = f"""---
title: "{title}"
cover: "{cover_link}"
pdf: "{pdf_link}"
status: to-read
tags:
  - book
---

# {title}

## Notes & Highlights

"""
  note_path.write_text(content, encoding="utf-8")
  print(f"Created: {note_path.name}")
