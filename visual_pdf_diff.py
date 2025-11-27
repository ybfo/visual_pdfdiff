import sys
import fitz  # PyMuPDF
import difflib
import argparse

def get_document_words(doc):
    """
    Extracts all words from the document with their bounding boxes and page numbers.
    Returns a list of tuples: (word_string, rect, page_number)
    """
    words_list = []
    for page_num, page in enumerate(doc):
        # get_text("words") returns: (x0, y0, x1, y1, word, block_no, line_no, word_no)
        words = page.get_text("words")
        for w in words:
            rect = fitz.Rect(w[0], w[1], w[2], w[3])
            word_text = w[4]
            words_list.append((word_text, rect, page_num))
    return words_list

def main():
    parser = argparse.ArgumentParser(description="Generate a PDF with highlighted textual differences.")
    parser.add_argument("old_pdf", help="Path to the original PDF")
    parser.add_argument("new_pdf", help="Path to the new PDF")
    parser.add_argument("--output", "-o", default="diff_output.pdf", help="Path for the output PDF")
    args = parser.parse_args()

    print(f"Opening files:\nOld: {args.old_pdf}\nNew: {args.new_pdf}")
    
    try:
        doc_old = fitz.open(args.old_pdf)
        doc_new = fitz.open(args.new_pdf)
    except Exception as e:
        print(f"Error opening PDF files: {e}")
        sys.exit(1)

    print("Extracting text...")
    words_old = get_document_words(doc_old)
    words_new = get_document_words(doc_new)

    strings_old = [w[0] for w in words_old]
    strings_new = [w[0] for w in words_new]

    print("Calculating differences...")
    matcher = difflib.SequenceMatcher(None, strings_old, strings_new, autojunk=False)
    
    changes = []
    
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in ('replace', 'insert'):
            for k in range(j1, j2):
                changes.append(words_new[k])
    
    print(f"Found {len(changes)} words to highlight.")

    print("Highlighting changes in Light Yellow...")
    
    changes_by_page = {}
    for word_text, rect, page_num in changes:
        if page_num not in changes_by_page:
            changes_by_page[page_num] = []
        changes_by_page[page_num].append(rect)

    for page_num, rects in changes_by_page.items():
        if page_num >= len(doc_new):
            continue
        page = doc_new[page_num]
        
        # Add highlight annotations
        # Using a light yellow color. 
        # Standard Yellow is (1, 1, 0).
        light_yellow = (1, 1, 0.5) 
        
        for rect in rects:
            annot = page.add_highlight_annot(rect)
            annot.set_colors(stroke=light_yellow)
            annot.update()

    print(f"Saving to {args.output}...")
    doc_new.save(args.output, garbage=4, deflate=True)
    print("Done.")

if __name__ == "__main__":
    main()
