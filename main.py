import fitz
import pytesseract
from PIL import Image 
from pathlib import Path

def main():
    file = "book.pdf"
    pdf_file = fitz.open(file)
    img_dir = Path("./images")
    text_dir = Path("./text")
    img_dir.mkdir(exist_ok=True, parents=True)
    text_dir.mkdir(exist_ok=True, parents=True)

    for page_no in range(len(pdf_file)):
        page = pdf_file.load_page(page_no)
        image_list = page.get_images(full=True)

        for i, img in enumerate(image_list):
            xref = img[0]
            base_image = pdf_file.extract_image(xref)
            img_bytes = base_image["image"]
            img_ext = base_image["ext"]

            img_name = f"{str(page_no + 1).zfill(2)}_{i + 1}.{img_ext}"

            with open(img_dir / img_name, 'wb') as fp:
                fp.write(img_bytes)

            img = Image.open(img_dir / img_name)

            text = pytesseract.image_to_string(img)

            text_file_name = f"{str(page_no + 1).zfill(2)}_{i + 1}.txt"
            with open(text_dir / text_file_name, 'w') as fp:
                fp.write(text)

if __name__ == "__main__":
    main()
    text = []
    paths = [text_path for text_path in Path("./text").glob("*.txt")] 

    paths = sorted(paths)
    breakpoint() 
    for text_path in paths:
        with open(text_path, 'r') as r:
            lines = r.readlines()
            text.append("".join(lines))

    with open('all_text.txt', "w") as w:
        lines = "\n".join(text)
        w.write(lines)
