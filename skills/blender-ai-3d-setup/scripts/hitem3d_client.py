"""
Hitem3D API client — Python 標準ライブラリのみで動作する軽量クライアント。

使い方:
    # 認証テスト
    python3 hitem3d_client.py --test-auth

    # 画像 → 3Dモデル生成 → ダウンロード
    python3 hitem3d_client.py <output.glb> <image1.png> [image2.png ...]

認証情報は ~/.config/hitem3d/.env から読み込む:
    HITEM3D_CLIENT_ID=ak_xxxxxxxx
    HITEM3D_CLIENT_SECRET=sk_xxxxxxxx
    HITEM3D_BASE_URL=https://api.hitem3d.ai  # 任意（省略可）

公式ドキュメント: https://docs.hitem3d.ai/en/api/
"""

from __future__ import annotations

import base64
import json
import mimetypes
import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


ENV_PATH = Path.home() / ".config" / "hitem3d" / ".env"


def load_env() -> dict[str, str]:
    env: dict[str, str] = {}
    if not ENV_PATH.exists():
        raise FileNotFoundError(
            f"{ENV_PATH} が見つかりません。\n"
            "Skill の手順に従って ~/.config/hitem3d/.env を作成し、"
            "Hitem3D ダッシュボードで取得した API キーを書き込んでください。\n"
            "ダッシュボード: https://platform.hitem3d.ai/console/apiKey"
        )
    for line in ENV_PATH.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


class Hitem3DError(RuntimeError):
    pass


class Hitem3DClient:
    """Hitem3D 公式 API の最小ラッパー（標準ライブラリのみ）。"""

    def __init__(self, client_id: str, client_secret: str, base_url: str = "https://api.hitem3d.ai"):
        self.client_id = client_id
        self.client_secret = client_secret
        self.base_url = base_url.rstrip("/")
        self.access_token: str | None = None

    def _basic_header(self) -> str:
        creds = f"{self.client_id}:{self.client_secret}".encode()
        return "Basic " + base64.b64encode(creds).decode()

    def get_token(self) -> str:
        """Basic auth で accessToken を取得（24時間有効）。"""
        url = f"{self.base_url}/open-api/v1/auth/token"
        req = urllib.request.Request(
            url,
            data=b"{}",
            method="POST",
            headers={
                "Authorization": self._basic_header(),
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read())
        if body.get("code") != 200:
            raise Hitem3DError(f"auth failed: {body}")
        self.access_token = body["data"]["accessToken"]
        return self.access_token

    def _bearer_header(self) -> str:
        if not self.access_token:
            self.get_token()
        return f"Bearer {self.access_token}"

    def submit_task(
        self,
        image_paths: list[str | Path],
        *,
        request_type: int = 3,  # 1=geometry only / 2=texture / 3=both
        model: str = "hitem3dv2.1",
        resolution: str = "1536fast",
        face: int = 200_000,
        output_format: int = 2,  # 1=OBJ / 2=GLB / 3=STL / 4=FBX / 5=USDZ
        pbr: int = 1,
    ) -> str:
        """画像をアップロードして 3D 生成タスクを作成し、task_id を返す。"""
        url = f"{self.base_url}/open-api/v1/submit-task"

        boundary = "----HitemBoundary" + base64.urlsafe_b64encode(os.urandom(9)).decode().strip("=")
        eol = b"\r\n"
        body = bytearray()

        def add_field(name: str, value: Any) -> None:
            body.extend(f"--{boundary}".encode() + eol)
            body.extend(f'Content-Disposition: form-data; name="{name}"'.encode() + eol + eol)
            body.extend(str(value).encode() + eol)

        def add_file(field: str, path: Path) -> None:
            mime, _ = mimetypes.guess_type(path.name)
            mime = mime or "image/jpeg"
            body.extend(f"--{boundary}".encode() + eol)
            body.extend(
                f'Content-Disposition: form-data; name="{field}"; filename="{path.name}"'.encode() + eol
            )
            body.extend(f"Content-Type: {mime}".encode() + eol + eol)
            body.extend(path.read_bytes())
            body.extend(eol)

        add_field("request_type", request_type)
        add_field("model", model)
        add_field("resolution", resolution)
        add_field("face", face)
        add_field("format", output_format)
        add_field("pbr", pbr)

        paths = [Path(p) for p in image_paths]
        if len(paths) == 1:
            add_file("images", paths[0])
        else:
            if len(paths) > 4:
                raise ValueError("multi_images は最大4枚まで")
            for p in paths:
                add_file("multi_images", p)

        body.extend(f"--{boundary}--".encode() + eol)

        req = urllib.request.Request(
            url,
            data=bytes(body),
            method="POST",
            headers={
                "Authorization": self._bearer_header(),
                "Content-Type": f"multipart/form-data; boundary={boundary}",
            },
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            res = json.loads(resp.read())
        if res.get("code") != 200:
            raise Hitem3DError(f"submit failed: {res}")
        return res["data"]["task_id"]

    def query_task(self, task_id: str) -> dict:
        """タスクの状態を取得（state: created/queueing/processing/success/failed）。"""
        url = f"{self.base_url}/open-api/v1/query-task?" + urllib.parse.urlencode({"task_id": task_id})
        req = urllib.request.Request(
            url,
            headers={"Authorization": self._bearer_header(), "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read())

    def wait_for(self, task_id: str, *, poll_sec: int = 8, timeout_sec: int = 1800) -> dict:
        """タスクが success になるまでポーリング。"""
        deadline = time.time() + timeout_sec
        last_state = ""
        while time.time() < deadline:
            res = self.query_task(task_id)
            data = res.get("data") or {}
            state = data.get("state", "unknown")
            if state != last_state:
                print(f"[hitem3d] task {task_id}: {state}", flush=True)
                last_state = state
            if state == "success":
                return data
            if state == "failed":
                raise Hitem3DError(f"task failed: {res}")
            time.sleep(poll_sec)
        raise TimeoutError(f"timeout waiting for {task_id}")

    @staticmethod
    def download(url: str, dest: str | Path) -> Path:
        dest = Path(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=300) as resp, open(dest, "wb") as f:
            while chunk := resp.read(1 << 20):
                f.write(chunk)
        return dest


def from_env() -> Hitem3DClient:
    env = load_env()
    cid = env.get("HITEM3D_CLIENT_ID")
    sec = env.get("HITEM3D_CLIENT_SECRET")
    if not cid or not sec:
        raise Hitem3DError(
            f"HITEM3D_CLIENT_ID / HITEM3D_CLIENT_SECRET が {ENV_PATH} に未設定です。\n"
            "ダッシュボード https://platform.hitem3d.ai/console/apiKey でキーを発行して .env に書き込んでください。"
        )
    return Hitem3DClient(cid, sec, env.get("HITEM3D_BASE_URL", "https://api.hitem3d.ai"))


def main() -> None:
    args = sys.argv[1:]

    if not args:
        print(__doc__)
        sys.exit(2)

    if args[0] == "--test-auth":
        c = from_env()
        token = c.get_token()
        print(f"OK: accessToken length={len(token)}")
        print(f"preview: {token[:30]}...")
        return

    if len(args) < 2:
        print("usage: hitem3d_client.py <output.glb> <image1> [image2 ...]", file=sys.stderr)
        sys.exit(2)

    out = Path(args[0])
    imgs = args[1:]
    c = from_env()
    c.get_token()
    print(f"[hitem3d] submitting {len(imgs)} image(s) ...")
    tid = c.submit_task(imgs)
    print(f"[hitem3d] task_id = {tid}")
    data = c.wait_for(tid)
    asset_url = data.get("url")
    if not asset_url:
        raise SystemExit(f"no url in result: {data}")
    print(f"[hitem3d] downloading {asset_url}")
    saved = c.download(asset_url, out)
    print(f"[hitem3d] saved: {saved}")


if __name__ == "__main__":
    main()
