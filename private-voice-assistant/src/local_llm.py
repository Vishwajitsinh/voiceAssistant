# local_llm.py
import sys, json
# Minimal wrapper for mlc-llm; article uses MLCEngine
try:
    from mlc_llm import MLCEngine
except Exception as e:
    print("MLC LLM import failed:", e)
    sys.exit(1)

engine = MLCEngine(model="Llama-3-8B-Instruct-q4f16_1")  # change model name per your download

def ask(prompt: str) -> str:
    resp = engine.chat([{"role":"user","content": prompt}])
    # engine.chat return shapes differ — handle generically:
    if isinstance(resp, dict):
        return resp.get("message", json.dumps(resp))
    return str(resp)

if __name__ == "__main__":
    prompt = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Hello"
    print(ask(prompt))
