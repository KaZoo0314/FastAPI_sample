# FastAPI Sample with uv and Ruff

<div align="center">

[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

[![Python](https://img.shields.io/badge/python-3.9%20|%203.10%20|%203.11%20|%203.12%20|%203.13%20-green.svg)](https://github.com/a5chin/python-uv)

</div>

## 概要

このリポジトリは、FastAPIを使用したRESTful APIのサンプルプロジェクトです。uvによる高速なパッケージ管理とRuffによるコード品質管理を含む、モダンなPython開発環境を提供しています。

## 特徴

- 🚀 **FastAPI**: 高性能で使いやすいWeb APIフレームワーク
- ⚡ **uv**: 高速なPythonパッケージマネージャー
- 🧹 **Ruff**: 高速なリンター・フォーマッター
- 🧪 **pytest**: テストフレームワーク
- 🔧 **VSCode Dev Container**: 開発環境の統一
- 📝 **Pydantic**: データバリデーションとシリアライゼーション
- 🏗️ **レイヤードアーキテクチャ**: ルーター、サービス、モデル層の分離

## アーキテクチャ

このプロジェクトは以下のレイヤードアーキテクチャを採用しています：

- **Router層** (`app/routers/`): HTTPリクエストの処理とレスポンスの生成
- **Service層** (`app/services/`): ビジネスロジックの実装
- **Model層** (`app/models/`): データの構造定義とバリデーション

この構造により、各層の責務が明確に分離され、テストしやすく保守性の高いコードベースを実現しています。

## クイックスタート

### 1. 依存関係のインストール

```bash
# 本番・開発依存関係を全てインストール
uv sync

# 本番依存関係のみインストール
uv sync --no-dev
```

### 2. アプリケーションの起動

```bash
# 開発サーバーを起動（リロード機能付き）
uv run uvicorn main:app --reload

# または
uv run python main.py
```

アプリケーションは `http://localhost:8000` で起動します。

### 3. APIドキュメントの確認

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API エンドポイント

### 基本エンドポイント

- `GET /` - ルートエンドポイント
- `GET /health` - ヘルスチェック

### ユーザー管理 (`/api/v1/users`)

- `POST /api/v1/users/` - ユーザー作成
- `GET /api/v1/users/` - ユーザー一覧取得
- `GET /api/v1/users/{user_id}` - 特定ユーザー取得
- `DELETE /api/v1/users/{user_id}` - ユーザー削除

### アイテム管理 (`/api/v1/items`)

- `POST /api/v1/items/` - アイテム作成
- `GET /api/v1/items/` - アイテム一覧取得
- `GET /api/v1/items/{item_id}` - 特定アイテム取得
- `PUT /api/v1/items/{item_id}` - アイテム更新
- `DELETE /api/v1/items/{item_id}` - アイテム削除

## API使用例

### ユーザー作成

```bash
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpassword"
  }'
```

### アイテム作成

```bash
curl -X POST "http://localhost:8000/api/v1/items/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "サンプルアイテム",
    "description": "これはサンプルアイテムです"
  }'
```

## 開発

### テストの実行

```bash
# 全テスト実行
uv run pytest

# カバレッジ付きテスト実行
uv run pytest --cov=app

# 特定のテストファイル実行
uv run pytest tests/test_users.py
```

### コード品質チェック

```bash
# Ruffによるコードフォーマット
uv run ruff format .

# Ruffによるリンティング
uv run ruff check .

# Ruffによるリンティング（自動修正付き）
uv run ruff check . --fix

# Pyrightによる型チェック
uv run pyright
```

### pre-commitによる自動チェック

```bash
# pre-commitフックをインストール
uv run pre-commit install

# 全ファイルに対してpre-commitを実行
uv run pre-commit run --all-files
```

## プロジェクト構造

```
.
├── app/                    # FastAPIアプリケーション
│   ├── __init__.py        # メインアプリケーション
│   ├── models/            # Pydanticモデル
│   │   └── __init__.py
│   ├── routers/           # APIルーター
│   │   ├── __init__.py
│   │   ├── items.py       # アイテム関連エンドポイント
│   │   └── users.py       # ユーザー関連エンドポイント
│   └── services/          # ビジネスロジック層
│       ├── __init__.py
│       ├── item_service.py    # アイテム関連ビジネスロジック
│       └── user_service.py    # ユーザー関連ビジネスロジック
├── tests/                 # テストファイル
│   ├── conftest.py       # pytest設定
│   ├── test_main.py      # メインアプリのテスト
│   ├── test_users.py     # ユーザーAPIテスト
│   ├── test_items.py     # アイテムAPIテスト
│   ├── test_user_service.py  # ユーザーサービステスト
│   └── test_item_service.py  # アイテムサービステスト
├── main.py               # アプリケーションエントリーポイント
├── pyproject.toml        # プロジェクト設定とライブラリ依存関係
├── pytest.ini           # pytest設定
├── ruff.toml            # Ruff設定
└── uv.lock              # 依存関係ロックファイル
```

## 依存関係の追加

```bash
# 本番依存関係の追加
uv add fastapi

# 開発依存関係の追加
uv add --dev pytest

# 特定バージョンの指定
uv add fastapi@0.100.0
```

## VSCode開発環境

このプロジェクトは`.devcontainer`を使用してVSCode Dev Container環境をサポートしています。

### 推奨拡張機能

- [ms-python.python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) - Python支援
- [charliermarsh.ruff](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff) - Ruffサポート
- [ms-python.vscode-pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance) - Python言語サーバー

### Ruffフォーマットが動作しない場合

1. `⌘+⇧+P` でコマンドパレットを開く
2. `Developer: Reload Window` と入力してウィンドウをリロード

## ライセンス

このプロジェクトはMITライセンスの下で公開されています。詳細は[LICENSE](LICENSE)ファイルをご覧ください。
