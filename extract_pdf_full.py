import pdfplumber

pdf_path = r'c:\Users\Darsh\Downloads\task.pdf'
with pdfplumber.open(pdf_path) as pdf:
    print(f"Total pages: {len(pdf.pages)}\n")
    for i, page in enumerate(pdf.pages):
        print(f'{"="*50}')
        print(f'PAGE {i+1}')
        print(f'{"="*50}')
        text = page.extract_text()
        print(text if text else "No text found on this page")
        print("\n")
