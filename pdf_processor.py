import pymupdf 

def extract_text(pdf_path):
    document = pymupdf.open(pdf_path)
    extracted_text=""

    for page_number,page in enumerate(document,start=1):
        page_text=page.get_text()
        extracted_text += f"\n--- Page {page_number} ---\n{page_text}"

    document.close()
    return extracted_text

if __name__=="__main__":

    old_text=extract_text("old_law.pdf")
    new_text=extract_text("new_law.pdf")

    print("Old law characters:",len(old_text))
    print("New law characters:",len(new_text))
