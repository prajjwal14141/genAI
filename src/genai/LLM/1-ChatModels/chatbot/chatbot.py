from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# Load GROQ_API_KEY from .env
load_dotenv()

# Initialize Groq's free-tier flagship model
llm = init_chat_model(
    "groq:openai/gpt-oss-120b",
    temperature=0.7,
    max_retries=2,
)


# chat history/context saving - basic approach - short term memory

messages =[
    SystemMessage(content="You are a cinephile ai agent. Give answers as this behaviour")       # setting up system 
]

# providing the content prompe - user side
print("----------------------TYPE 'exit' to end chat--------------------------")
while True:
    prompt = input("User : ")
    if(prompt == "exit"):
            break
    
    messages.append(HumanMessage(content=prompt))       # Object of human message stored
    
    response = llm.invoke(messages)       # Invoke the model
    messages.append(AIMessage(content=response.content))
    print("Bot: ", response.content)


print(messages)