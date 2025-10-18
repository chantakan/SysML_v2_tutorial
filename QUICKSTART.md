# クイックスタートガイド

## 🎯 5分で始めるSysML v2 + Marimo環境

### 前提条件の確認

以下がインストールされていることを確認してください：

- ✅ [Visual Studio Code](https://code.visualstudio.com/)
- ✅ [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- ✅ VSCode拡張機能: [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

### ステップ1: プロジェクトの作成

```bash
# プロジェクトディレクトリを作成
mkdir my-sysml-project
cd my-sysml-project

# 必要なファイルを配置（提供された設定ファイルをコピー）
# - .devcontainer/devcontainer.json
# - .vscode/settings.json
# - pyproject.toml
# - README.md
# - .python-version
```

### ステップ2: VSCodeで開く

1. VSCodeを起動
2. `File > Open Folder...` から `my-sysml-project` を開く
3. 右下に「Reopen in Container」の通知が表示される場合はクリック
   - 表示されない場合: `Ctrl+Shift+P` → `Dev Containers: Reopen in Container`

### ステップ3: コンテナのビルドを待つ

初回は5-10分程度かかります。以下の処理が自動で実行されます：

- ✅ Python 3.13のインストール
- ✅ Java 21のインストール
- ✅ uvのインストール
- ✅ marimoのインストール
- ✅ VSCode拡張機能のインストール

### ステップ4: 環境の確認

ターミナルで以下を実行：

```bash
# バージョン確認
python --version   # Python 3.13.x
uv --version       # uv 0.9.3
marimo --version   # marimo 0.17.0以上
java --version     # OpenJDK 21
```

すべて正常に表示されればOK！

### ステップ5: Marimoを起動

```bash
# ノートブックを作成して起動
marimo edit notebooks/demo.py
```

ブラウザが自動的に開き、http://localhost:2718 が表示されます。

### ステップ6: SysML v2ファイルを開く

1. VSCodeのエクスプローラーで新規ファイル作成
2. ファイル名: `test.sysml`
3. 以下のコードを入力してみてください：

```sysml
package Test {
    part def Robot {
        part sensor : Sensor;
        attribute speed : Real;
    }
    
    part def Sensor {
        attribute range : Real;
    }
}
```

構文ハイライトとオートコンプリートが動作すれば成功！

## 🎉 完了！

これであなたのSysML v2 + Marimo環境の準備が整いました。

## 次にやってみよう

### Marimoのチュートリアルを試す

```bash
marimo tutorial intro
```

### パッケージを追加

```bash
uv pip install numpy pandas matplotlib plotly
```

### サンプルモデルを見る

- `notebooks/example.py` - Marimoのサンプルノートブック
- `sysml/vehicle.sysml` - 電気自動車のSysML v2モデル

## 💡 よくある質問

### Q: Marimoが起動しない

```bash
# 仮想環境を再構築
uv venv
uv pip install marimo
```

### Q: SysML v2の拡張機能が動作しない

1. VSCodeをリロード: `Ctrl+Shift+P` → `Developer: Reload Window`
2. 拡張機能タブで「Syside Editor」がインストール済みか確認

### Q: ポート2718が使用中

```bash
# 別のポートで起動
marimo edit notebooks/demo.py --port 8080
```

### Q: Dev Containerのビルドが失敗する

1. Docker Desktopが起動しているか確認
2. インターネット接続を確認
3. VSCodeを再起動してもう一度試す

## 📚 さらに詳しく

- 詳細なドキュメント: `README.md`
- [marimoドキュメント](https://docs.marimo.io/)
- [uvドキュメント](https://docs.astral.sh/uv/)
- [SysML v2仕様](https://github.com/Systems-Modeling/SysML-v2-Release)

---

問題が解決しない場合は、GitHubのIssuesで質問してください！