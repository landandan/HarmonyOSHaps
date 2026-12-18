"""脚本共享的中文简介读取与查询。"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESCRIPTIONS_ZH_FILE = ROOT / "data" / "descriptions_zh.json"


def load_chinese_descriptions():
    """读取人工中文简介；配置错误时明确报错，避免静默回退为英文简介。"""
    if not DESCRIPTIONS_ZH_FILE.exists():
        return {}
    with DESCRIPTIONS_ZH_FILE.open(encoding="utf-8") as fh:
        config = json.load(fh)
    if not isinstance(config, dict):
        raise ValueError("data/descriptions_zh.json 必须是仓库全名到中文简介的 JSON 对象")
    descriptions = {}
    for name, description in config.items():
        if not re.fullmatch(r"[^/\s]+/[^/\s]+", name):
            raise ValueError(f"无效仓库全名：{name!r}，应为 owner/repo")
        if not isinstance(description, str) or not description.strip():
            raise ValueError(f"{name} 的中文简介必须是非空字符串")
        key = name.casefold()
        if key in descriptions:
            raise ValueError(f"重复的仓库中文简介配置：{name}")
        descriptions[key] = description.strip().replace("\r", " ").replace("\n", " ")
    return descriptions


def get_description(project, zh_descriptions=None):
    """返回项目中文简介：人工覆盖优先，其次数据中已有的 description_zh。"""
    full_name = project.get("full_name") or ""
    name = full_name.casefold()
    manual = None
    if zh_descriptions is not None:
        manual = zh_descriptions.get(name) or zh_descriptions.get(full_name)
    if manual and str(manual).strip():
        return str(manual).strip()
    for field in ("description_zh", "description"):
        text = str(project.get(field) or "").strip()
        if text and re.search(r"[\u3400-\u9fff]", text):
            return text.replace("\r", " ").replace("\n", " ")
    return ""
