from dotenv import load_dotenv
load_dotenv()
from pathlib import Path
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# TextLoaders
from langchain_core.documents import Document
file_path = Path("src/Projects/2-CourseMate/doc_load/notes.txt")
docs = [
    Document(
        page_content=file_path.read_text(encoding="utf-8"),
        metadata={"source": str(file_path)},
    )
]

# model 
model = ChatGroq(model="openai/gpt-oss-120b")

# Prompt templates - to query 
template = ChatPromptTemplate([
    ("system", "you are a helpful AI assistant that summarizes given text"),
    ("human", "{data}"),
])

prompt = template.format_messages(data = docs[0].page_content)


# final output of RAG(data+LLM)
response = model.invoke(prompt)
print(response.content)