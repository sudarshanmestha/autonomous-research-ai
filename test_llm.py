from langchain_groq import ChatGroq
import os

groq_key = os.getenv("GROQ_API_KEY")
if not groq_key:
    print("❌ GROQ_API_KEY not set")
    exit(1)

llm = ChatGroq(
    temperature=0.7,
    model_name="llama-3.3-70b-versatile",
    groq_api_key=groq_key,
)

prompt = "Summarize AI advancements in 2025."
response = llm.invoke(prompt)
print("✅ Success! Response:", response.content[:200] + "...")