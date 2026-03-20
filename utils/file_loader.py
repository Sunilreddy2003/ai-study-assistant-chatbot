from PyPDF2 import PdfReader

def load_pdf(file):
    try:
        text = ""
        reader = PdfReader(file)

        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

        return text

    except Exception as e:
        print("Error reading PDF:", e)
        return ""