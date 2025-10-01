from langchain_tavily import TavilySearch

import os

# Initialize web_search_tool with Tavily API key from environment
web_search_tool = TavilySearch(k=5, tavily_api_key=os.getenv("TAVILY_API_KEY"))

def get_search_tool():
    return TavilySearch(k=5, tavily_api_key=os.getenv("TAVILY_API_KEY"))