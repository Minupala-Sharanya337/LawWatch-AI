from pdf_processor import extract_text

import difflib

def compare_texts(old_text, new_text):
    differences=difflib.unified_diff(
        old_text.splitlines(),
        new_text.splitlines(),
        fromfile="old Law",
        tofile="new Law",
        lineterm=""
    )
    return "\n".join(differences)
if __name__=="__main__":
    old_text=extract_text("old_law.pdf")
    new_text=extract_text("new_law.pdf")

    result=compare_texts(old_text,new_text)
    print(result[:3000])
