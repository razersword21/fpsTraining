"""
訓練模式模組

包含所有訓練模式的實作。
所有模式都繼承自 base.TrainingMode 基礎類別。
"""

from .base import TrainingMode
from .flick import FlickMode
from .tracking import TrackingMode
from .switching import SwitchingMode
from .precision import PrecisionMode
from .reaction import ReactionMode

__all__ = [
    'TrainingMode',
    'FlickMode',
    'TrackingMode',
    'SwitchingMode',
    'PrecisionMode',
    'ReactionMode',
]
