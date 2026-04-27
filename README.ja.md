[![header](assets/header.svg)](https://github.com/izag8216/svgraph)

[English](README.md) | [日本語](README.ja.md)

---

**svgraph** は、YAML または JSON 定義から出版品質の SVG 図を生成する Python CLI ツールです。ブラウザ不要、Java ランタイム不要、重い依存関係も不要 -- Python 標準ライブラリと YAML 用の1つのオプション依存のみで動作します。

## なぜ svgraph か？

| ツール | ランタイム | 依存関係 | 出力 |
|------|---------|----------|--------|
| Mermaid.js | ブラウザ/Node.js | 多い | SVG/PNG |
| PlantUML | Java | JVM | SVG/PNG |
| **svgraph** | **Python stdlib** | **PyYAML のみ** | **SVG** |

- **CI対応**: ブラウザやJVMなしであらゆるPython環境で実行可能
- **オフライン対応**: エアギャップ環境、ローカルドキュメントビルド
- **埋め込み対応**: 標準準拠のSVGはGitHub markdown、HTML、PDFで動作
- **軽量**: Python約500行、PyYAML1つのみ依存

## インストール

```bash
# ソースから
pip install git+https://github.com/izag8216/svgraph.git

# またはローカルにクローン
git clone https://github.com/izag8216/svgraph.git
cd svgraph
pip install -e .
```

## クイックスタート

### フローチャート

`diagram.yaml` を作成:

```yaml
type: flowchart
title: User Login Flow
nodes:
  - id: start
    type: circle
    label: Start
  - id: input
    type: rect
    label: Enter Credentials
  - id: check
    type: diamond
    label: Valid?
  - id: success
    type: pill
    label: Dashboard
  - id: error
    type: rect
    label: Show Error
edges:
  - from: start
    to: input
  - from: input
    to: check
  - from: check
    to: success
    label: "Yes"
  - from: check
    to: error
    label: "No"
```

レンダリング:

```bash
svgraph render diagram.yaml --output flow.svg
```

### シーケンス図

`sequence.json` を作成:

```json
{
  "type": "sequence",
  "title": "OAuth Flow",
  "participants": [
    {"id": "client", "label": "Client App"},
    {"id": "server", "label": "Auth Server"},
    {"id": "db", "label": "Database"}
  ],
  "messages": [
    {"from": "client", "to": "server", "label": "POST /token", "type": "solid"},
    {"from": "server", "to": "db", "label": "Validate credentials", "type": "solid"},
    {"from": "db", "to": "server", "label": "User data", "type": "dashed"},
    {"from": "server", "to": "client", "label": "Access token", "type": "solid"}
  ]
}
```

レンダリング:

```bash
svgraph render sequence.json --theme dark --output sequence.svg
```

## CLI リファレンス

```bash
# 図をレンダリング
svgraph render diagram.yaml --output out.svg --theme dark

# 検証のみ（レンダリングしない）
svgraph validate diagram.yaml --strict

# バージョン表示
svgraph --version
```

**フラグ:**

| フラグ | 説明 |
|------|-------------|
| `--output, -o` | 出力ファイルパス（デフォルト: stdout） |
| `--type, -t` | 図タイプ: `flowchart`, `sequence`（自動検出） |
| `--theme` | テーマ: `default`, `dark`, `minimal` |
| `--width` | 図の幅（ピクセル） |
| `--height` | 図の高さ（ピクセル） |

## 機能

- **フローチャート**: rect、diamond、circle、pill 形状、直交エッジルーティング
- **シーケンス図**: 参加者、ライフライン、solid/dashed/return メッセージ
- **テーマ**: default、dark、minimal -- 簡単に拡張可能
- **JSON入力時ゼロランタイム依存**（stdlibのみ）
- **標準準拠 SVG**: markdown や HTML に直接埋め込み可能

## ライセンス

MIT License. 詳細は [LICENSE](LICENSE) を参照。

サードパーティライセンス: [THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md)
