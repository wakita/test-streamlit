"""
サイドバーコンポーネント
"""
import streamlit as st
import pandas as pd
from typing import Tuple, Optional
from src.utils.data_loader import load_uploaded_data, get_numeric_columns
from src.utils.logger import InteractionLogger
from src.utils.timer import TimerContext
from datetime import datetime


def render_sidebar(df: pd.DataFrame) -> Tuple[Optional[pd.DataFrame], str, str]:
    """
    サイドバーを描画し、ユーザー入力を取得

    Args:
        df: 現在のデータフレーム

    Returns:
        (新しいデータフレーム, X軸, Y軸) のタプル
    """
    st.sidebar.title("設定")

    # CSVファイルアップロード
    new_df = render_file_uploader(df)

    st.sidebar.markdown("---")

    # 使用するデータフレームを決定
    current_df = new_df if new_df is not None else df

    # 数値カラムを取得
    numeric_columns = get_numeric_columns(current_df)

    # デフォルト値の設定
    default_x = 'gdpPercap' if 'gdpPercap' in numeric_columns else numeric_columns[0]
    default_y = 'lifeExp' if 'lifeExp' in numeric_columns else numeric_columns[1] if len(numeric_columns) > 1 else numeric_columns[0]

    # 軸の選択
    st.sidebar.subheader("グラフ設定")

    # X軸の選択
    x_axis = st.sidebar.selectbox(
        "X軸",
        options=numeric_columns,
        index=numeric_columns.index(default_x) if default_x in numeric_columns else 0,
        key='x_axis_selector'
    )

    # Y軸の選択
    y_axis = st.sidebar.selectbox(
        "Y軸",
        options=numeric_columns,
        index=numeric_columns.index(default_y) if default_y in numeric_columns else 0,
        key='y_axis_selector'
    )

    # 軸変更のロギング
    if 'previous_axes' not in st.session_state:
        st.session_state.previous_axes = (x_axis, y_axis)
    else:
        if st.session_state.previous_axes != (x_axis, y_axis):
            logger = InteractionLogger()
            logger.log_axis_change(x_axis, y_axis)
            st.session_state.previous_axes = (x_axis, y_axis)

    st.sidebar.markdown("---")

    # データ情報の表示
    render_data_info(current_df)

    return new_df, x_axis, y_axis


def render_file_uploader(current_df: pd.DataFrame) -> Optional[pd.DataFrame]:
    """
    ファイルアップローダーを描画

    Args:
        current_df: 現在のデータフレーム

    Returns:
        アップロードされた新しいデータフレーム、またはNone
    """
    st.sidebar.subheader("データソース")

    uploaded_file = st.sidebar.file_uploader(
        "CSVファイルをアップロード",
        type=['csv'],
        help="GapminderフォーマットのCSVファイルをアップロードしてください"
    )

    if uploaded_file is not None:
        # アップロード時間の計測
        with TimerContext('upload') as timer:
            new_df = load_uploaded_data(uploaded_file)

        if new_df is not None:
            # ロギング
            logger = InteractionLogger()
            logger.log_upload(uploaded_file.name, len(new_df))

            # タイミングログをセッションに追加
            from src.utils.logger import add_timing_log
            timing_log = timer.get_log(
                filename=uploaded_file.name,
                num_rows=len(new_df)
            )
            add_timing_log(timing_log)

            st.sidebar.success(f"✓ {uploaded_file.name} を読み込みました ({len(new_df)} 行)")
            return new_df
        else:
            st.sidebar.error("ファイルの読み込みに失敗しました")

    return None


def render_data_info(df: pd.DataFrame):
    """
    データ情報を表示

    Args:
        df: データフレーム
    """
    st.sidebar.subheader("データ情報")

    if not df.empty:
        st.sidebar.metric("データ数", len(df))
        st.sidebar.metric("国数", df['country'].nunique() if 'country' in df.columns else 'N/A')

        if 'continent' in df.columns:
            st.sidebar.write("**大陸別内訳:**")
            continent_counts = df['continent'].value_counts()
            for continent, count in continent_counts.items():
                st.sidebar.text(f"  {continent}: {count}")