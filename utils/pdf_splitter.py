from PyPDF2 import PdfReader, PdfWriter

def split_pdf(path):
    reader = PdfReader(path)
    writer = PdfWriter()

    writer.add_page(reader.pages[0])

    output_path = 'converted/split_page.pdf'

    with open(output_path, 'wb') as output:
        writer.write(output)

    return output_path
