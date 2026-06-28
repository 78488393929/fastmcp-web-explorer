# FastMCP Web Explorer 🚀

A fast, lightweight Model Context Protocol (MCP) server built with Python. This MCP server provides a `web_search` tool that allows AI models and AI assistants (like Claude Desktop) to perform live internet searches using DuckDuckGo (without requiring any API keys).

## 🌟 Features
- Fast web search without API keys (Powered by DuckDuckGo).
- Native support for Anthropic's **Model Context Protocol (MCP)** via the `mcp` library.
- Easy to run locally and plug into any MCP client.

## ⚙️ Installation

1. Clone this repository:
```bash
git clone https://github.com/YOUR_USERNAME/fastmcp-web-explorer.git
cd fastmcp-web-explorer
```

2. Create a virtual environment and install the dependencies:
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

## 🚀 Usage

### With Claude Desktop
Add this server to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "fastmcp-web-explorer": {
      "command": "python",
      "args": [
        "C:/Absolute/Path/To/fastmcp-web-explorer/main.py"
      ]
    }
  }
}
```

### With MCP Inspector (UI Testing)
You can test the tools visually using the MCP Inspector:
```bash
npx @modelcontextprotocol/inspector python main.py
```

## 🛠 Tools Exposed
- `web_search`: Takes a `query` (string) and an optional `max_results` (int) parameter. Returns the top web search results formatted as JSON.
- `visit_website`: Takes a `url` (string) and an optional `max_length` (int) parameter. Visits the website, removes ads/menus, and returns the pure article text.
