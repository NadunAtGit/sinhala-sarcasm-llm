import os, json, time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(base_url=os.environ["LLM_BASE_URL"], api_key=os.environ["LLM_API_KEY"])
MODEL = os.environ["LLM_MODEL"]
print("URL  :", os.environ["LLM_BASE_URL"])
print("MODEL:", MODEL)
print("KEY  :", os.environ["LLM_API_KEY"][:4] + "…")

def call(msg, json_mode=False):
    t = time.time()
    r = client.chat.completions.create(
        model=MODEL, temperature=0, max_tokens=150,
        messages=[{"role": "user", "content": msg}],
        **({"response_format": {"type": "json_object"}} if json_mode else {}))
    return r, round(time.time() - t, 2)

# 1. Key + funds + model name
r, s = call("Reply with exactly: OK")
print("\n[1] basic:", r.choices[0].message.content, "| served model:", r.model, "|", s, "s")

# 2. JSON output (your pipeline depends on this)
r, s = call('Return JSON only: {"is_sarcastic": true, "intended_sentiment": "negative"}', json_mode=True)
print("[2] json :", json.loads(r.choices[0].message.content))

# 3. Sinhala + Singlish input (checks encoding and the tokens Sinhala uses)
r, s = call('Classify the sentiment of this comment as negative, neutral or positive. '
            'Return JSON {"sentiment": "..."}.\nComment: "ලොකු වැඩක් කළා 👏 ela machan supiri"', json_mode=True)
print("[3] sinhala:", r.choices[0].message.content)
print("    tokens in/out:", r.usage.prompt_tokens, "/", r.usage.completion_tokens)

# 4. Cost of these test calls at $0.10 / $0.32 per million tokens
print("[4] approx cost of this check: < $0.001")