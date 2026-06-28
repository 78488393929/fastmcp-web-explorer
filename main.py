import asyncio
import json
import requests
from bs4 import BeautifulSoup
from mcp.server.fastmcp import FastMCP
from ddgs import DDGS

# Create an MCP server instance
mcp = FastMCP("FastMCP Web Explorer")

@mcp.tool()
async def web_search(query: str, max_results: int = 5) -> str:
    """
    Perform a web search using DuckDuckGo and return the results.
    Useful for answering questions about recent events, stocks, or anything requiring internet access.
    
    Args:
        query: The search term or question to look up on the web.
        max_results: The maximum number of results to return (default 5).
    """
    try:
        # Run synchronous duckduckgo_search in a thread pool to avoid blocking async event loop
        results = await asyncio.to_thread(_perform_search, query, max_results)
        return json.dumps(results, ensure_ascii=False, indent=2)
    except Exception as e:
        return f"Error performing web search: {str(e)}"

@mcp.tool()
async def visit_website(url: str, max_length: int = 10000) -> str:
    """
    Visit a specific website URL and extract the main article or text content.
    Useful for reading the full content of a news article or documentation page found via web_search.
    It automatically removes ads, menus, and boilerplate text.
    
    Args:
        url: The web URL to visit and read.
        max_length: The maximum number of characters to return (default 10000) to prevent token overflow.
    """
    try:
        results = await asyncio.to_thread(_fetch_and_extract, url)
        if not results:
            return "Error: Could not extract text content from the given URL. The site might be blocking bots or requires JavaScript."
        
        if len(results) > max_length:
            results = results[:max_length] + f"\n... (Text truncated due to length limit of {max_length} characters)"
            
        return results
    except Exception as e:
        return f"Error visiting website: {str(e)}"

def _perform_search(query: str, max_results: int):
    ddgs = DDGS()
    results = list(ddgs.text(query, max_results=max_results))
    return results

def _fetch_and_extract(url: str) -> str:
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Remove script, style, header, footer, and nav tags to clean up the text
    for element in soup(["script", "style", "header", "footer", "nav", "aside", "noscript"]):
        element.decompose()
        
    text = soup.get_text(separator=' ', strip=True)
    return text

if __name__ == "__main__":
    # Start the server using stdio transport
    mcp.run()
