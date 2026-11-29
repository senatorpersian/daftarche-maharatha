# blender-ai-3d-setup

**Claude Code 用 Skill** — 非エンジニア向けの "Blender × AI 3D" セットアップガイド。

このSkillを入れて Claude Code に「BlenderとAIで3Dモデル作りたい」と話しかけると、Claudeが日本語でステップバイステップに以下をセットアップしてくれます。

1. **Blender MCP 接続** — Claude Desktop から Blender を直接操作
2. **Hitem3D API** — 画像 → 3D モデル(.glb) の自動生成
3. **Google AI Studio API** — テキスト → 参照画像 (Gemini)

最終的に、Claude に自然言語で「教室の机を作って」と頼むと、参照画像を生成し、3D化し、Blenderに自動配置するワークフローが完成します。

## デモ動画

（YouTube リンクをここに置く）

## インストール

### Claude Code を使っている場合

```bash
# 個人 Skill として配置（~/.claude/skills/ 配下）
git clone https://github.com/aigeboku/blender-ai-3d-setup.git \
  ~/.claude/skills/blender-ai-3d-setup
```

そのまま Claude Code を再起動すれば、`/blender-ai-3d-setup` または自然な日本語のお願い（例: 「BlenderとClaudeをつなぎたい」「AIで3Dモデルを作りたい」）で発動します。

### 必要なもの

| ツール | 用途 | 入手先 |
|---|---|---|
| macOS / Windows | OS | — |
| Claude Code | このSkillを実行する CLI | [https://claude.com/claude-code](https://claude.com/claude-code) |
| Claude Desktop | Blender に接続するアプリ | [https://claude.com/download](https://claude.com/download) |
| Claude Pro / Max | Connectors 機能 | [https://claude.com/pricing](https://claude.com/pricing) |
| Blender 4.5 LTS 以上 | 3DCG ソフト | [https://www.blender.org/download/](https://www.blender.org/download/) |
| Python 3.10+ | スクリプト実行 | 通常は標準で入っている |
| Hitem3D アカウント + 課金 | 画像→3D 変換 | [https://platform.hitem3d.ai/](https://platform.hitem3d.ai/) |
| Google AI Studio アカウント | 画像生成 (無料枠あり) | [https://aistudio.google.com/](https://aistudio.google.com/) |

## 使い方

Skill をインストールしたら、Claude Code に話しかけるだけ：

```
> 「BlenderとAIで3Dモデルを作る環境をセットアップしたい」
```

Claudeが以下のフェーズで案内します：

- **フェーズ 0**: 環境チェック
- **フェーズ 1**: Blender MCP コネクタを Claude Desktop に接続
- **フェーズ 2**: Hitem3D API キー取得 + 保存
- **フェーズ 3**: Google AI Studio API キー取得 + 保存
- **フェーズ 4**: 動作確認 (机+椅子1セットを生成)
- **フェーズ 5**: 使い方 + サンプル

## 同梱しているスクリプト

```
scripts/
├── hitem3d_client.py             # Hitem3D API クライアント
├── gemini_image.py               # Gemini 画像生成クライアント
└── generate_assets_example.py    # 並列で複数アセットを生成するサンプル
templates/
├── hitem3d.env.template          # ~/.config/hitem3d/.env のひな形
├── google-ai.env.template        # ~/.config/google-ai/.env のひな形
└── prompts/
    └── classroom_assets.json     # 教室シーンのプロンプトセット例
```

すべて Python 標準ライブラリだけで動くので、**追加の pip install は不要**です。

## セキュリティ

- API キーは `~/.config/hitem3d/.env` と `~/.config/google-ai/.env` にのみ保存
- ファイルは `chmod 600`（自分以外読めない）で保護
- このリポジトリの `.gitignore` は `.env` 系を除外済み
- **絶対にAPIキーをこのリポジトリにコミットしないでください**

## 料金の目安

- **Hitem3D**: 有料サブスクリプション。1モデルあたり数十〜数百円相当のクレジットを消費。最初は最小プランから推奨。料金詳細は [hitem3d.ai](https://www.hitem3d.ai/) を確認。
- **Google AI Studio (Gemini)**: 無料枠あり。超過分は従量課金。料金詳細は [ai.google.dev/pricing](https://ai.google.dev/pricing) を確認。
- **Claude Pro / Max**: Connectors 機能を使うため必要。
- **Blender**: 無料。

## ライセンス

MIT License。詳細は [LICENSE](LICENSE) を参照。

## 関連リンク

- Anthropic 公式: [Claude for Creative Work](https://www.anthropic.com/news/claude-for-creative-work)
- Blender 公式 MCP Server: [https://www.blender.org/lab/mcp-server/](https://www.blender.org/lab/mcp-server/)
- Hitem3D API ドキュメント: [https://docs.hitem3d.ai/](https://docs.hitem3d.ai/)
- Gemini Image API: [https://ai.google.dev/gemini-api/docs/image-generation](https://ai.google.dev/gemini-api/docs/image-generation)

## 貢献

Issue / PR 歓迎です。特に以下のフィードバックが助かります：

- Windows での動作報告
- 他のシーン（学校以外）のプロンプトセット例
- 各APIの最新仕様変更への追従
