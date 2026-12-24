from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

#create embedding model
embed = GoogleGenerativeAIEmbeddings(model='models/gemini-embedding-001', output_dimensionality= 32) 

# create embeddings of a sentence/query
sen = "this is nice nd fun"
vector_q = embed.embed_query(sen)

print ("QUERY")
print(vector_q, "=======================================================================================================")

# for a document

text = [
    "this is nice",
    "its literally a lot of fun",
    "this aims to learn GenAi"
]

vector_d = embed.embed_documents(text)
print("DOCUMENT")
print(vector_d)