from langchain_ollama import ChatOllama

model = ChatOllama(model="llama3")

response = model.invoke("Hello")

print(response.content)