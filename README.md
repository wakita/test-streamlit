# Streamlit データ可視化システム

Streamlitを使用したインタラクティブなデータ可視化システムのパイロットスタディです。Gapminderデータセット（2007年）を活用し、ユーザーインタラクションを計測・ロギングする機能を備えています。

## 機能概要

### 1. データ可視化
- **Plotlyを使用したインタラクティブ散布図**
  - X軸、Y軸の軸選択が可能
  - 点のサイズを人口でマッピング
  - 色を大陸で色分け
  - ホバー時に詳細情報を表示

### 2. ユーザーインタラクション検出
- **データ点クリック検出**
  - 散布図上のデータ点がクリック可能
  - クリックされた国の情報を即座に表示

### 3. ロギング機能
- **クリック履歴**
  - タイムスタンプ付きでクリック情報を記録
  - セッション内でクリック履歴を保持
  - ログをJSONで要器ンロード可能

- **インタラクション時間計測**
  - 各インタラクション（アップロード、軸変更など）の実行時間を計測
  - ミリ秒単位の正確な計測
  - 計測結果をセッション内に保存

### 4. ファイルアップロード
- CSVファイルのアップロード機能
- Gapminderフォーマットに対応
- 2007年のデータに自動フィルタリング

## 技術スタック

- **Python 3.8+**
- **Streamlit 1.28.0+** - Webアプリケーションフレームワーク
- **Pandas 2.0.0+** - データ処理
- **Plotly 5.17.0+** - インタラクティブ可視化

## プロジェクト構成

```
test-streamlit/
├── data/
│   └── gapminder.csv              # Gapminderデータセット
├── src/
│   ├── app.py                     # メインアプリケーション
│   ├── utils/
│   │   ├── data_loader.py         # データ読み込み・処理機能
│   │   ├── logger.py              # ロギング機能
│   │   └── timer.py               # インタラクション時間計測
│   └── components/
│       ├── sidebar.py             # サイドバーコンポーネント
│       └── scatter_plot.py        # 散布図コンポーネント
├── logs/                          # ログファイル保存先
├── requirements.txt               # 依存パッケージリスト
├── SPECIFICATION.md               # 仕様書
└── README.md                      # このファイル
```

## インストール

### 必要な環境
- Python 3.8以上

### セットアップ

```bash
# リポジトリをクローン
cd test-streamlit

# 依存パッケージをインストール
pip install -r requirements.txt
```

## 実行方法

```bash
# アプリケーションを起動
streamlit run src/app.py
```

ブラウザが自動的に開き、`http://localhost:8501` にアクセスできます。

### Streamlit実行オプション

```bash
# ポート番号を指定して起動
streamlit run src/app.py --server.port=8502

# ログレベルを指定
streamlit run src/app.py --logger.level=info

# 開発モード（ファイル変更時に自動リロード）
streamlit run src/app.py
```

## 使用方法

### 基本的な流れ

1. **データのアップロード**（オプション）
   - サイドバーから「CSVファイルをアップロード」を選択
   - Gapminderフォーマットのファイルをアップロード
   - デフォルトでは `data/gapminder.csv` が読み込まれます

2. **グラフ設定**
   - サイドバーから X軸と Y軸を選択
   - 数値型のカラムから選択可能

3. **データ点のクリック**
   - 散布図上の任意のデータ点をクリック
   - クリックされた国の詳細情報が表示されます

4. **ログ確認**
   - **クリック履歴**: 全クリック情報を表示
   - **インタラクション時間ログ**: 各操作の所要時間を表示
   - JSON形式でログをダウンロード可能

## データ仕様

### 必要なカラム
- `country`: 国名
- `continent`: 大陸
- `year`: 年
- `lifeExp`: 平均寿命
- `pop`: 人口
- `gdpPercap`: 一人あたりGDP
- `iso_alpha`: ISO国コード（3文字）

### 除外カラム
以下のカラムは自動的に削除されます：
- `iso_num`: ISO国コード（数値）
- `centroid_lon`: 経度
- `centroid_lat`: 緯度

### フィルタリング
- 2007年のデータのみを使用

## ログファイル形式

### クリックログ (click)
```json
{
  "timestamp": "2025-10-23T12:30:45.123456",
  "interaction_type": "click",
  "country": "Japan",
  "x_value": 31656.06,
  "y_value": 82.603
}
```

### アップロードログ (upload)
```json
{
  "timestamp": "2025-10-23T12:30:45.123456",
  "interaction_type": "upload",
  "filename": "gapminder.csv",
  "num_rows": 142
}
```

### 軸変更ログ (axis_change)
```json
{
  "timestamp": "2025-10-23T12:30:45.123456",
  "interaction_type": "axis_change",
  "x_axis": "gdpPercap",
  "y_axis": "lifeExp"
}
```

### タイミングログ (timing)
```json
{
  "timestamp": "2025-10-23T12:30:45.123456",
  "interaction_type": "upload",
  "start_time": "2025-10-23T12:30:45.123456",
  "end_time": "2025-10-23T12:30:45.250000",
  "duration_ms": 126.54
}
```

## ログファイルの保存場所

- **ファイルベースのログ**: `logs/interactions_YYYY-MM-DD.jsonl`
- **セッションベースのログ**: メモリ内に保持（ブラウザをリロードするとリセット）

## 主要機能の実装詳細

### データローダー (`utils/data_loader.py`)
- `load_default_data()`: デフォルトのGapminderデータを読み込む
- `load_uploaded_data()`: アップロードされたCSVを読み込む
- `get_numeric_columns()`: 数値型カラムを抽出
- `validate_dataframe()`: データフレームを検証

### ロギング (`utils/logger.py`)
- `InteractionLogger`: ファイルベースのロギング
- `init_session_logs()`: セッション状態の初期化
- `add_click_log()`: クリックログをセッションに追加
- `add_timing_log()`: タイミングログをセッションに追加

### タイマー (`utils/timer.py`)
- `InteractionTimer`: 時間計測クラス
- `TimerContext`: コンテキストマネージャー形式のタイマー
- `create_timing_log()`: タイミングログを作成

### コンポーネント
- **サイドバー** (`components/sidebar.py`)
  - ファイルアップロード機能
  - 軸選択ドロップダウン
  - データ情報表示

- **散布図** (`components/scatter_plot.py`)
  - Plotly散布図の作成と表示
  - クリックイベントの処理
  - ホバー情報の設定

## トラブルシューティング

### ファイルが見つからないエラー
- `data/gapminder.csv` が存在することを確認してください
- ファイルパスが正確かどうか確認してください

### クリックイベントが検出されない
- Streamlitが最新版であることを確認してください
- ブラウザのコンソールでエラーがないか確認してください

### ログが保存されない
- `logs/` ディレクトリが存在することを確認してください
- ディレクトリの書き込み権限を確認してください

## パフォーマンス

- **データ読み込み時間**: < 100ms（ローカルCSVの場合）
- **グラフレンダリング時間**: < 500ms（142行のデータセット）
- **クリック検出レイテンシー**: < 50ms

## 拡張可能性

このシステムは以下の拡張が容易に可能です：

1. **複数のグラフタイプを追加**
   - 折れ線グラフ、棒グラフ、ヒートマップなど

2. **高度なフィルタリング機能**
   - 大陸別、GDP範囲による絞り込み

3. **統計分析機能**
   - 回帰分析、相関分析の追加

4. **データベース連携**
   - ログをSQLデータベースに保存

5. **マルチページ対応**
   - Streamlit マルチページ機能を活用

## ライセンス

MIT License

## 参考資料

- [Streamlit公式ドキュメント](https://docs.streamlit.io/)
- [Plotly Express](https://plotly.com/python/plotly-express/)
- [Pandas ドキュメント](https://pandas.pydata.org/docs/)
- [Gapminder データセット](https://www.gapminder.org/)

## サポート

問題が発生した場合やご質問がある場合は、プロジェクトのIssueセクションで報告してください。
