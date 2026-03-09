import fitz

doc = fitz.open(r"C:\app\StockValuationAI_Genspark\StockValuationAI.pdf")
text = ""
for page in doc:
    text += page.get_text()

with open(r"C:\app\StockValuationAI_Genspark\pdf_text.txt", "w", encoding="utf-8") as f:
    f.write(text)
