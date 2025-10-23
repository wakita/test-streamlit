"""
散布図コンポーネント
"""
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import streamlit as st
from typing import Tuple, Optional


def create_scatter_plot(
    df: pd.DataFrame,
    x_axis: str,
    y_axis: str
) -> go.Figure:
    """
    Plotlyの散布図を作成

    Args:
        df: データフレーム
        x_axis: X軸の変数名
        y_axis: Y軸の変数名

    Returns:
        Plotlyの図オブジェクト
    """
    # 散布図の作成
    fig = px.scatter(
        df,
        x=x_axis,
        y=y_axis,
        size='pop',
        color='continent',
        hover_name='country',
        hover_data=['lifeExp', 'pop', 'gdpPercap'],
        size_max=60,
        title=f'{y_axis} vs {x_axis} (2007)',
        template='plotly_white'
    )

    # レイアウトの調整
    fig.update_layout(
        xaxis_title=x_axis,
        yaxis_title=y_axis,
        height=600,
        hovermode='closest',
        clickmode='event+select'
    )

    # マーカーの透明度を調整
    fig.update_traces(
        marker=dict(
            opacity=0.7,
            line=dict(width=0.5, color='white')
        )
    )

    return fig


def render_scatter_plot(
    df: pd.DataFrame,
    x_axis: str,
    y_axis: str
) -> Optional[Tuple[str, float, float]]:
    """
    散布図を描画し、クリックイベントを処理

    Args:
        df: データフレーム
        x_axis: X軸の変数名
        y_axis: Y軸の変数名

    Returns:
        (国名, X値, Y値) のタプル、またはNone
    """
    # 散布図の作成
    fig = create_scatter_plot(df, x_axis, y_axis)

    # Streamlitで表示（選択イベント対応）
    try:
        selection = st.plotly_chart(
            fig,
            use_container_width=True,
            key='scatter_plot',
            on_select='rerun'
        )
    except TypeError:
        # on_select パラメータが利用不可の場合はフォールバック
        selection = st.plotly_chart(
            fig,
            use_container_width=True,
            key='scatter_plot'
        )

    # クリックイベントの処理
    if selection and isinstance(selection, dict) and 'selection' in selection:
        result = handle_click_event(selection, df, x_axis, y_axis)
        return result

    return None


def handle_click_event(event, df: pd.DataFrame, x_axis: str, y_axis: str) -> Optional[Tuple[str, float, float]]:
    """
    クリックイベントを処理

    Args:
        event: Plotlyのセレクションオブジェクト
        df: データフレーム
        x_axis: X軸の変数名
        y_axis: Y軸の変数名

    Returns:
        (国名, X値, Y値) のタプル、またはNone
    """
    from src.utils.logger import add_click_log, InteractionLogger

    try:
        # 選択されたポイントの情報を取得
        selection = event.get('selection', {})
        points = selection.get('points', [])

        if points:
            # 最後のクリックポイントを処理
            point = points[-1]
            point_index = point.get('point_index')
            if point_index is not None and point_index < len(df):
                # 選択された国のデータを取得
                selected_data = df.iloc[point_index]
                country = selected_data['country']
                x_value = float(selected_data[x_axis])
                y_value = float(selected_data[y_axis])

                # ログに記録
                add_click_log(country, x_value, y_value)

                # ファイルにもログを記録
                logger = InteractionLogger()
                logger.log_click(country, x_value, y_value)

                return (country, x_value, y_value)

    except Exception as e:
        st.warning(f"クリックイベント処理エラー: {str(e)}")

    return None