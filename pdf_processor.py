import pymupdf 

def extract_text(pdf_path):
    document = pymupdf.open(pdf_path)git rm -r --cached myenv
    extracted_text=""

    for page in document:
        extracted_text+=page.get_text()

    document.close()
    return extracted_text

if __name__=="__main__":

    old_text=extract_text("old_law.pdf")
    new_text=extract_text("new_law.pdf")

    print("Old law characters:",len(old_text))
    print("New law characters:",len(new_text))
