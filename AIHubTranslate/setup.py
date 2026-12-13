import getpass
import json
import os
import tempfile
from main import CONFIG, endpoint

url = input("AI HUB Base URL (https://…/v1): ").strip()
endpoint(url)
model = input("Model: ").strip()
token = getpass.getpass("AI HUB Token: ").strip()
if not model or not token:
    raise SystemExit("模型和 Token 不能为空")
CONFIG.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
with tempfile.NamedTemporaryFile(mode="w", dir=CONFIG.parent, delete=False) as f:
    json.dump(dict(AI_HUB_BASE_URL=url, AI_HUB_MODEL=model, AI_HUB_TOKEN=token), f)
os.replace(f.name, CONFIG)
print("已保存至", CONFIG)
