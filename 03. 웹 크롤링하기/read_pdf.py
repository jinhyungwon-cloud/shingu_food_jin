import PyPDF2

pdf_path = "웹 크롤링_학교식단_강의자료.pdf"
try:
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        text = ""
        for i, page in enumerate(reader.pages):
            text += page.extract_text() + "\n"
        
        lines = text.split('\n')
        found = False
        for i, line in enumerate(lines):
            if "requests." in line or "BeautifulSoup" in line or "FR_BBS" in line or "shingu.ac" in line:
                print(f"--- Snippet near line {i} ---")
                start = max(0, i - 5)
                end = min(len(lines), i + 15)
                print("\n".join(lines[start:end]))
                print("-" * 50)
                found = True
                
        if not found:
            print("Could not find any crawler code in the PDF.")
except Exception as e:
    print(f"Error reading PDF: {e}")
