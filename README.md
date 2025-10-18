# SysML v2 + Marimo 開発環境

uvとDev Containerを使用したSysML v2とMarimoの統合開発環境

## 📋 必要なもの

- Visual Studio Code
- Docker Desktop
- Dev Containers拡張機能（VSCode）

## 🚀 クイックスタート

### 1. リポジトリのセットアップ

```bash
# プロジェクトディレクトリを作成
mkdir sysml-marimo-project
cd sysml-marimo-project

# このREADMEと設定ファイルを配置
```

### 2. Dev Containerで開く

1. VSCodeでプロジェクトフォルダを開く
2. コマンドパレット（`Ctrl+Shift+P` / `Cmd+Shift+P`）を開く
3. `Dev Containers: Reopen in Container` を選択
4. 初回はコンテナのビルドに数分かかります

### 3. 環境の確認

コンテナが起動したら、ターミナルで確認：

```bash
# uvのバージョン確認
uv --version  # 0.9.3

# Pythonのバージョン確認
python --version  # Python 3.13.x

# marimoのバージョン確認
marimo --version  # 0.17.0以上

# Javaのバージョン確認（SysML v2用）
java --version  # OpenJDK 21
```

## 📝 使い方

### Marimoノートブックの作成

VSCodeのNOTEBOOKSビューから新規作成：

1. 左サイドバーの「NOTEBOOKS」アイコンをクリック
2. 「Create new marimo notebook」を選択
3. ファイル名を入力（例：`example.py`）

または、コマンドラインから：

```bash
# 新しいノートブックを作成して編集
marimo edit notebook.py

# ブラウザで開く（自動で起動）
# http://localhost:2718
```

### SysML v2ファイルの作成

1. `.sysml` 拡張子のファイルを作成
2. SysML v2の構文で記述

```sysml
package Example {
    part def Vehicle {
        part engine : Engine;
        part wheels : Wheel[4];
        attribute mass : Real;
    }
    
    part def Engine {
        attribute power : Real;
        attribute efficiency : Real;
    }
    
    part def Wheel {
        attribute diameter : Real;
    }
    
    part myVehicle : Vehicle {
        :>> mass = 1500.0;
        part :>> engine {
            :>> power = 150.0;
            :>> efficiency = 0.85;
        }
    }
}
```

### パッケージの追加

```bash
# パッケージを追加
uv pip install numpy pandas matplotlib

# 開発用パッケージを追加
uv pip install pytest ruff

# パッケージを削除
uv pip uninstall package-name

# インストール済みパッケージの確認
uv pip list
```

## 🔧 環境の詳細

### インストール済みツール

- **Python 3.13** - 最新の安定版Python
- **Java 21** - SysML v2 Pilot Implementation用
- **uv 0.9.3** - 超高速Pythonパッケージマネージャー
- **marimo 0.17.0+** - リアクティブPythonノートブック
- **Node.js LTS** - 追加ツール用

### VSCode拡張機能

- **Marimo** (`marimo-team.vscode-marimo`) - Marimoノートブックサポート
- **Syside Editor** (`sensmetry.syside-vscode`) - SysML v2言語サポート

## 💡 便利なコマンド

### uv関連

```bash
# 仮想環境を再作成
uv venv

# パッケージをインストール
uv pip install marimo numpy pandas

# 特定のPythonバージョンを使用
uv python install 3.12
uv venv --python 3.12

# インストール済みパッケージ一覧
uv pip list

# パッケージを検索
uv pip search package-name
```

### marimo関連

```bash
# ノートブックをアプリとして実行
marimo run notebook.py

# ノートブックをHTMLにエクスポート
marimo export html notebook.py > output.html

# 既存のJupyterノートブックを変換
marimo convert notebook.ipynb > notebook.py

# marimoのチュートリアルを実行
marimo tutorial intro
```

## 📁 プロジェクト構造

```
sysml-marimo-project/
├── .devcontainer/
│   └── devcontainer.json      # Dev Container設定
├── .vscode/
│   └── settings.json          # VSCode設定
├── notebooks/                  # Marimoノートブック用
│   └── example.py
├── sysml/                      # SysML v2モデル用
│   └── example.sysml
├── pyproject.toml             # プロジェクト設定
├── uv.lock                    # ロックファイル（自動生成）
├── .python-version            # Python バージョン指定
└── README.md                  # このファイル
```

## 🐛 トラブルシューティング

### Marimoが起動しない

```bash
# 仮想環境を再構築
uv venv
source .venv/bin/activate  # Linux/Mac
# または
.venv\Scripts\activate  # Windows

# marimoを再インストール
uv pip install --reinstall marimo
```

### SysML v2の構文エラー

1. Syside Editor拡張機能がインストールされているか確認
2. `.sysml` 拡張子が正しく設定されているか確認
3. VSCodeを再読み込み（`Developer: Reload Window`）

### ポート2718が使用中

```bash
# marimoを別のポートで起動
marimo edit notebook.py --port 8080
```

## 📚 参考リンク

- [marimo公式ドキュメント](https://docs.marimo.io/)
- [uv公式ドキュメント](https://docs.astral.sh/uv/)
- [SysML v2仕様](https://github.com/Systems-Modeling/SysML-v2-Release)
- [Syside Editor](https://github.com/sensmetry/sysml-2ls)

## 🤝 貢献

改善提案やバグ報告は大歓迎です！

## 📄 ライセンス

このプロジェクトテンプレートはMITライセンスの下で公開されています。