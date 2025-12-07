#!/usr/bin/env python3
"""
MCP Server Bridge for FastAPI
This script acts as a bridge between Claude Desktop (stdio MCP protocol)
and the FastAPI HTTP server.
"""
import sys
import json
import logging
import asyncio
import subprocess
import time
import httpx
from typing import Any, Dict

# Configure logging to stderr (stdout is reserved for MCP protocol)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger(__name__)

# FastAPI server configuration
FASTAPI_HOST = "127.0.0.1"
FASTAPI_PORT = 8000
FASTAPI_BASE_URL = f"http://{FASTAPI_HOST}:{FASTAPI_PORT}"
STARTUP_WAIT_SECONDS = 5

# Global HTTP client
http_client: httpx.AsyncClient = None
fastapi_process: subprocess.Popen = None


async def start_fastapi_server():
    """Start the FastAPI server as a subprocess."""
    global fastapi_process
    
    try:
        logger.info("Starting FastAPI server...")
        fastapi_process = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app.main:app", 
             "--host", FASTAPI_HOST, "--port", str(FASTAPI_PORT)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait for server to start
        logger.info(f"Waiting {STARTUP_WAIT_SECONDS} seconds for server to start...")
        await asyncio.sleep(STARTUP_WAIT_SECONDS)
        
        # Check if server is responding
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{FASTAPI_BASE_URL}/health", timeout=5.0)
                if response.status_code == 200:
                    logger.info("FastAPI server started successfully")
                    return True
        except Exception as e:
            logger.warning(f"Health check failed: {e}, but continuing...")
            return True
            
    except Exception as e:
        logger.error(f"Failed to start FastAPI server: {e}")
        return False


async def stop_fastapi_server():
    """Stop the FastAPI server."""
    global fastapi_process
    if fastapi_process:
        logger.info("Stopping FastAPI server...")
        fastapi_process.terminate()
        try:
            fastapi_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            fastapi_process.kill()


async def handle_mcp_request(request: Dict[str, Any]) -> Dict[str, Any]:
    """Handle an MCP request and forward it to FastAPI."""
    global http_client
    
    method = request.get("method")
    params = request.get("params", {})
    request_id = request.get("id")
    
    logger.info(f"Handling MCP request: {method}")
    
    try:
        if method == "tools/list":
            # Return available tools
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "tools": [
                        {
                            "name": "mcp_health_check",
                            "description": "Check the health status of the MCP service",
                            "inputSchema": {
                                "type": "object",
                                "properties": {},
                                "required": []
                            }
                        },
                        {
                            "name": "mcp_process_items",
                            "description": "Process a batch of items with request tracing and structured results",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "payload": {
                                        "type": "object",
                                        "properties": {
                                            "items": {
                                                "type": "array",
                                                "items": {
                                                    "type": "object",
                                                    "properties": {
                                                        "id": {
                                                            "type": "string",
                                                            "description": "Unique identifier for the item"
                                                        },
                                                        "fail": {
                                                            "type": "boolean",
                                                            "description": "Optional flag to simulate processing failure"
                                                        },
                                                        "data": {
                                                            "type": "object",
                                                            "description": "Optional additional data for the item"
                                                        }
                                                    },
                                                    "required": ["id"]
                                                }
                                            }
                                        },
                                        "required": ["items"]
                                    }
                                },
                                "required": ["payload"]
                            }
                        }
                    ]
                }
            }
        
        elif method == "tools/call":
            # Call a tool
            tool_name = params.get("name")
            tool_arguments = params.get("arguments", {})
            
            if tool_name == "mcp_health_check":
                response = await http_client.get(f"{FASTAPI_BASE_URL}/api/v1/mcp/health")
                result = response.json()
                
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(result, indent=2)
                            }
                        ]
                    }
                }
            
            elif tool_name == "mcp_process_items":
                response = await http_client.post(
                    f"{FASTAPI_BASE_URL}/api/v1/mcp/process",
                    json=tool_arguments,
                    headers={"Content-Type": "application/json"}
                )
                result = response.json()
                
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "content": [
                            {
                                "type": "text",
                                "text": json.dumps(result, indent=2)
                            }
                        ]
                    }
                }
            
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {
                        "code": -32601,
                        "message": f"Unknown tool: {tool_name}"
                    }
                }
        
        elif method == "initialize":
            # Initialize the MCP server
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {
                        "tools": {}
                    },
                    "serverInfo": {
                        "name": "fastapi-mcp-server",
                        "version": "1.0.0"
                    }
                }
            }
        
        elif method == "notifications/initialized":
            # No response needed for notifications
            return None
        
        else:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {
                    "code": -32601,
                    "message": f"Method not found: {method}"
                }
            }
    
    except Exception as e:
        logger.error(f"Error handling request: {e}", exc_info=True)
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {
                "code": -32603,
                "message": f"Internal error: {str(e)}"
            }
        }


async def main():
    """Main event loop for the MCP server."""
    global http_client
    
    logger.info("Starting MCP Server Bridge...")
    
    # Start FastAPI server
    if not await start_fastapi_server():
        logger.error("Failed to start FastAPI server")
        sys.exit(1)
    
    # Initialize HTTP client
    http_client = httpx.AsyncClient(timeout=30.0)
    
    logger.info("MCP Server Bridge ready, listening for requests...")
    
    try:
        # Read requests from stdin
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            
            try:
                request = json.loads(line)
                logger.info(f"Received request: {request.get('method')}")
                
                response = await handle_mcp_request(request)
                
                if response:
                    # Write response to stdout
                    print(json.dumps(response), flush=True)
                    logger.info(f"Sent response for request ID: {request.get('id')}")
            
            except json.JSONDecodeError as e:
                logger.error(f"Invalid JSON received: {e}")
                continue
            except Exception as e:
                logger.error(f"Error processing request: {e}", exc_info=True)
                continue
    
    finally:
        # Cleanup
        logger.info("Shutting down...")
        if http_client:
            await http_client.aclose()
        await stop_fastapi_server()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Received interrupt signal")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
