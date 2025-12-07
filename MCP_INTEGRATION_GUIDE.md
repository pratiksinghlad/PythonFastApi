# MCP Server Integration Guide

This guide explains how to integrate the FastAPI HTTP MCP Server with Claude Desktop and other Copilot clients.

## Important Notes

- The FastAPI server is an **HTTP REST API**, not a traditional MCP subprocess server
- You must start the server **before** using it with Claude Desktop
- Claude Desktop connects to the running HTTP server

## Quick Start

### 1. Start the FastAPI Server

Open a terminal in the project directory and run:

```bash
# Windows
venv\Scripts\activate
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

# macOS/Linux
source venv/bin/activate
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### 2. Configure Claude Desktop

#### Windows
1. Open `%APPDATA%\Claude\claude_desktop_config.json`
2. Add or update the following configuration:

```json
{
  "mcpServers": {
    "fastapi-mcp-server": {
      "url": "http://127.0.0.1:8000/api/v1/mcp"
    }
  }
}
```

#### macOS/Linux
1. Open `~/.config/Claude/claude_desktop_config.json`
2. Add or update the configuration (same as above)

3. Restart Claude Desktop

## Available Endpoints

Once configured, Claude can access these endpoints:

### Health Check
```
GET /api/v1/mcp/health
```

**Request:**
```bash
curl http://127.0.0.1:8000/api/v1/mcp/health
```

**Response:**
```json
{
  "status": "ok"
}
```

### Process Items
```
POST /api/v1/mcp/process
```

**Request:**
```bash
curl -X POST http://127.0.0.1:8000/api/v1/mcp/process \
  -H "Content-Type: application/json" \
  -H "X-Request-Id: my-request-123" \
  -d '{
    "payload": {
      "items": [
        {"id": "1"},
        {"id": "2", "fail": true},
        {"id": "3", "data": {"key": "value"}}
      ]
    }
  }'
```

**Response:**
```json
{
  "request_id": "my-request-123",
  "processed_count": 3,
  "success_count": 2,
  "failure_count": 1,
  "results": [
    {
      "id": "1",
      "status": "success",
      "message": "Processed successfully",
      "original_data": null
    },
    {
      "id": "2",
      "status": "failed",
      "message": "Processing failed as requested",
      "original_data": null
    },
    {
      "id": "3",
      "status": "success",
      "message": "Processed successfully",
      "original_data": {"key": "value"}
    }
  ]
}
```

## Troubleshooting

### "Server disconnected" Error
- **Cause**: The FastAPI server is not running
- **Solution**: Start the server first (see step 1 above)

### Connection Refused (10061)
- **Cause**: Server is not listening on 127.0.0.1:8000
- **Solution**: 
  - Verify the server is running
  - Check that port 8000 is not in use by another application
  - Try a different port: `python -m uvicorn app.main:app --port 8001`

### Claude Says "Tool Not Found"
- **Cause**: Configuration not properly saved or Claude not restarted
- **Solution**:
  - Verify the config file is in the correct location
  - Ensure JSON syntax is correct
  - Restart Claude Desktop completely
  - Check that the server URL is accessible: `curl http://127.0.0.1:8000/api/v1/mcp/health`

### Changes Not Taking Effect
- **Solution**: Restart Claude Desktop after modifying config files

## API Documentation

Full interactive API documentation is available at:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc
- **OpenAPI JSON**: http://127.0.0.1:8000/api/v1/openapi.json

## Architecture

```
┌─────────────────┐
│  Claude Desktop │
└────────┬────────┘
         │ HTTP Request
         ↓
┌─────────────────────────────┐
│   FastAPI Server            │
│   (127.0.0.1:8000)         │
├─────────────────────────────┤
│ GET  /api/v1/mcp/health    │
│ POST /api/v1/mcp/process   │
└────────┬────────────────────┘
         │ Response
         ↓
┌─────────────────┐
│  Claude Desktop │
└─────────────────┘
```

## Using with Other Tools

The same endpoints can be used with:
- **cURL**: Shell scripting and testing
- **Postman**: Interactive API testing
- **Python/Node.js**: Programmatic integration
- **GitHub Copilot Chat**: Referencing endpoints in prompts

All tools can connect via HTTP to `http://127.0.0.1:8000/api/v1/mcp`

## Keep the Server Running

For Claude Desktop to work, the FastAPI server must continue running. Consider:

1. **Development**: Keep terminal window open
2. **Production**: Use process manager:
   ```bash
   # Using Uvicorn directly
   python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 4
   
   # Or use a process manager like PM2
   pm2 start "python -m uvicorn app.main:app --host 127.0.0.1 --port 8000"
   ```

3. **Docker**: See Dockerfile in project root
