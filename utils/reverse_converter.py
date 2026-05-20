import pdfplumber

def pdf_to_text(pdf_path):
    output_path = 'converted/output.txt'
    text = ''

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(text)

    return output_path
