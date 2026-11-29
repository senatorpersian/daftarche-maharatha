---
name: blender-ai-3d-setup
description: Beginner-friendly guided setup for the AI-powered 3D classroom workflow — connects Claude Desktop to Blender via the official MCP connector, then wires up Hitem3D (image-to-3D) and Google AI Studio (Gemini image generation) so the user can generate photorealistic 3D meshes from natural-language prompts and import them into Blender. Trigger when the user wants to "set up Blender with AI", "connect Blender and Claude", "use Hitem3D", "generate 3D models from images", "AIで3Dモデルを作りたい", "BlenderとClaudeをつなぎたい", or follows along with the companion YouTube tutorial.
---

# Blender × AI 3D セットアップガイド

## このSkillの目的

非エンジニアの方が、以下の3つを順番にセットアップして「画像から高品質な3Dモデルを生成して Blender に取り込む」ことができるようにします。

1. **Blender MCP 接続** — Claude Desktop から Blender を直接操作できるようにする
2. **Hitem3D API** — 画像を入力すると 3D モデル（.glb）を返してくれるサービス
3. **Google AI Studio API** — テキストから参照画像を生成する Gemini

最終的に「Claudeに『教室の机を作って』と言うと、Geminiが参照画像を作り、Hitem3Dが3D化し、Blenderに自動配置される」状態を目指します。

---

## 大切なルール（Claudeへ）

### 🚨 絶対に守ること

1. **ユーザーが入力したAPIキー（client_id, client_secret, access_key, secret_key, GOOGLE_AI_API_KEY など）を、このSkillディレクトリ内のファイル（SKILL.md、scripts/、templates/、docs/）に書き込まない**。受け取ったキーは必ず `~/.config/hitem3d/.env` または `~/.config/google-ai/.env`（ユーザーのホーム配下の保護済みディレクトリ）にのみ保存する。
2. キーを保存したファイルのパーミッションは必ず `chmod 600` にする。
3. `.env` ファイルを `git add` したりリポジトリに含めたりしない。
4. ユーザーが「キーを共有する」と言わない限り、こちらから求めない。`.env` を編集してもらうのが基本。
5. もしユーザーがチャットでキーを貼った場合は、保存後に「**このキーは漏洩したのと同じです。ローテーション（再発行）を強く推奨します**」と必ず警告する。

### 進め方の基本

- **対象は非エンジニア**。専門用語は最小限、毎ステップ「次に何をするか」を明確に。
- 必ず日本語で、優しく丁寧に説明する。
- 各ステップで「画面でどう見えるはずか」「成功・失敗をどう確認するか」を伝える。
- ユーザーが詰まったら、無理に進めず原因を一緒に探る。
- APIには **料金が発生する** ものがある。各サービスの料金体系・無料枠は最初に必ず伝える。

---

## フェーズ概要

| フェーズ | 内容 | 所要時間（目安） |
|---|---|---|
| 0 | 前提環境の確認 | 1分 |
| 1 | Blender ↔ Claude Desktop 接続 | 5分 |
| 2 | Hitem3D API キー取得 + 保存 | 10分 |
| 3 | Google AI Studio API キー取得 + 保存 | 5分 |
| 4 | 動作確認（机+椅子1セットを生成してみる） | 5〜10分 |
| 5 | 使い方の説明 + サンプル | 任意 |

---

## フェーズ 0 — 前提環境の確認

### Claudeが確認すること

以下を Bash で並列に確認する：

```bash
ls /Applications/ | grep -iE "blender|claude"
defaults read /Applications/Blender.app/Contents/Info.plist CFBundleShortVersionString 2>/dev/null
defaults read /Applications/Claude.app/Contents/Info.plist CFBundleShortVersionString 2>/dev/null
which python3
```

### ユーザーへの案内テンプレート

- **Claude Desktop** がない場合: [https://claude.com/download](https://claude.com/download) からダウンロード
- **Blender** がない場合: [https://www.blender.org/download/](https://www.blender.org/download/) から最新版（Blender 4.5 LTS 以上推奨、3.0 以上必須）
- Claude **Pro / Max プラン** が必要（Connectors機能を使うため）。プラン未契約なら [https://claude.com/pricing](https://claude.com/pricing) を案内
- **Python 3** は macOS / Windows ともに通常入っている。なければ [https://www.python.org/downloads/](https://www.python.org/downloads/)

### Windows ユーザーへの注意

このSkillは macOS を想定して書かれていますが、Windowsでも基本フローは同じです。Windows の場合は以下を読み替える:
- `~/.config/` → `%USERPROFILE%\.config\`
- `chmod 600` → ファイルのプロパティで「セキュリティ」タブから自分以外のアクセスを削除
- Hiragino Sans フォント → MS Gothic / Yu Gothic / Meiryo

---

## フェーズ 1 — Blender ↔ Claude Desktop 接続

### 概要

Blender 公式が提供する **MCP Server アドオン** を Blender にインストールし、Claude Desktop の **Connectors** からそれに接続します。

### Claudeが案内する手順

1. **ブラウザで公式ページを開く**: [https://www.blender.org/lab/mcp-server/](https://www.blender.org/lab/mcp-server/)
   - macOS: Claude が `open "https://www.blender.org/lab/mcp-server/"` で開ける
2. **Blender を起動しておく**
3. ページにある **「Install in Blender」ボタン**（青色のドラッグ可能リンク）を **Blender ウィンドウの中にドラッグ&ドロップ**
4. **2回ドラッグ&ドロップする**:
   - **1回目** → 「Blender Lab リポジトリ」が登録される（リポジトリ追加ダイアログが出るので「Enable Repository」を押す）
   - **2回目** → MCP アドオン本体がインストールされる
5. Blender の 3Dビューポートで **`N` キー** を押すとサイドバーが開く → **「BlenderMCP」タブ** が新しく現れていれば成功
6. **Claude Desktop** を起動 → **Settings → Connectors → Browse** → 「Blender」を検索 → **Enable**
7. macOS の許可ダイアログ（「Claude が Blender に接続することを許可しますか」）が出たら **許可**
8. Blender の BlenderMCP パネルに「**Connected**」と表示されれば完成

### Claudeが成功を確認する方法

```bash
# Blender MCP サーバが起動しているか（localhost:9876）
lsof -nP -iTCP:9876 -sTCP:LISTEN

# Claude Desktop の Blender コネクタが有効か
cat ~/Library/Application\ Support/Claude/Claude\ Extensions\ Settings/ant.dir.gh.blender.blender-mcp.json 2>/dev/null
# → {"isEnabled": true} なら成功
```

### つまずきやすいポイント

- **ドラッグ&ドロップでブラウザの別タブが開いてしまう** → ブラウザのウィンドウを Blender の隣に並べて、リンクの上で長押し→Blender へ移動
- **Blender が「リポジトリ追加」ダイアログを出さない** → 1回目のドラッグでアドオンインストールダイアログが出てしまった場合は、まずキャンセル。Blender の **Edit → Preferences → Get Extensions → Repositories** から「Blender Lab」が登録されているか確認
- **Connectors に Blender が出ない** → Claude Desktop を再起動。それでも出ない場合は最新版にアップデート
- **Connected にならない** → Blender 側で BlenderMCP パネルに表示されるエラーを見る。ファイアウォール / Little Snitch / セキュリティソフトで `localhost:9876` がブロックされていないか確認

---

## フェーズ 2 — Hitem3D API キー取得 + 保存

### 概要

**Hitem3D** は画像を入力すると 3D モデル（.glb / .obj / .fbx など）を返してくれる商用サービスです。**先にクレジット（リソースパッケージ）を購入する必要があります**。

### Claudeが伝えるべき料金注意

- 1モデル生成あたり数十〜数百円相当のクレジット消費（解像度・モデルにより変動）
- 最初は **小さなパッケージ** から試すことを強く推奨
- 詳細料金: [https://www.hitem3d.ai/](https://www.hitem3d.ai/) のPricingページを確認するよう案内

### ユーザー手順の案内

1. **登録**: [https://platform.hitem3d.ai/](https://platform.hitem3d.ai/) でアカウント作成（メール認証）
2. **リソースパッケージ購入**: ログイン後ダッシュボードから、まずは最小プランを購入
3. **API キー作成**: [https://platform.hitem3d.ai/console/apiKey](https://platform.hitem3d.ai/console/apiKey) に移動 → 「Create API Key」をクリック
4. 表示された **Access Key**（`ak_` で始まる）と **Secret Key**（`sk_` で始まる）を**画面を閉じる前に必ずメモ**（一度しか表示されない）

### キーの保存（Claude が代行する作業）

ユーザーがキーを取得したら、Claude が以下を実行する：

1. ディレクトリ作成: `mkdir -p ~/.config/hitem3d && chmod 700 ~/.config/hitem3d`
2. `~/.config/hitem3d/.env` を `templates/hitem3d.env.template` の内容で作成
3. ユーザーから受け取った Access Key / Secret Key を `.env` に書き込む
4. `chmod 600 ~/.config/hitem3d/.env`
5. 認証テスト: `python3 ~/.claude/skills/blender-ai-3d-setup/scripts/hitem3d_client.py --test-auth`
   - accessToken が取得できれば成功

### 重要: チャットに貼られたキーの扱い

ユーザーがチャット内にキーを貼り付けてくれた場合：
1. すぐに `.env` に保存し、`chmod 600`
2. 「**チャットに貼ったキーはセッション履歴に残るため、漏洩したものとして扱うのが安全です。ダッシュボードでキーを再発行することを強く推奨します**」と必ず伝える
3. Skill 配下のファイル（SKILL.md、scripts、templates、docs）に絶対にコピーしない

---

## フェーズ 3 — Google AI Studio API キー取得 + 保存

### 概要

**Google AI Studio** の Gemini API で、テキストプロンプトから参照画像を生成します。**無料枠あり**。

### ユーザー手順の案内

1. [https://aistudio.google.com/](https://aistudio.google.com/) にアクセス（Googleアカウントでログイン）
2. 左上メニュー → 「**Get API key**」または直接 [https://aistudio.google.com/apikey](https://aistudio.google.com/apikey)
3. 「Create API key」をクリック → 既存のGoogle Cloudプロジェクトを選ぶか新規作成
4. 表示された `AIzaSy...` で始まるキーをコピー

### 無料枠の説明

- Gemini 2.5 Flash Image (Nano Banana) には **無料枠** がある（執筆時点）。最新の料金は [https://ai.google.dev/pricing](https://ai.google.dev/pricing) で確認するよう案内
- 無料枠を超えると課金。Google Cloud Console で予算アラート設定を推奨

### キーの保存

1. `mkdir -p ~/.config/google-ai && chmod 700 ~/.config/google-ai`
2. `~/.config/google-ai/.env` を `templates/google-ai.env.template` の内容で作成
3. キーを書き込み → `chmod 600`
4. テスト生成: `python3 ~/.claude/skills/blender-ai-3d-setup/scripts/gemini_image.py /tmp/test.png "a simple red apple on white background"`
   - `/tmp/test.png` に画像が生成されれば成功

---

## フェーズ 4 — 動作確認

### ミニマルな統合テスト

「机+椅子セット」を1個だけ生成して Blender に取り込みます。

```bash
mkdir -p ~/hitem3d-blender/inputs ~/hitem3d-blender/outputs

# 1. 参照画像生成（Gemini）
python3 ~/.claude/skills/blender-ai-3d-setup/scripts/gemini_image.py \
  ~/hitem3d-blender/inputs/desk_chair.png \
  "A single Japanese elementary school student desk and chair set, simple wooden top with metal legs, isolated on pure white background, front view, product photography, clean studio lighting, no shadow, no people, no text"

# 2. 3Dモデル生成 + ダウンロード（Hitem3D）
python3 ~/.claude/skills/blender-ai-3d-setup/scripts/hitem3d_client.py \
  ~/hitem3d-blender/outputs/desk_chair.glb \
  ~/hitem3d-blender/inputs/desk_chair.png
```

3. Blender へインポート（Blender MCP コネクタ経由、Claude Desktop のチャットから）:
   > 「`~/hitem3d-blender/outputs/desk_chair.glb` を Blender にインポートして」

### 成功の確認

- `~/hitem3d-blender/inputs/desk_chair.png` がファビコン的に見える机+椅子の画像になっている
- `~/hitem3d-blender/outputs/desk_chair.glb` が 10MB 以上のファイルとして存在
- Blender のシーンに机+椅子のメッシュが追加されている

---

## フェーズ 5 — 使い方の説明

### 1. 単一オブジェクト生成

```bash
# プロンプトを変えれば何でも生成できる
python3 ~/.claude/skills/blender-ai-3d-setup/scripts/gemini_image.py \
  ~/hitem3d-blender/inputs/foo.png "<英語のプロンプト>"

python3 ~/.claude/skills/blender-ai-3d-setup/scripts/hitem3d_client.py \
  ~/hitem3d-blender/outputs/foo.glb ~/hitem3d-blender/inputs/foo.png
```

### 2. 複数アセットを並列生成（教室サンプル）

`scripts/generate_assets_example.py` は教室を作るアセット5種（教卓・ロッカー・先生・ランドセル・教科書）を並列で生成します。これを参考に自分のシーン用に書き換える。

### 3. Blender MCP 経由で配置

Claude Desktop のチャットで指示するだけ：
- 「`~/hitem3d-blender/outputs/locker.glb` を 12 個複製して、x=-3 から x=+3 まで等間隔に並べて」
- 「`~/hitem3d-blender/outputs/teacher.glb` を高さ 1.7m にスケールして教卓の横に置いて」

### プロンプトのコツ（Hitem3D 向け）

- **背景は白**: `isolated on pure white background`
- **影なし**: `no shadow, clean studio lighting`
- **正面ビュー**: `front view, product photography`
- **テキストなし**: `no text, no readable label`
- **複雑な被写体は避ける**: 1モデル1オブジェクト

---

## トラブルシューティング集

### `Hitem3DError: 分辨率需与模型一致`

モデルと解像度の組合せが合っていない。エラーメッセージの末尾に対応表が出る。代表例:
- `hitem3dv1.5`: 512 / 1024 / 1536 / 1536pro
- `hitem3dv2.0`: 1536 / 1536pro
- `hitem3dv2.1`: 1536fast / 1536pro
- `scene-portraitv2.1`: 1536profast / 1536pro

### `auth failed: code=40010000`

`.env` の `HITEM3D_CLIENT_ID` / `HITEM3D_CLIENT_SECRET` が間違っている、もしくはキーが削除/無効化されている。Hitem3D ダッシュボードで状態確認。

### Gemini API が `403` を返す

- 無料枠を超えた → Google Cloud Console で課金状態を確認
- API キーが無効 → 再発行
- リージョン制限 → 一部地域では使えない場合がある

### Blender MCP コネクタが切断する

- Blender 側のサーバが停止 → BlenderMCP パネルで再起動
- Claude Desktop 再起動

### 黒板文字（日本語）が豆腐化（□□□）

Blender が日本語フォントを見つけられていない。`~/Library/Fonts/` 以下にある日本語対応TTFを使う。macOS標準の `/System/Library/Fonts/` は中国語フォント主体。代替策: 英数字だけのテキストにする。

### 椅子と机の向きが逆

Hitem3D 生成 GLB の正面方向は **デフォルトで -Y**（カメラ視点）。Blender で「黒板側に机を向ける」場合は `rotation_z=0`、「入口側に向ける」場合は `rotation_z=180`。

---

## このSkill自体の保守

- 同梱スクリプトは標準ライブラリのみ使用（追加 pip install 不要）
- API 仕様変更時は `scripts/hitem3d_client.py` と `scripts/gemini_image.py` を更新
- 新しいモデルバージョン対応時は SKILL.md の対応表を更新

## 参考リンク（人間向け）

- Anthropic 公式: [Claude for Creative Work](https://www.anthropic.com/news/claude-for-creative-work)
- Blender 公式 MCP Server: [https://www.blender.org/lab/mcp-server/](https://www.blender.org/lab/mcp-server/)
- Hitem3D ドキュメント: [https://docs.hitem3d.ai/en/api/getting-started/introduction](https://docs.hitem3d.ai/en/api/getting-started/introduction)
- Gemini Image API: [https://ai.google.dev/gemini-api/docs/image-generation](https://ai.google.dev/gemini-api/docs/image-generation)
