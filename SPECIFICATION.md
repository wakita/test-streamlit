# Streamlit データ可視化システム - 仕様書

## プロジェクト概要

Streamlitを使用したインタラクティブなデータ可視化システムのパイロットスタディ。
Gapminder データセット（2007年）を使用し、ユーザーインタラクションを計測・ロギングする機能を持つ。

## 技術スタック

- **Python 3**: 実行環境
- **Streamlit**: Webアプリケーションフレームワーク
- **Pandas**: データ処理
- **Plotly**: インタラクティブなデータ可視化

## データソース

- **ファイル**: `data/gapminder.csv`
- **対象年**: 2007年のデータのみ使用
- **カラム**:
  - `country`: 国名
  - `continent`: 大陸
  - `year`: 年（2007のみフィルタ）
  - `lifeExp`: 平均寿命
  - `pop`: 人口
  - `gdpPercap`: 一人あたりGDP
  - `iso_alpha`: ISO国コード（3文字）
  - `iso_num`: ISO国コード（数値）
  - `centroid_lon`: 経度
  - `centroid_lat`: 緯度

## 主要機能

### 1. CSVファイルアップロード機能

**要件**:
- `data/gapminder.csv` を読み込む
- iso_num, centroid_lon, centroid_lat カラムは無視

**実装ポイント**:
- `st.file_uploader()` を使用
- Pandas で CSV を読み込み
- 2007年のデータにフィルタリング

### 2. 散布図の可視化

**要件**:
- Plotlyを使用したインタラクティブな散布図
- X軸、Y軸の選択肢を提供（例: GDP、人口、平均寿命）
- 点のサイズや色を他の変数でマッピング可能
- 大陸ごとの色分け

**実装ポイント**:
- `plotly.express.scatter()` を使用
- サイドバーで軸やマッピング変数を選択可能に
- `st.plotly_chart()` でStreamlitに表示

**可視化例**:
```python
# 散布図の設定例
X軸: gdpPercap（一人あたりGDP）
Y軸: lifeExp（平均寿命）
サイズ: pop（人口）
色: continent（大陸）
```

### 3. データ点クリックのロギング

**要件**:
- 散布図上でクリックされたデータ点を検出
- クリックされた国の情報をログに記録
- クリック履歴をセッション内で保持
- ログの内容:
  - タイムスタンプ
  - 国名
  - クリックされた点のデータ（GDP、人口、平均寿命など）

**実装ポイント**:
- Plotlyの `click_event` または `st.plotly_chart()` の `on_select` イベント
- `st.session_state` でクリック履歴を管理
- クリックログをDataFrameとして保存

### 4. ユーザーインタラクション時間計測ツール

**要件**:
- 各インタラクション（アップロード、軸変更、クリックなど）の実行時間を計測
- インタラクション開始から終了までの時間を記録
- 計測結果をログファイルまたはセッション状態に保存
- ログの内容:
  - インタラクションタイプ（upload, axis_change, click など）
  - 開始時刻
  - 所要時間（ミリ秒）

**実装ポイント**:
- Python の `time` モジュールまたは `datetime` モジュールを使用
- デコレータ関数でインタラクション計測をラップ
- `st.session_state` でタイミングデータを管理
- オプション: JSON形式でログファイルに出力

```python
# ログ形式例
{
  "timestamp": "2025-10-23T12:30:45.123456",
  "interaction_type": "click",
  "country": "Japan",
  "duration_ms": 150,
  "data": {
    "gdpPercap": 31656.06,
    "lifeExp": 82.603,
    "pop": 127467972
  }
}
```

## ユーザーインターフェース構成

### サイドバー
- X軸選択（selectbox）
- Y軸選択（selectbox）

### メインエリア
- タイトル・説明
- 散布図（Plotly chart）
- クリックされたデータポイントのcountryとX, Y の値の表示
- インタラクションログの表示（expander）

### ログ表示エリア（オプション）
- クリック履歴テーブル。クリック回数を数字で表示。
- ログの長さを数字で表示。
- ログのダウンロードボタン

## ディレクトリ構成

```
test-streamlit/
├── data/
│   └── gapminder.csv          # Gapminderデータセット
├── src/
│   ├── app.py                 # メインアプリケーション
│   ├── utils/
│   │   ├── data_loader.py     # データ読み込み・処理
│   │   ├── logger.py          # ロギング機能
│   │   └── timer.py           # インタラクション時間計測
│   └── components/
│       ├── sidebar.py         # サイドバーコンポーネント
│       └── scatter_plot.py    # 散布図コンポーネント
├── logs/                      # ログファイル保存先
├── requirements.txt           # 依存パッケージ
└── README.md                  # プロジェクト説明
```

## 実装フェーズ

### Phase 1: 基本機能
1. CSVファイル読み込み
2. 基本的な散布図表示
3. サイドバーでの軸選択

### Phase 2: インタラクション
1. データ点クリック検出

### Phase 3: ロギング
1. クリックイベントのロギング
2. インタラクション時間計測ツール実装
3. ログの可視化・ダウンロード機能

## 参考資料

- Streamlit公式ドキュメント: `references/streamlit/`
- Plotly Express: https://plotly.com/python/plotly-express/
- Pandas: https://pandas.pydata.org/docs/

## 注意事項

- セッション状態（`st.session_state`）を活用してユーザーの操作履歴を保持
- Plotlyの `config` オプションでツールバーをカスタマイズ
