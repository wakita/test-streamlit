"""
ロギング機能ユーティリティ
"""
import json
import os
from datetime import datetime
from typing import Dict, Any, List
import streamlit as st


class InteractionLogger:
    """ユーザーインタラクションをロギングするクラス"""

    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        self._ensure_log_dir()

    def _ensure_log_dir(self):
        """ログディレクトリが存在することを確認"""
        os.makedirs(self.log_dir, exist_ok=True)

    def _get_log_filename(self) -> str:
        """今日の日付を含むログファイル名を生成"""
        today = datetime.now().strftime("%Y-%m-%d")
        return os.path.join(self.log_dir, f"interactions_{today}.jsonl")

    def log_interaction(self, log_entry: Dict[str, Any]):
        """
        インタラクションをログファイルに記録

        Args:
            log_entry: ログエントリの辞書
        """
        log_file = self._get_log_filename()

        try:
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
        except Exception as e:
            st.error(f"ログ書き込みエラー: {str(e)}")

    def log_click(self, country: str, x_value: float, y_value: float):
        """
        データ点のクリックをログ

        Args:
            country: クリックされた国名
            x_value: X軸の値
            y_value: Y軸の値
        """
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'interaction_type': 'click',
            'country': country,
            'x_value': x_value,
            'y_value': y_value
        }
        self.log_interaction(log_entry)

    def log_upload(self, filename: str, num_rows: int):
        """
        ファイルアップロードをログ

        Args:
            filename: アップロードされたファイル名
            num_rows: データ行数
        """
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'interaction_type': 'upload',
            'filename': filename,
            'num_rows': num_rows
        }
        self.log_interaction(log_entry)

    def log_axis_change(self, x_axis: str, y_axis: str):
        """
        軸の変更をログ

        Args:
            x_axis: X軸の変数名
            y_axis: Y軸の変数名
        """
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'interaction_type': 'axis_change',
            'x_axis': x_axis,
            'y_axis': y_axis
        }
        self.log_interaction(log_entry)

    def read_logs(self, date: str = None) -> List[Dict[str, Any]]:
        """
        ログファイルを読み込む

        Args:
            date: 読み込む日付 (YYYY-MM-DD形式)。Noneの場合は今日

        Returns:
            ログエントリのリスト
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        log_file = os.path.join(self.log_dir, f"interactions_{date}.jsonl")

        if not os.path.exists(log_file):
            return []

        logs = []
        try:
            with open(log_file, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.strip():
                        logs.append(json.loads(line))
        except Exception as e:
            st.error(f"ログ読み込みエラー: {str(e)}")

        return logs

    def get_logs_as_json(self, date: str = None) -> str:
        """
        ログをJSON文字列として取得

        Args:
            date: 読み込む日付

        Returns:
            JSON文字列
        """
        logs = self.read_logs(date)
        return json.dumps(logs, ensure_ascii=False, indent=2)


def init_session_logs():
    """セッション状態にログリストを初期化"""
    if 'click_logs' not in st.session_state:
        st.session_state.click_logs = []
    if 'timing_logs' not in st.session_state:
        st.session_state.timing_logs = []


def add_click_log(country: str, x_value: float, y_value: float):
    """
    セッション状態にクリックログを追加

    Args:
        country: 国名
        x_value: X軸の値
        y_value: Y軸の値
    """
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'country': country,
        'x_value': x_value,
        'y_value': y_value
    }
    st.session_state.click_logs.append(log_entry)


def add_timing_log(log_entry: Dict[str, Any]):
    """
    セッション状態にタイミングログを追加

    Args:
        log_entry: ログエントリ
    """
    st.session_state.timing_logs.append(log_entry)