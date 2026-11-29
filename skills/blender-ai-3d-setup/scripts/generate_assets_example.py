"""
複数アセットを並列生成するサンプル — 教室シーン用 5 アセット。

使い方:
    # デフォルト（教室サンプル）で5アセット生成
    python3 generate_assets_example.py

    # JSON で自分のアセットリストを渡す
    python3 generate_assets_example.py my_assets.json
    # JSON 例は templates/prompts/classroom_assets.json を参照

出力:
    ./inputs/<name>.png   ← Gemini が生成した参照画像
    ./outputs/<name>.glb  ← Hitem3D が返した 3D モデル
"""

from __future__ import annotations

import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hitem3d_client import from_env  # noqa: E402
from gemini_image import generate_image  # noqa: E402


SCRIPT_DIR = Path(__file__).parent
DEFAULT_PROMPTS_PATH = SCRIPT_DIR.parent / "templates" / "prompts" / "classroom_assets.json"

# 出力先（カレントディレクトリ配下）。CWD が ~/hitem3d-blender なら ./inputs ./outputs に出る
INPUTS = Path.cwd() / "inputs"
OUTPUTS = Path.cwd() / "outputs"


def gen_image_step(asset: dict) -> None:
    img_path = INPUTS / f"{asset['name']}.png"
    print(f"[gemini] {asset['name']} -> {img_path}", flush=True)
    generate_image(asset["prompt"], img_path)
    asset["image_path"] = img_path


def submit_step(client, asset: dict) -> None:
    print(
        f"[hitem3d] submit {asset['name']} "
        f"({asset.get('model', 'hitem3dv2.1')}/{asset.get('resolution', '1536fast')})",
        flush=True,
    )
    task_id = client.submit_task(
        [asset["image_path"]],
        model=asset.get("model", "hitem3dv2.1"),
        resolution=asset.get("resolution", "1536fast"),
    )
    asset["task_id"] = task_id
    print(f"[hitem3d]   {asset['name']} task_id={task_id}", flush=True)


def load_assets(path: Path) -> list[dict]:
    if not path.exists():
        raise FileNotFoundError(f"プロンプトJSONが見つかりません: {path}")
    return json.loads(path.read_text())


def main() -> None:
    INPUTS.mkdir(parents=True, exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)

    prompts_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PROMPTS_PATH
    assets = load_assets(prompts_path)

    # 1. 画像並列生成
    with ThreadPoolExecutor(max_workers=min(5, len(assets))) as ex:
        list(ex.map(gen_image_step, assets))

    # 2. Hitem3D 認証
    client = from_env()
    client.get_token()

    # 3. submit_task 並列
    with ThreadPoolExecutor(max_workers=min(5, len(assets))) as ex:
        for asset in assets:
            ex.submit(submit_step, client, asset)

    pending = [a for a in assets if a.get("task_id")]
    if not pending:
        raise SystemExit("全タスク submit 失敗")

    # 4. ポーリング
    done: dict[str, dict] = {}
    deadline = time.time() + 3600
    while pending and time.time() < deadline:
        for asset in list(pending):
            try:
                res = client.query_task(asset["task_id"])
                data = res.get("data") or {}
                state = data.get("state", "unknown")
                if asset.get("_last_state") != state:
                    print(f"[poll] {asset['name']}: {state}", flush=True)
                    asset["_last_state"] = state
                if state == "success":
                    done[asset["name"]] = data
                    pending.remove(asset)
                elif state == "failed":
                    print(f"[poll] {asset['name']} FAILED: {res}", flush=True)
                    pending.remove(asset)
            except Exception as e:
                print(f"[poll] {asset['name']} err: {e}", flush=True)
        if pending:
            time.sleep(8)

    # 5. ダウンロード
    for name, data in done.items():
        url = data.get("url")
        if not url:
            print(f"[dl] {name}: no url")
            continue
        dest = OUTPUTS / f"{name}.glb"
        print(f"[dl] {name} -> {dest}", flush=True)
        client.download(url, dest)

    print("=" * 40)
    for asset in assets:
        out = OUTPUTS / f"{asset['name']}.glb"
        ok = "OK" if out.exists() else "MISS"
        print(f"  [{ok}] {asset['name']}")


if __name__ == "__main__":
    main()
