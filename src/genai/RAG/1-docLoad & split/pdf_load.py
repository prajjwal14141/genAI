from pathlib import Path
from langchain_core.documents import Document
from pypdf import PdfReader

# 1. Point to your PDF file
file_path = Path("src/Projects/2-CourseMate/doc_load/deep-learning.pdf")

# 2. Read the PDF as it is
reader = PdfReader(file_path)

# 3. Convert each page into a LangChain Document
docs = [
    Document(
        page_content=page.extract_text() or "",
        metadata={
            "source": str(file_path),
            "page": i + 1,  # 1-indexed page number
        },
    )
    for i, page in enumerate(reader.pages)      #enumerate the pages to document
]