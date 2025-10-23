"""
ユーザーインタラクション時間計測ユーティリティ
"""
from datetime import datetime
from typing import Dict, Any
import time


class InteractionTimer:
    """ユーザーインタラクションの時間を計測するクラス"""

    def __init__(self):
        self.start_time = None
        self.end_time = None
        self.interaction_type = None

    def start(self, interaction_type: str):
        """
        計測を開始

        Args:
            interaction_type: インタラクションのタイプ (例: 'upload', 'click', 'axis_change')
        """
        self.start_time = time.time()
        self.interaction_type = interaction_type

    def stop(self, additional_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        計測を停止し、結果を返す

        Args:
            additional_data: ログに追加するデータ

        Returns:
            計測結果の辞書
        """
        self.end_time = time.time()

        if self.start_time is None:
            return {}

        duration_ms = (self.end_time - self.start_time) * 1000

        result = {
            'timestamp': datetime.now().isoformat(),
            'interaction_type': self.interaction_type,
            'start_time': datetime.fromtimestamp(self.start_time).isoformat(),
            'end_time': datetime.fromtimestamp(self.end_time).isoformat(),
            'duration_ms': round(duration_ms, 2)
        }

        if additional_data:
            result['data'] = additional_data

        # リセット
        self.start_time = None
        self.end_time = None
        self.interaction_type = None

        return result


def create_timing_log(interaction_type: str, duration_ms: float, **kwargs) -> Dict[str, Any]:
    """
    タイミングログを作成

    Args:
        interaction_type: インタラクションのタイプ
        duration_ms: 所要時間（ミリ秒）
        **kwargs: 追加データ

    Returns:
        ログエントリの辞書
    """
    log_entry = {
        'timestamp': datetime.now().isoformat(),
        'interaction_type': interaction_type,
        'duration_ms': round(duration_ms, 2)
    }

    if kwargs:
        log_entry['data'] = kwargs

    return log_entry


class TimerContext:
    """コンテキストマネージャーとして使用できるタイマー"""

    def __init__(self, interaction_type: str):
        self.interaction_type = interaction_type
        self.start_time = None
        self.duration_ms = None

    def __enter__(self):
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        end_time = time.time()
        self.duration_ms = (end_time - self.start_time) * 1000
        return False

    def get_log(self, **additional_data) -> Dict[str, Any]:
        """
        ログエントリを取得

        Args:
            **additional_data: 追加データ

        Returns:
            ログエントリの辞書
        """
        return create_timing_log(
            self.interaction_type,
            self.duration_ms,
            **additional_data
        )