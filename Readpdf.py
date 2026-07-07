from pypdf import PdfReader
import os

pdf_file = r"C:\Users\arula\PyCharmMiscProject\medical insurance.pdf"

print("File exists:", os.path.exists(pdf_file))

if os.path.exists(pdf_file):
    reader = PdfReader(pdf_file)
    print("Total Pages:", len(reader.pages))

    for page in reader.pages:
        print(page.extract_text())
else:
    print("PDF file not found.")