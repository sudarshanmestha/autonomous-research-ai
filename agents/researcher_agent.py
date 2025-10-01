from langchain_groq import ChatGroq
import os
import json
from tools.tavily_search import web_search_tool


def run_researcher_agent(query):
    # Initialize Groq LLM
    llm = ChatGroq(
        temperature=0.7,
        model_name="llama-3.3-70b-versatile",
        groq_api_key=os.getenv("GROQ_API_KEY"),
    )

    # 🔍 Step 1: Get search results using Tavily
    raw_results = web_search_tool.run(query)

    # 🔄 Step 2: Parse JSON string into Python list (if needed)
    if isinstance(raw_results, str):
        try:
            results = json.loads(raw_results)
        except json.JSONDecodeError:
            return "❌ Failed to parse Tavily search results."
    else:
        results = raw_results or []

    if not results:
        return "⚠️ No search results found."

    # 📚 Step 3: Combine all search result content
    combined_content = "\n\n".join(
        [item.get("content", "") for item in results if isinstance(item, dict)]
    )

    # 🧠 Step 4: Create a summarization prompt
    prompt = f"""
    Summarize the following search results about the topic: '{query}'.

    Search Results:
    {combined_content}
    """

    # Run LLM
    summary_response = llm.invoke(prompt)
    summary = (
        summary_response.content
        if hasattr(summary_response, "content")
        else str(summary_response)
    )

    return summary
