"""更新脚本骨架：接入 RSS/API 后，将审核通过的内容写入 content.json。"""
from pathlib import Path
import json

ROOT = Path(__file__).parent
data = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
print(f"当前站点：{data['site']}，来源数：{len(data['sources'])}")
print("下一步：接入你选择的 RSS/API、去重、中文重写和人工审核队列。")
