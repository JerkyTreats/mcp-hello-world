# MCP Hello World

This is a simple Hello World MCP server that works in LM Studio. 

Consider an mcp.json definition of: 

```json
    "hello-world": {
      "command": "/path/to/.local/bin/uv",
      "args": [
        "--project",
        "/path/to/mcp-hello-world",
        "run",
        "main.py"
      ],
      "cwd": "/path/to/mcp-hello-world"
    }
```

This will have the tool show up in LM Studio "Program Integration" and can be used in chat:

<img width="1217" height="539" alt="screenshot-2025-12-07_10-47-56" src="https://github.com/user-attachments/assets/99f4a8b7-0af3-4ca2-8e73-1aeb52e07f2f" />

## Install 

To install using `uv`:

1.  **Install uv** (if you haven't already):
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```

2.  **Install dependencies**:
    ```bash
    uv sync
    ```

This will create a virtual environment and install the required packages (specifically `mcp`).

## Usage

You can run the server directly to test:

```bash
uv run main.py
```

