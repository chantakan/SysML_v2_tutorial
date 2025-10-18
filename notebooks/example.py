import marimo

__generated_with = "0.17.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        """
    # SysML v2 + Marimo サンプルノートブック

    このノートブックは、SysML v2とMarimoの統合環境のデモンストレーションです。

    ## 特徴
    - 🔄 **リアクティブ**: セルを変更すると自動的に依存セルが再実行されます
    - 📊 **インタラクティブ**: UIコンポーネントでデータを操作できます
    - 🐍 **Pythonファイル**: `.py`形式なのでGit管理が簡単です
    """
    )
    return


@app.cell
def _(mo):
    # インタラクティブなスライダーを作成
    slider = mo.ui.slider(
        start=0,
        stop=100,
        value=50,
        label="値を調整:",
        show_value=True
    )
    slider
    return (slider,)


@app.cell
def _(mo, slider):
    # スライダーの値に応じて結果を表示
    mo.md(f"""
    ### 選択された値: **{slider.value}**

    この値は2倍すると: **{slider.value * 2}**
    """)
    return


@app.cell
def _(mo):
    # データ表示の例
    import pandas as pd
    import numpy as np

    # サンプルデータを作成
    data = pd.DataFrame({
        'コンポーネント': ['Engine', 'Wheel', 'Body', 'Transmission'],
        '質量 (kg)': [150, 20, 800, 100],
        'コスト (万円)': [50, 5, 200, 30],
        '信頼性 (%)': [95, 98, 92, 90]
    })

    mo.ui.table(data)
    return (data,)


@app.cell
def _(data, mo):
    # データの可視化
    import matplotlib.pyplot as plt

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    # 質量の棒グラフ
    ax1.bar(data['コンポーネント'], data['質量 (kg)'], color='steelblue')
    ax1.set_xlabel('コンポーネント')
    ax1.set_ylabel('質量 (kg)')
    ax1.set_title('コンポーネント別質量')
    ax1.tick_params(axis='x', rotation=45)

    # コストの円グラフ
    ax2.pie(data['コスト (万円)'], labels=data['コンポーネント'], autopct='%1.1f%%')
    ax2.set_title('コスト配分')

    plt.tight_layout()
    mo.mpl.interactive(fig)
    return


@app.cell
def _(mo):
    # SysML v2モデルとの統合例（疑似コード）
    mo.md(
        """
        ## SysML v2モデルとの統合

        実際のプロジェクトでは、SysML v2のモデルファイルを読み込んで、
        Pythonで解析・可視化することができます。

        ```python
        # 例: SysML v2モデルの読み込み（疑似コード）
        # from sysml_parser import parse_model
        # model = parse_model('sysml/vehicle.sysml')
        # components = model.get_components()
        ```

        ### 次のステップ
        1. `sysml/`ディレクトリに`.sysml`ファイルを作成
        2. SysML v2でシステムモデルを定義
        3. このノートブックでモデルを読み込んで解析
        """
    )
    return


@app.cell
def _(mo):
    # UIコンポーネントの例
    mo.md("### インタラクティブUI要素")

    text_input = mo.ui.text(placeholder="テキストを入力...", label="入力:")
    dropdown = mo.ui.dropdown(
        options=['オプション1', 'オプション2', 'オプション3'],
        value='オプション1',
        label="選択:"
    )

    mo.hstack([text_input, dropdown], justify="start")
    return dropdown, text_input


@app.cell
def _(dropdown, mo, text_input):
    # 入力に応じた出力
    if text_input.value:
        mo.md(f"**入力内容:** {text_input.value}")

    mo.md(f"**選択項目:** {dropdown.value}")
    return


@app.cell
def _(mo):
    mo.md(
        """
    ---

    ## 便利な機能

    ### キーボードショートカット
    - `Ctrl/Cmd + Enter`: セルを実行
    - `Shift + Enter`: セルを実行して次へ
    - `Tab`: AI補完を受け入れ

    ### コマンド
    - `marimo edit notebook.py`: このノートブックを編集
    - `marimo run notebook.py`: アプリモードで実行
    - `marimo export html notebook.py`: HTMLにエクスポート

    詳細は [marimoドキュメント](https://docs.marimo.io/) を参照してください。
    """
    )
    return


if __name__ == "__main__":
    app.run()
