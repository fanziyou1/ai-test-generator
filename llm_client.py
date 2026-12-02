"""从环境变量创建 DeepSeek 客户端，避免把密钥写进仓库。"""
from __future__ import annotations

import os

from openai import OpenAI

BASE_URL = "https://api.deepseek.com"


def get_client() -> OpenAI:
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "未设置 DEEPSEEK_API_KEY。\n"
            "Windows (PowerShell):  $env:DEEPSEEK_API_KEY=\"sk-...\"\n"
            "Windows (cmd):         set DEEPSEEK_API_KEY=sk-...\n"
            "macOS / Linux:         export DEEPSEEK_API_KEY=sk-..."
        )
    return OpenAI(api_key=api_key, base_url=BASE_URL)


client = get_client()
