# 指定した URL から公開されている API リファレンスドキュメントをダウンロードするシェルスクリプトを作成する。

API Reference URL: https://docs.streamlit.io/
Script: bin/download_references.sh

ここから、公開されている API リファレンスドキュメントをダウンロードするためのシェルスクリプトを作成して下さい。

- ダウンロードするためのツールとしては wget または curl を使用して下さい。
- ダウンロード対象は HTML のみとします。
- API Reference URL が参照するページを再帰的にクロールして、この URL を prefix とするすべての URL にあるドキュメントをダウンロードして下さい。
- ダウンロードしたファイルはローカルのディレクトリ構造を維持して保存して下さい。
- ダウンロードしたファイルは `references/streamlit` というディレクトリに保存して下さい。