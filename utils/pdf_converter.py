from PIL import Image

def image_to_pdf(image_path):
    image = Image.open(image_path)
    pdf_path = 'converted/output.pdf'
    image.convert('RGB').save(pdf_path)
    return pdf_path
