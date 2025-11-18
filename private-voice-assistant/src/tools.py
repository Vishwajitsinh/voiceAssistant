# tools.py
import json
def add_event(title: str, date: str) -> dict:
    # placeholder — integrate with your calendar later
    return {"status":"ok","title": title, "date": date}

TOOLS = {
    "add_event": add_event
}

def run_tool(call_json: str) -> str:
    data = json.loads(call_json)
    name = data["tool"]
    args = data.get("args", {})
    if name in TOOLS:
        result = TOOLS[name](**args)
        return json.dumps(result)
    else:
        return json.dumps({"error":"unknown_tool"})
