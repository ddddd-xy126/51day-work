"""抓取 wdpapidoc.51aes.com 各 API 最新版本文档，输出为 Markdown。"""
import json
import os
import re
import time
import urllib.request

from markdownify import markdownify

BASE = "https://wdpapidoc.51aes.com/api/backend"
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "官方文档")


def request(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, headers={"Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if payload.get("code") != 200:
                raise RuntimeError(payload)
            return payload["data"]
        except Exception:
            if attempt == 2:
                raise
            time.sleep(1)


def version_key(v):
    return tuple(int(x) for x in re.findall(r"\d+", v["version"])) or (-1,)


def item_to_md(item):
    ctype, content = item.get("contentType"), item.get("content") or ""
    if ctype == 1:
        return f"#### {content.strip()}"
    if ctype == 5:
        try:
            code = json.loads(content).get("code", "")
        except json.JSONDecodeError:
            code = content
        return f"```javascript\n{code.rstrip()}\n```"
    md = markdownify(content, heading_style="ATX", bullets="-").strip()
    return re.sub(r"\n{3,}", "\n\n", md)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    summary = []
    for api in request("/web/type/list"):
        latest = max(api["versionList"], key=version_key)
        tree = request("/web/api/category", {"lang": "cn", "typeId": api["id"], "versionId": latest["id"]})
        lines = [
            f"# {api['name']} {latest['version']}",
            "",
            f"> 来源：https://wdpapidoc.51aes.com/apifunc/wdpapi （typeId={api['id']}, versionId={latest['id']}），抓取于 {time.strftime('%Y-%m-%d')}",
            "",
        ]
        topics = 0
        for cat in tree:
            lines += [f"## {cat['name']}", ""]
            for child in cat.get("children") or []:
                info = request(f"/web/api/info?id={child['id']}")
                lines += [f"### {child['name']}（id: {child['id']}）", ""]
                for item in sorted(info.get("itemList") or [], key=lambda x: x.get("sort", 0)):
                    block = item_to_md(item)
                    if block:
                        lines += [block, ""]
                topics += 1
        name = f"{api['name'].replace(' ', '_')}_{latest['version']}.md"
        with open(os.path.join(OUT_DIR, name), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        summary.append(f"{api['name']} {latest['version']}: {len(tree)} 个分类, {topics} 个条目 -> {name}")
        print(summary[-1], flush=True)


if __name__ == "__main__":
    main()
