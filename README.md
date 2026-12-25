# PDF Book Cover Extractor & Obsidian Note Generator

## Overview

Obsidian’s **Bookshelf / Bases** view cannot read YAML frontmatter from raw `.pdf` files, causing it to render black text placeholders instead of book covers. These two Python scripts automate the setup by:

1. **`extract_covers.py`** — Renders the first page of each local PDF book as a `.jpg` cover image.
2. **`create_notes.py`** — Generates a companion Markdown (`.md`) note for each PDF with cleaned titles, YAML frontmatter (`cover`, `pdf`, `status`, `tags`), and wikilinks for Obsidian.

---

## Prerequisites

* **Python 3.10+** (installed and available in your terminal / Git Bash)
* **PyMuPDF (`fitz`)** — required by `extract_covers.py`:

  ```bash
  pip install pymupdf
  ```

  *(Alternatively, run with `uv run --with pymupdf python extract_covers.py` if `uv` is in your `PATH`.)*

---

## Directory Structure

Both scripts assume the following folder layout inside your Obsidian vault (`C:\Personal\Books\Books\`):

```text
Books/
├── Books/Books/          # Source PDF files (PDF_DIR)
├── Covers/               # Generated .jpg cover images (OUT_DIR / COVERS_DIR)
└── Book Notes/           # Generated .md book notes (NOTES_DIR)
```

> **Note:** Adjust the path constants at the top of each script if your vault or PDF folder is located elsewhere. Ensure `Covers/` and `Book Notes/` live **inside** your Obsidian vault so Obsidian can resolve the links.

---

## Script 1: `extract_covers.py`

### Purpose

Scans a directory of `.pdf` files, extracts page 1 of each document at `1.5x` resolution for crisp thumbnails without bloated file sizes, and saves them as `.jpg` files matching the original PDF filename.

### Configuration

| Variable | Default Value | Description |
| :--- | :--- | :--- |
| `PDF_DIR` | `r"C:\Personal\Books\Books\Books\Books"` | Source directory containing `.pdf` files. |
| `OUT_DIR` | `r"C:\Personal\Books\Books\Covers"` | Output directory where `.jpg` covers are saved (auto-created if missing). |

### Behavior

* Iterates over all `*.pdf` files in `PDF_DIR`.
* **Idempotent:** Skips any PDF whose corresponding `.jpg` already exists in `OUT_DIR`.
* **Error handling:** Skips empty PDFs (`len(doc) == 0`) and catches/logs read errors without stopping the batch.

### Usage

```bash
python extract_covers.py
```

### Example Output

```text
Saved: AI Engineering Building Applications with Foundation Models .jpg
Saved: Clean Code.jpg
Saved: Grokking Algorithms.jpg
```

---

## Script 2: `create_notes.py`

### Purpose

Creates a Markdown note (`.md`) for each PDF in `PDF_DIR`, links its extracted cover image and source PDF in YAML frontmatter, and cleans messy download tags from the note title.

### Configuration

| Variable | Default Value | Description |
| :--- | :--- | :--- |
| `PDF_DIR` | `r"C:\Personal\Books\Books\Books\Books"` | Source directory containing `.pdf` files. |
| `COVERS_DIR` | `r"C:\Personal\Books\Books\Covers"` | Directory containing the extracted `.jpg` covers. |
| `NOTES_DIR` | `r"C:\Personal\Books\Books\Book Notes"` | Destination folder for generated `.md` notes (auto-created if missing). |

### Behavior

* **`clean_title(filename)`**: Strips `(z-library...)`, `(Z-Library...)`, `(1lib...)`, and `(z-lib...)` suffixes, replaces underscores (`_`) with spaces, and collapses extra whitespace.
* **Duplicate skipping**: Ignores filenames containing `"نسخة"` (Arabic duplicate copies).
* **Safe re-runs**: Skips any note that already exists in `NOTES_DIR` so existing highlights and annotations are never overwritten.

### Generated Note Format

```markdown
---
title: "Clean Code"
cover: "[[Clean Code.jpg]]"
pdf: "[[Clean Code.pdf]]"
status: to-read
tags:
  - book
---

# Clean Code

## Notes & Highlights
```

### Usage

```bash
python create_notes.py
```

### Example Output

```text
Created: AI Engineering Building Applications with Foundation Models.md
Created: Clean Code.md
Skipped (already exists): Grokking Algorithms.md
```

---

## Obsidian Setup & Troubleshooting

1. **Filter `Book view.base`**: Open your Bookshelf/Bases view, click **Filter**, and add:
   * `File extension` **is** `md`
   * `File folder` **is** `Book Notes`
2. **Map the cover property**: Open **Properties** / view settings next to `bookshelf` and set the cover/image field to `cover`.
3. **If covers still don’t appear**:
   * Confirm the `Covers/` folder is visible in Obsidian’s File Explorer.
   * Some Bases/Bookshelf setups expect a relative path instead of a wikilink. If `"[[Clean Code.jpg]]"` does not render, test `cover: "Covers/Clean Code.jpg"` on a single note and update `cover_link` in `create_notes.py` accordingly.