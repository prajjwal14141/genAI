from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

# Load GROQ_API_KEY from .env
load_dotenv()

# Initialize Groq's free-tier flagship model
llm = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0.7,
    max_retries=2,
)


# chat history/context saving - basic approach - short term memory

chat =[]

# providing the content prompe - user side
print("----------------------TYPE 'exit' to end chat--------------------------")
while True:
    prompt = input("User : ")
    chat.append(prompt)
    if(prompt == "exit"):
        break
    response = llm.invoke(chat)       # Invoke the model
    chat.append(response.content)
    print("Bot: ", response.content)

    
