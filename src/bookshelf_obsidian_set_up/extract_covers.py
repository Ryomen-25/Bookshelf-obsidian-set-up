from pathlib import Path
import fitz

# Books folder

pdf_dir = Path(r"C:\Personal\Books\Books\Books\Books")

# Where will the covers will be saved
covers_dir = Path(r"C:\Personal\Books\Books\Covers")
# make folder if not exists
covers_dir.mkdir(parents=True, exist_ok=True)

for pdf_path in pdf_dir.glob("*.pdf"):
    cover_file = covers_dir / f"{pdf_path.stem}.jpg"
    
    if cover_file.exists():
        continue
    
    try:
        with fitz.open(pdf_path) as doc:
            if len(doc) == 0:
                continue
            
            page = doc[0]
            
            #scaling
            pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5))
            pix.save(cover_file)
            
            print(f"Saved: {out_file.name}")
    except Exception as e:
        print(f"Failed on {pdf_path.name}: {e}")