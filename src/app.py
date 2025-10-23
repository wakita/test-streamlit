"""
Streamlit データ可視化アプリケーション - メインファイル
Gapminder データセット（2007年）を使用したインタラクティブな散布図
"""
import streamlit as st
import sys
import os

# プロジェクトルートをパスに追加
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.utils.data_loader import load_default_data, validate_dataframe
from src.utils.logger import init_session_logs, InteractionLogger
from src.components.sidebar import render_sidebar
from src.components.scatter_plot import render_scatter_plot
import pandas as pd
import json


# ページ設定
st.set_page_config(
    page_title="Gapminder データ可視化",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


def initialize_app():
    """アプリケーションの初期化"""
    # セッション状態の初期化
    init_session_logs()

    # デフォルトデータの読み込み
    if 'df' not in st.session_state:
        df = load_default_data()
        if validate_dataframe(df):
            st.session_state.df = df
        else:
            st.session_state.df = pd.DataFrame()


def main():
    """メインアプリケーション"""
    # 初期化
    initialize_app()

    # タイトル
    st.title("📊 Gapminder データ可視化システム")
    st.markdown("""
    このアプリケーションは、Gapminder データセット（2007年）を使用したインタラクティブなデータ可視化システムです。
    散布図上のデータ点をクリックすると、その国の詳細情報が記録されます。
    """)

    # サイドバーの描画
    new_df, x_axis, y_axis = render_sidebar(st.session_state.df)

    # 新しいデータがアップロードされた場合
    if new_df is not None:
        st.session_state.df = new_df

    # データの検証
    if not validate_dataframe(st.session_state.df):
        st.error("有効なデータがありません。CSVファイルをアップロードしてください。")
        st.info("必要なカラム: country, continent, lifeExp, pop, gdpPercap")
        return

    # メインエリア
    st.subheader(f"{y_axis} vs {x_axis}")

    # 散布図の描画
    click_result = render_scatter_plot(
        st.session_state.df,
        x_axis,
        y_axis
    )

    # クリック結果の表示
    if click_result:
        country, x_value, y_value = click_result
        st.success(f"✓ **{country}** をクリックしました")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("国名", country)
        with col2:
            st.metric(x_axis, f"{x_value:,.2f}")
        with col3:
            st.metric(y_axis, f"{y_value:,.2f}")

    st.markdown("---")

    # ログ表示エリア
    st.subheader("インタラクションログ")

    # クリックログの表示
    with st.expander("クリック履歴", expanded=True):
        if 'click_logs' in st.session_state and st.session_state.click_logs:
            click_count = len(st.session_state.click_logs)
            st.metric("クリック回数", click_count)

            # クリックログをテーブルとして表示
            click_logs_df = pd.DataFrame(st.session_state.click_logs)
            st.dataframe(
                click_logs_df[['timestamp', 'country', 'x_value', 'y_value']],
                use_container_width=True,
                hide_index=True
            )

            # ログをダウンロード
            logger = InteractionLogger()
            logs_json = logger.get_logs_as_json()

            st.download_button(
                label="ログをダウンロード (JSON)",
                data=logs_json,
                file_name=f"interaction_logs_{pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )
        else:
            st.info("クリックログはまだありません。散布図上のデータ点をクリックしてください。")

    # インタラクション時間ログの表示
    with st.expander("インタラクション時間ログ", expanded=False):
        if 'timing_logs' in st.session_state and st.session_state.timing_logs:
            timing_df = pd.DataFrame(st.session_state.timing_logs)

            st.write(f"**総インタラクション数:** {len(timing_df)}")

            # タイミングログのテーブル表示
            st.dataframe(
                timing_df[['timestamp', 'interaction_type', 'duration_ms']],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("タイミングログはまだありません。")

    # フッター
    st.markdown("---")
    st.caption("Streamlit データ可視化システム - Powered by Streamlit, Pandas, Plotly")


if __name__ == "__main__":
    main()