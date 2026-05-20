from PyPDF2 import PdfMerger

def merge_pdfs(paths):
    merger = PdfMerger()

    for path in paths:
        merger.append(path)

    output_path = 'converted/merged.pdf'
    merger.write(output_path)
    merger.close()

    return output_path
