#!/usr/bin/env fish
# SysML v2 + Marimo 環境セットアップスクリプト (Fish Shell版)

function main
    echo "=========================================="
    echo "SysML v2 + Marimo 環境セットアップ"
    echo "=========================================="
    echo ""

    # プロジェクト名の設定
    if test (count $argv) -ge 1
        set PROJECT_NAME $argv[1]
    else
        set PROJECT_NAME "sysml-marimo-project"
    end
    
    echo "プロジェクト名: $PROJECT_NAME"
    echo ""

    # ディレクトリ構造の作成
    echo "📁 ディレクトリ構造を作成中..."
    mkdir -p "$PROJECT_NAME"/{.devcontainer,.vscode,notebooks,sysml}

    # .devcontainer/devcontainer.json の作成
    echo "⚙️  devcontainer.json を作成中..."
    echo '{
  "name": "SysML v2 + Marimo + uv",
  "image": "mcr.microsoft.com/devcontainers/python:3.13",
  "features": {
    "ghcr.io/devcontainers/features/java:1": {
      "version": "21",
      "jdkDistro": "tem"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "lts"
    }
  },
  "postCreateCommand": "curl -LsSf https://astral.sh/uv/install.sh | sh && export PATH=\"$HOME/.local/bin:$PATH\" && uv venv && uv pip install marimo",
  "customizations": {
    "vscode": {
      "extensions": [
        "marimo-team.vscode-marimo",
        "sensmetry.syside-vscode"
      ],
      "settings": {
        "marimo.pythonPath": ".venv/bin/python",
        "marimo.marimoPath": ".venv/bin/marimo",
        "python.defaultInterpreterPath": ".venv/bin/python"
      }
    }
  },
  "forwardPorts": [2718],
  "remoteUser": "vscode"
}' > "$PROJECT_NAME/.devcontainer/devcontainer.json"

    # .vscode/settings.json の作成
    echo "⚙️  VSCode settings.json を作成中..."
    echo '{
  "python.defaultInterpreterPath": ".venv/bin/python",
  "marimo.pythonPath": ".venv/bin/python",
  "marimo.marimoPath": ".venv/bin/marimo",
  "python.terminal.activateEnvironment": true,
  "python.analysis.typeCheckingMode": "basic",
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.organizeImports": "explicit"
  },
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true
  },
  "files.associations": {
    "*.sysml": "sysml"
  }
}' > "$PROJECT_NAME/.vscode/settings.json"

    # pyproject.toml の作成
    echo "⚙️  pyproject.toml を作成中..."
    echo '[project]
name = "sysml-marimo-project"
version = "0.1.0"
description = "SysML v2 modeling environment with Marimo notebooks"
readme = "README.md"
requires-python = ">=3.12"
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = []

[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I"]
ignore = []

[tool.ruff.format]
quote-style = "double"
indent-style = "space"' > "$PROJECT_NAME/pyproject.toml"

    # .python-version の作成
    echo "⚙️  .python-version を作成中..."
    echo '3.13' > "$PROJECT_NAME/.python-version"

    # .gitignore の作成
    echo "⚙️  .gitignore を作成中..."
    echo '# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
.venv/
venv/
ENV/
env/

# uv
.uv/
uv.lock

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Marimo
.marimo/

# Logs
*.log' > "$PROJECT_NAME/.gitignore"

    # README.md の作成
    echo "📝 README.md を作成中..."
    create_readme "$PROJECT_NAME"

    echo ""
    echo "✅ セットアップ完了!"
    echo ""
    echo "次のステップ:"
    echo "1. VSCodeで '$PROJECT_NAME' フォルダを開く"
    echo "2. 'Dev Containers: Reopen in Container' を実行"
    echo "3. コンテナが起動したら、marimoを起動:"
    echo "   marimo edit notebooks/example.py"
    echo ""
    echo "詳細はREADME.mdを確認してください。"
    echo "=========================================="
end

function create_readme
    set project_path $argv[1]
    echo '# SysML v2 + Marimo 開発環境

uvとDev Containerを使用したSysML v2とMarimoの統合開発環境です。

## 📋 必要なもの

- Visual Studio Code
- Docker Desktop
- Dev Containers拡張機能（VSCode）

## 🚀 クイックスタート

### 1. Dev Containerで開く

1. VSCodeでプロジェクトフォルダを開く
2. コマンドパレット（`Ctrl+Shift+P` / `Cmd+Shift+P`）を開く
3. `Dev Containers: Reopen in Container` を選択
4. 初回はコンテナのビルドに数分かかります

### 2. 環境の確認

```fish
# uvのバージョン確認
uv --version

# Pythonのバージョン確認
python --version

# marimoのバージョン確認
marimo --version

# Javaのバージョン確認
java --version
```

## 📝 使い方

### Marimoノートブックの作成

```fish
# 新しいノートブックを作成して編集
marimo edit notebooks/example.py

# ブラウザで http://localhost:2718 が開きます
```

### パッケージの追加

```fish
# パッケージを追加
uv add numpy pandas matplotlib

# 開発用パッケージを追加
uv add --dev pytest ruff
```

## 🔧 環境の詳細

### インストール済みツール

- **Python 3.13** - 最新の安定版Python
- **Java 21** - SysML v2 Pilot Implementation用
- **uv 0.9.3** - 超高速Pythonパッケージマネージャー
- **marimo 0.17.0+** - リアクティブPythonノートブック

### VSCode拡張機能

- **Marimo** - Marimoノートブックサポート
- **Syside Editor** - SysML v2言語サポート

## 📚 参考リンク

- [marimo公式ドキュメント](https://docs.marimo.io/)
- [uv公式ドキュメント](https://docs.astral.sh/uv/)
- [SysML v2仕様](https://github.com/Systems-Modeling/SysML-v2-Release)

## 📄 ライセンス

このプロジェクトテンプレートはMITライセンスの下で公開されています。' > "$project_path/README.md"
end

# スクリプトの実行
main $argv