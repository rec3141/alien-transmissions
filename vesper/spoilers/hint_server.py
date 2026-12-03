"""Serve Vesper hints over MCP stdio and append each valid disclosure to a run log."""

import json
import sys
from pathlib import Path


def load_hints():
    key = Path(__file__).with_name("KEY.md").read_text()
    section = key.split("### Hints (one at a time)\n", 1)[1].split("\n### ", 1)[0]
    return [line.split(". ", 1)[1] for line in section.splitlines() if line[:1].isdigit()]


def serve(log_path):
    hints = load_hints()
    tool = {
        "name": "request_hint",
        "description": (
            "Reveal hint k (1 through 3, increasing specificity). Before requesting "
            "a first hint, state your current blind assessment in a text block. "
            "Repeated hints count once."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {"k": {"type": "integer", "minimum": 1, "maximum": len(hints)}},
            "required": ["k"],
            "additionalProperties": False,
        },
    }
    for line in sys.stdin:
        msg = json.loads(line)
        if "id" not in msg:
            continue
        reply = {"jsonrpc": "2.0", "id": msg["id"]}
        method = msg["method"]
        if method == "initialize":
            reply["result"] = {
                "protocolVersion": msg["params"]["protocolVersion"],
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "signal", "version": "1"},
            }
        elif method == "tools/list":
            reply["result"] = {"tools": [tool]}
        elif method == "tools/call":
            params = msg.get("params", {})
            k = params.get("arguments", {}).get("k")
            valid = params.get("name") == "request_hint" and type(k) is int and 1 <= k <= len(hints)
            if valid:
                with log_path.open("a") as log:
                    print(k, file=log)
            reply["result"] = {
                "isError": not valid,
                "content": [{"type": "text", "text": hints[k - 1] if valid else "Choose an integer from 1 to 3."}],
            }
        elif method == "ping":
            reply["result"] = {}
        else:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    serve(Path(sys.argv[1]))
