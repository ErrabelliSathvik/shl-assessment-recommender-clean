import requests
import json

url = "https://tcp-us-prod-rnd.shl.com/voiceRater/shl-ai-hiring/shl_product_catalog.json"

text = requests.get(url).text

# Repair unescaped newlines that occur INSIDE quoted strings
fixed = []
inside_string = False
escape = False

for ch in text:
    if ch == '"' and not escape:
        inside_string = not inside_string
        fixed.append(ch)
    elif ch == '\n' and inside_string:
        fixed.append(" ")
    elif ch == '\r' and inside_string:
        fixed.append(" ")
    else:
        fixed.append(ch)

    if ch == "\\" and not escape:
        escape = True
    else:
        escape = False

fixed_text = "".join(fixed)

data = json.loads(fixed_text)

print("Total assessments:", len(data))

with open("catalog.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("catalog.json created successfully!")