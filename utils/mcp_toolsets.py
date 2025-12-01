from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams, StreamableHTTPServerParams
from mcp import StdioServerParameters


def get_notion_mcp_agent(notion_token: str, timeout: int = 30) -> McpToolset:
    return McpToolset(
        connection_params=StdioConnectionParams(
            server_params=StdioServerParameters(
                command="npx",
                args=[
                    "-y",
                    "@notionhq/notion-mcp-server",
                ],
                env={
                    "NOTION_TOKEN": notion_token,
                }
            ),
            timeout=timeout,
        ),
    )


def get_github_toolset(github_token: str, timeout: int = 30) -> McpToolset:
    return McpToolset(
        connection_params=StreamableHTTPServerParams(
            url="https://api.githubcopilot.com/mcp/",
            headers={
                "Authorization": f"Bearer {github_token}",
                "X-MCP-Toolsets": "all",
                "X-MCP-Readonly": "true"
            },
            timeout=timeout
        ),
    )
