"""
遊戲配置模組

定義所有訓練模式的配置類別和顏色常數。
每個訓練模式都有專屬的配置類別，繼承自 ModeConfig 基礎類別。
"""

from dataclasses import dataclass

# 顏色常數定義
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (255, 0, 255)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
LIGHT_BLUE = (173, 216, 230)


@dataclass
class GameConfig:
    """
    遊戲配置類（舊版，保留以向後相容）
    
    Attributes:
        WIDTH: 螢幕寬度
        HEIGHT: 螢幕高度
        FPS: 每秒幀數
        game_duration: 遊戲持續時間（秒）
        target_lifetime: 目標存在時間（秒）
        target_color: 目標顏色
    """
    WIDTH: int = 1200
    HEIGHT: int = 800
    FPS: int = 60
    game_duration: int = 30
    target_lifetime: float = 2.0
    target_color: tuple = RED


@dataclass
class ModeConfig:
    """
    所有訓練模式的基礎配置類別
    
    所有訓練模式配置都應繼承此類別。
    
    Attributes:
        width: 螢幕寬度（像素）
        height: 螢幕高度（像素）
        fps: 每秒幀數
        game_duration: 遊戲持續時間（秒）
        countdown_duration: 倒數計時持續時間（秒）
    """
    width: int = 1200
    height: int = 800
    fps: int = 60
    game_duration: int = 30
    countdown_duration: int = 3


@dataclass
class FlickConfig(ModeConfig):
    """
    Flick 訓練模式配置
    
    快速點擊訓練模式，目標在中心和隨機位置交替出現。
    
    Attributes:
        target_lifetime: 目標存在時間（秒），超時自動消失
        target_color: 目標顏色
        min_radius: 目標最小半徑（像素）
        max_radius: 目標最大半徑（像素）
        alternate_center: 是否在中心和隨機位置交替
    """
    target_lifetime: float = 1.0
    target_color: tuple = RED
    min_radius: int = 10
    max_radius: int = 40
    alternate_center: bool = True


@dataclass
class TrackingConfig(ModeConfig):
    """
    Tracking 訓練模式配置
    
    追蹤移動目標訓練模式，測試持續追蹤能力。
    
    Attributes:
        target_speed: 目標移動速度（像素/秒）
        target_radius: 目標半徑（像素）
        target_color: 目標顏色
        tracking_threshold: 追蹤判定距離（像素），游標在此距離內算追蹤成功
    """
    target_speed: int = 200
    target_radius: int = 30
    target_color: tuple = BLUE
    tracking_threshold: int = 50


@dataclass
class SwitchingConfig(ModeConfig):
    """
    Switching 訓練模式配置
    
    多目標切換訓練模式，測試快速切換目標的能力。
    
    Attributes:
        num_targets: 同時顯示的目標數量
        target_radius: 目標半徑（像素）
        active_color: 活躍目標顏色
        inactive_color: 非活躍目標顏色
    """
    num_targets: int = 4
    target_radius: int = 35
    active_color: tuple = RED
    inactive_color: tuple = (150, 150, 150)


@dataclass
class PrecisionConfig(ModeConfig):
    """
    Precision 訓練模式配置
    
    精準瞄準訓練模式，使用較小目標測試精確度。
    
    Attributes:
        min_radius: 目標最小半徑（像素）
        max_radius: 目標最大半徑（像素）
        target_color: 目標顏色
        center_bonus_threshold: 中心獎勵區域佔半徑的比例（0-1）
    """
    min_radius: int = 15
    max_radius: int = 30
    target_color: tuple = ORANGE
    center_bonus_threshold: float = 0.3


@dataclass
class ReactionConfig(ModeConfig):
    """
    Reaction 訓練模式配置
    
    反應速度訓練模式，測試點擊反應時間。
    
    Attributes:
        target_radius: 目標半徑（像素）
        target_color: 目標顏色
        min_delay: 目標出現前最小延遲（秒）
        max_delay: 目標出現前最大延遲（秒）
        num_trials: 測試次數
    """
    target_radius: int = 40
    target_color: tuple = YELLOW
    min_delay: float = 0.5
    max_delay: float = 2.0
    num_trials: int = 10


def validate_config(config: ModeConfig) -> None:
    """
    驗證配置參數
    
    Args:
        config: 模式配置物件
        
    Raises:
        ValueError: 如果配置參數無效
    """
    if config.game_duration <= 0:
        raise ValueError("game_duration must be positive")
    if config.width <= 0 or config.height <= 0:
        raise ValueError("Screen dimensions must be positive")
    if config.fps <= 0:
        raise ValueError("FPS must be positive")
    if config.countdown_duration < 0:
        raise ValueError("countdown_duration must be non-negative")