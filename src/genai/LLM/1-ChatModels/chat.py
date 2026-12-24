# API server running

from dotenv import load_dotenv

load_dotenv()       # reads API key from .env file

from langchain.chat_models import init_chat_model       # to initiate building chatmodel using langchain
model_gemini = init_chat_model("google_genai:gemini-3.5-flash-lite")

# print(model_gemini)               # tells abt the model
response_gemini = model_gemini.invoke("Who are you?")
print(response_gemini.text)