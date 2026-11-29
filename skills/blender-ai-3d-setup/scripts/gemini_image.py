"""
Google AI Studio (Gemini) で画像生成 — Python 標準ライブラリのみで動作する軽量クライアント。

使い方:
    python3 gemini_image.py <output.png> "<英語のプロンプト>"

認証情報は ~/.config/google-ai/.env から読み込む:
    GOOGLE_AI_API_KEY=AIzaSy...

API キー取得: https://aistudio.google.com/apikey
公式ドキュメント: https://ai.google.dev/gemini-api/docs/image-generation
"""

from __future__ import annotations

import base64
import json
import sys
import urllib.request
from pathlib import Path


ENV_PATH = Path.home() / ".config" / "google-ai" / ".env"


def load_api_key() -> str:
    if not ENV_PATH.exists():
        raise FileNotFoundError(
            f"{ENV_PATH} が見つかりません。\n"
            "https://aistudio.google.com/apikey で API キーを発行し、\n"
            "~/.config/google-ai/.env に GOOGLE_AI_API_KEY=... の形で書き込んでください。"
        )
    for line in ENV_PATH.read_text().splitlines():
        line = line.strip()
        if line.startswith("GOOGLE_AI_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise RuntimeError("GOOGLE_AI_API_KEY が ~/.config/google-ai/.env に見つかりません")


def generate_image(prompt: str, out_path: str | Path, *, model: str = "gemini-2.5-flash-image") -> Path:
    """Gemini 2.5 Flash Image (Nano Banana) で画像生成。出力パスに PNG を保存。"""
    api_key = load_api_key()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE"]},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode(),
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        body = json.loads(resp.read())

    parts = body.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    for p in parts:
        inline = p.get("inlineData") or p.get("inline_data")
        if inline and inline.get("data"):
            out = Path(out_path)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(base64.b64decode(inline["data"]))
            return out
    raise RuntimeError(f"画像データが返りませんでした。応答先頭: {json.dumps(body)[:500]}")


def main() -> None:
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    saved = generate_image(sys.argv[2], sys.argv[1])
    print(f"saved: {saved}  ({saved.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
