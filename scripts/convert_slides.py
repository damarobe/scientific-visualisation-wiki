"""Incrementally transcribe and render lecture decks. Run from repository root."""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import fitz
from PIL import Image

def convert(file):
    lecture = int(re.search(r'Lecture (\d+)', file.name)[1])
    folder = Path(f'docs/slides/l{lecture}')
    folder.mkdir(parents=True, exist_ok=True)
    index = folder / 'inventory.json'
    digest = hashlib.sha256(file.read_bytes()).hexdigest()
    if index.exists() and json.loads(index.read_text(encoding='utf-8'))['sha256'] == digest:
        return
    pages = []
    for n, page in enumerate(fitz.open(file), 1):
        pix = page.get_pixmap(matrix=fitz.Matrix(1152/page.rect.width,1152/page.rect.width), alpha=False)
        im = Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        image = f'{n:03}.webp'
        im.save(folder/image, quality=82,method=2)
        text = page.get_text(sort=True).strip()
        native = text
        mode = 'PDF text'
        if len(text)<65:
            try:
                raw = subprocess.check_output(['tesseract',str(folder/image),'stdout','--psm','11'],stderr=subprocess.DEVNULL, env={**os.environ,'OMP_THREAD_LIMIT':'1'}).decode().strip()
                if len(raw)>len(text): text,mode = raw,'OCR · check against figure'
            except (FileNotFoundError,subprocess.CalledProcessError): pass
        pages.append(dict(n=n,image=image,text=text,mode=mode,native=native if text!=native else None))
    tmp=index.with_suffix('.tmp')
    tmp.write_text(json.dumps(dict(source=file.name,sha256=digest,pages=pages),ensure_ascii=False),encoding='utf-8')
    tmp.replace(index)

if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=4) as pool:
        list(pool.map(convert,sorted(Path(sys.argv[1]).glob('Lecture *.pdf'))))
