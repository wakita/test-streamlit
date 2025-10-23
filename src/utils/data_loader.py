"""
データ読み込みと処理のユーティリティ
"""
import pandas as pd
from typing import Optional
import streamlit as st


def load_default_data(file_path: str = "data/gapminder.csv") -> pd.DataFrame:
    """
    デフォルトのGapminderデータを読み込む

    Args:
        file_path: CSVファイルのパス

    Returns:
        2007年のデータにフィルタリングされたDataFrame
    """
    try:
        df = pd.read_csv(file_path)
        df_2007 = df[df['year'] == 2007].copy()

        # 不要なカラムを削除
        columns_to_drop = ['iso_num', 'centroid_lon', 'centroid_lat']
        df_2007 = df_2007.drop(columns=[col for col in columns_to_drop if col in df_2007.columns])

        return df_2007
    except FileNotFoundError:
        st.error(f"ファイルが見つかりません: {file_path}")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"データ読み込みエラー: {str(e)}")
        return pd.DataFrame()


def load_uploaded_data(uploaded_file) -> Optional[pd.DataFrame]:
    """
    アップロードされたCSVファイルを読み込む

    Args:
        uploaded_file: Streamlitのアップロードファイルオブジェクト

    Returns:
        2007年のデータにフィルタリングされたDataFrame、またはNone
    """
    try:
        df = pd.read_csv(uploaded_file)

        # 必要なカラムの確認
        required_columns = ['country', 'year', 'lifeExp', 'pop', 'gdpPercap', 'continent']
        missing_columns = [col for col in required_columns if col not in df.columns]

        if missing_columns:
            st.error(f"必要なカラムが不足しています: {', '.join(missing_columns)}")
            return None

        # 2007年のデータにフィルタリング
        if 'year' in df.columns:
            df_2007 = df[df['year'] == 2007].copy()
            if len(df_2007) == 0:
                st.warning("2007年のデータが見つかりません。全データを使用します。")
                return df

            # 不要なカラムを削除
            columns_to_drop = ['iso_num', 'centroid_lon', 'centroid_lat']
            df_2007 = df_2007.drop(columns=[col for col in columns_to_drop if col in df_2007.columns])

            return df_2007
        else:
            return df

    except Exception as e:
        st.error(f"ファイル読み込みエラー: {str(e)}")
        return None


def get_numeric_columns(df: pd.DataFrame) -> list:
    """
    DataFrameから数値型のカラム名を取得

    Args:
        df: DataFrame

    Returns:
        数値型カラム名のリスト
    """
    return df.select_dtypes(include=['int64', 'float64']).columns.tolist()


def validate_dataframe(df: pd.DataFrame) -> bool:
    """
    DataFrameが有効かチェック

    Args:
        df: チェック対象のDataFrame

    Returns:
        有効な場合True
    """
    if df is None or df.empty:
        return False

    required_columns = ['country', 'lifeExp', 'pop', 'gdpPercap', 'continent']
    return all(col in df.columns for col in required_columns)