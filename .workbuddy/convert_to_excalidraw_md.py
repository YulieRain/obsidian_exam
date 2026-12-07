import json
import random
import time

VAULT = r"C:\Users\yangl\Desktop\Materials资料\obsidian_exam\20-Areas\A-政治\毛概"
SRC = VAULT + r"\重点会议时间线.excalidraw"
OUT = VAULT + r"\重点会议时间线.excalidraw.md"

with open(SRC, encoding="utf-8") as f:
    data = json.load(f)

nonce = lambda: random.randint(1, 2 ** 31 - 1)
TS = int(time.time() * 1000)

elements = []
for e in data["elements"]:
    e.setdefault("index", None)
    e.setdefault("versionNonce", nonce())
    e.setdefault("updated", TS)
    e.setdefault("created", TS)
    e.setdefault("baseFontSize", None)
    e.setdefault("hasTextLink", False)
    e.setdefault("rawText", "")
    e.setdefault("labelPosition", None)
    elements.append(e)

scene = {
    "type": "excalidraw",
    "version": 2,
    "source": data.get("source", "https://github.com/zsviczian/obsidian-excalidraw-plugin"),
    "elements": elements,
    "appState": data["appState"],
    "files": {},
}

raw_json = json.dumps(scene, ensure_ascii=False, indent=2)

text_elements = [e for e in elements if e["type"] == "text" and e.get("text")]
blocks = []
for e in text_elements:
    txt = e["text"].replace("\n", " ")
    blocks.append(f"{txt}\n^{e['id']}")

md = f"""---
excalidraw-plugin: parsed
tags: [excalidraw]
---

==⚠ Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠==

# Excalidraw Data

## Text Elements

{chr(10).join(blocks)}

%%

## Drawing

```json
{raw_json}
```

%%
"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(md)

print("wrote", OUT)
print("text elements:", len(text_elements), "json chars:", len(raw_json))
