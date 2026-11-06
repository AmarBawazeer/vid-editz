"""Call a Lumen MCP tool from the command line: lumen_call.py <tool> [json | @file.json] [--out image.png]
Token comes from %APPDATA%\\Lumen\\lumen-mcp.json and is never printed. Image results are saved to --out.
Long calls answering {"status":"running","call_id":...} are collected with get_tool_result."""
import base64, json, os, sys, time, urllib.request

URL = "http://127.0.0.1:47910/mcp"
TOKEN = json.load(open(os.path.expandvars(r"%APPDATA%\Lumen\lumen-mcp.json"), encoding="utf-8"))["token"]


def rpc(method, params, id=1):
    body = json.dumps({"jsonrpc": "2.0", "id": id, "method": method, "params": params}).encode()
    req = urllib.request.Request(URL, body, {"Authorization": "Bearer " + TOKEN, "Content-Type": "application/json",
                                             "Accept": "application/json, text/event-stream"})
    with urllib.request.urlopen(req, timeout=3600) as r:
        raw = r.read().decode("utf-8")
    if raw.lstrip().startswith("{"):
        return json.loads(raw)
    msgs = [json.loads(l[5:]) for l in raw.splitlines() if l.startswith("data:") and l[5:].strip()]
    return next(m for m in reversed(msgs) if m.get("id") == id)


def call(tool, args):
    res = rpc("tools/call", {"name": tool, "arguments": args})
    if "error" in res:
        sys.exit(json.dumps(res["error"], ensure_ascii=False))
    return res["result"]


def main():
    argv = sys.argv[1:]
    out = None
    if "--out" in argv:
        i = argv.index("--out"); out = argv[i + 1]; del argv[i:i + 2]
    tool = argv[0]
    raw = argv[1] if len(argv) > 1 else "{}"
    args = json.load(open(raw[1:], encoding="utf-8")) if raw.startswith("@") else json.loads(raw)
    rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "lumen_call", "version": "1"}})
    result = call(tool, args)
    while True:
        text = next((c["text"] for c in result.get("content", []) if c.get("type") == "text"), "")
        try:
            state = json.loads(text)
        except ValueError:
            break
        if not (isinstance(state, dict) and state.get("status") == "running" and state.get("call_id")):
            break
        time.sleep(5)
        result = call("get_tool_result", {"call_id": state["call_id"]})
    for c in result.get("content", []):
        if c.get("type") == "text":
            sys.stdout.buffer.write((c["text"] + "\n").encode("utf-8"))
        elif c.get("type") == "image" and out:
            open(out, "wb").write(base64.b64decode(c["data"]))
            print("image saved:", out)
    if result.get("isError"):
        sys.exit(1)


if __name__ == "__main__":
    main()
