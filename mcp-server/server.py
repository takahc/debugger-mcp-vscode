from mcp.server.fastmcp import FastMCP
from vscode_connector import VSCodeConnector
from logger import logger
import argparse


# Create an MCP server
mcp = FastMCP("Debugger MCP Server")
vscode = VSCodeConnector("http://localhost:5678")


@mcp.tool()
def set_vscode_server_url(url: str):
    """Set the VSCode server URL for the connector."""
    vscode.server_url = url
    logger.info(f"VSCode server URL set to: {url}")
    return {"status": "success", "message": f"VSCode server URL set to: {url}"}

@mcp.tool()
def start_debugging(program_path: str):
    """Start debugging a program via the VSCode server."""
    result = vscode.start_debugging(program_path)
    if result is None:
        logger.error("Failed to start debugging on VSCode server.")
        return {"status": "error", "message": "Failed to start debugging on VSCode server."}
    logger.info(f"Debugging started: {result}")
    return {"status": "success", "result": result}

# Add an addition tool
@mcp.tool()
def get_variables(frame_id=None):
    """Retrieve variables in current debug session."""
    vars = vscode.get_variables(frame_id)
    if vars is None:
        logger.error("Failed to retrieve variables from VSCode server.")
        return {"status": "error", "message": "Failed to retrieve variables from VSCode server."}
    logger.info(f"Retrieved variables: {vars}")
    return {"status": "success", "variables": vars}

@mcp.tool()
def evaluate_expression(expression: str, frame_id=None):
    """Evaluate an expression in the current debug context."""
    result = vscode.evaluate_expression(expression, frame_id)
    if result is None:
        logger.error("Failed to evaluate expression on VSCode server.")
        return {"status": "error", "message": "Failed to evaluate expression on VSCode server."}
    logger.info(f"Evaluated expression result: {result}")
    return {"status": "success", "result": result}

    
if __name__ == "__main__":
    try:
        logger.info("Starting MCP server...")
        # parser = argparse.ArgumentParser(description="Start the MCP server.")
        # parser.add_argument("--host", type=str, default="localhost", help="Host for the MCP server")
        # parser.add_argument("--port", type=int, default=8000, help="Port for the MCP server")
        # args = parser.parse_args()
        mcp.run()
    except Exception as e:
        logger.error(f"Error starting MCP server: {e}")