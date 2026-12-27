from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# TextLoaders
from langchain_community.document_loaders import TextLoader
data = TextLoader("src/Projects/2-CourseMate/doc_load/notes.txt")
docs = data.load()




print(docs)