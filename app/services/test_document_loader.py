
from app.services.document_loader import load_pdf

pdf_path = "data/ai_research_assistant_sample.pdf"

try:
    documents = load_pdf(pdf_path)

    print("PDF loaded successfully!")
    print("Total pages extracted:", len(documents))

    for document in documents:
        print("\nPage:", document["metadata"]["page"])
        print("Source:", document["metadata"]["source"])
        print("Text:", document["text"])

except Exception as error:
    print("Error:", error)
