#!/bin/bash
# SysML v2 + Marimo 環境セットアップスクリプト

set -e

echo "=========================================="
echo "SysML v2 + Marimo 環境セットアップ"
echo "=========================================="
echo ""

# プロジェクト名の確認
PROJECT_NAME=${1:-sysml-marimo-project}
echo "プロジェクト名: $PROJECT_NAME"
echo ""

# ディレクトリ構造の作成
echo "📁 ディレクトリ構造を作成中..."
mkdir -p "$PROJECT_NAME"/{.devcontainer,.vscode,notebooks,sysml}

# .devcontainer/devcontainer.json の作成
echo "⚙️  devcontainer.json を作成中..."
cat > "$PROJECT_NAME/.devcontainer/devcontainer.json" << 'EOF'
{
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
}
EOF

# .vscode/settings.json の作成
echo "⚙️  VSCode settings.json を作成中..."
cat > "$PROJECT_NAME/.vscode/settings.json" << 'EOF'
{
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
}
EOF

# pyproject.toml の作成
echo "⚙️  pyproject.toml を作成中..."
cat > "$PROJECT_NAME/pyproject.toml" << 'EOF'
[project]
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
indent-style = "space"
EOF

# .gitignore の作成
echo "⚙️  .gitignore を作成中..."
cat > "$PROJECT_NAME/.gitignore" << 'EOF'
# Python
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
*.log
EOF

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