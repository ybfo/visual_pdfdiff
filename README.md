visual_pdfdiff
=======
An extension/modification of https://github.com/cascremers/pdfdiff


Command-line tools to inspect the difference between two PDF files.
This package includes two tools:
1. `pdfdiff.py`: Compares the text content of two PDFs and displays the diff in a text diff viewer.
2. `visual_pdf_diff.py`: Generates a new PDF file where text changes (insertions/modifications) are highlighted in yellow.


Purpose and function
--------------------

### `pdfdiff.py`

`pdfdiff.py` takes two arguments, each being the filename of a PDF file,
and generates a textual diff between the two. It visualises this diff
using the first diff-viewer it finds on the system.

`pdfdiff.py` relies on `pdftotext` to extract the plaintext from a PDF
file.  However, small changes in the text between two PDF files can make
a huge difference in the resulting extracted text. More often than not,
the difference is so large that doing a `diff` on the output does not
yield a sensible result.

The main function of this program is to normalize the output
of `pdftotext`, such that the result is suitable for diff viewing. To
achieve this, it attempts to detect sentence endings to reformat
paragraphs and lines.  Along the way, it removes some ligature encodings
to give `diff` viewers an easier time. After this normalisation
procedure, `diff` viewers commonly yield a substantially better
comparison between the contents of the files.

Note that if a single file is provided as input, `pdfdiff.py` will directly
output the normalised text, enabling its use as a preprocessor for other
tools.

### `visual_pdf_diff.py`

`visual_pdf_diff.py` compares two PDF files and produces a **new PDF file** 
that contains the pages of the second PDF, but with all text changes (relative to the first PDF)
highlighted in **light yellow**. This allows for a quick visual inspection of what has been added or modified 
in the context of the original layout.

It uses `PyMuPDF` to extract text coordinates and `difflib` to find changes.


Usage
-----

### 1. Visual Diff (visual_pdf_diff.py)

This tool compares two PDF files and generates a new PDF with changes highlighted in yellow.

**Syntax:**
```bash
python visual_pdf_diff.py <old_pdf> <new_pdf> [--output <output_pdf>]
```

**Example:**
```bash
python visual_pdf_diff.py v1.pdf v2.pdf --output diff.pdf
```

### 2. Text Diff (pdfdiff.py)

This tool converts PDFs to text and opens a diff viewer (like kdiff3, meld, or git diff) to show textual changes.

**Syntax:**
```bash
python pdfdiff.py <file1> <file2>
```

**Example:**
```bash
python pdfdiff.py thesis_v1.pdf thesis_v2.pdf
```


Requirements
------------

### General
- `Python 3.x`

### For `pdfdiff.py`
- `pdftotext`, which is part of the `xpdf` or `poppler-utils` package.
- A diff viewer, preferably one that supports unicode, like `kdiff3` or
  `meld`. If these don't work for you, you can use `xxdiff`, `tkdiff`,
  `opendiff`, `vimdiff`, `git diff` or even good old `diff`.

### For `visual_pdf_diff.py`
- `pymupdf` library.

You can install the Python dependencies using:

    pip install -r requirements.txt


Caveats
-------

- `pdfdiff` ignores many elements of PDF files, such as figures. As a
  result, if the (textual) difference between two files is empty, there
  is no guarantee that the PDF files are identical.

- Some PDF files do not contain embedded text. In this case `pdftotext`
  will not work correctly, and will return empty diffs. In this case you
  would need to resort to OCR (Optical Character Recognition) to extract
  the text. This is outside the scope of this program.


Use cases
---------

- (Scientific) Reviews: you reviewed version A of a paper, and receive
  version B, and wonder what the changes are.


