"""
Tracking 訓練模式模組

實作追蹤移動目標訓練模式。
目標會在螢幕上持續移動，玩家需要保持游標在目標上。
系統會記錄追蹤時間和準確度。
"""

import pygame
import random
import math
from typing import Optional

from modes.base import TrainingMode
from entities.target import MovingTarget
from config import TrackingConfig, BLACK, GREEN, RED
from record import Recorder


class TrackingMode(TrainingMode):
    """
    Tracking 訓練模式 - 追蹤移動目標
    
    訓練持續追蹤移動目標的能力。
    目標會在螢幕上移動並在邊界反彈，玩家需要保持游標在目標上。
    
    Attributes:
        target: 移動目標物件
        tracking_time: 當前追蹤時間
        total_tracking_time: 總追蹤時間
    """
    
    def __init__(self, screen: pygame.Surface, config: TrackingConfig, recorder: Recorder):
        """
        初始化 Tracking 模式
        
        Args:
            screen: pygame 螢幕表面
            config: Tracking 模式配置
            recorder: 記錄器
        """
        super().__init__(screen, config, recorder)
        self.config: TrackingConfig = config
        self.target: Optional[MovingTarget] = None
        self.tracking_time: float = 0.0
        self.total_tracking_time: float = 0.0
        
        # 設定記錄器模式名稱
        self.recorder.mode_name = "Tracking"
        
        # 生成初始目標
        self._spawn_target()
    
    def _spawn_target(self) -> None:
        """生成移動目標"""
        # 在螢幕中央區域生成目標，避免太靠近邊緣
        margin = 100
        x = random.randint(margin, self.config.width - margin)
        y = random.randint(margin, self.config.height - margin)
        
        # 生成隨機速度方向
        angle = random.uniform(0, 2 * math.pi)
        speed = self.config.target_speed
        vx = speed * math.cos(angle)
        vy = speed * math.sin(angle)
        
        self.target = MovingTarget(
            x, y,
            self.config.target_radius,
            self.config.target_color,
            vx, vy
        )
    
    def check_tracking(self) -> bool:
        """
        檢測游標是否在目標上
        
        Returns:
            如果游標在目標追蹤範圍內返回 True
        """
        if self.target is None:
            return False
        
        # 獲取滑鼠位置
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        # 計算滑鼠到目標中心的距離
        distance = self.target.distance_from_center(mouse_x, mouse_y)
        
        # 檢查是否在追蹤閾值內
        return distance <= self.config.tracking_threshold
    
    def update(self, dt: float) -> None:
        """
        更新遊戲狀態
        
        Args:
            dt: 時間增量（秒）
        """
        if self.target is None:
            return
        
        # 更新目標位置
        self.target.update(dt)
        
        # 處理邊界反彈
        self.target.bounce_off_walls(self.config.width, self.config.height)
        
        # 檢查是否正在追蹤
        is_tracking = self.check_tracking()
        
        # 記錄追蹤幀
        self.recorder.record_tracking_frame(is_tracking)
        
        # 累計追蹤時間
        if is_tracking:
            self.tracking_time += dt
            self.total_tracking_time += dt
    
    def render(self) -> None:
        """渲染遊戲畫面"""
        if self.target is None:
            return
        
        # 繪製目標
        self.target.draw(self.screen)
        
        # 獲取滑鼠位置
        mouse_x, mouse_y = pygame.mouse.get_pos()
        
        # 繪製追蹤範圍圓圈（半透明）
        tracking_surface = pygame.Surface((self.config.width, self.config.height), pygame.SRCALPHA)
        pygame.draw.circle(
            tracking_surface,
            (*self.config.target_color, 50),  # 半透明
            (int(self.target.x), int(self.target.y)),
            self.config.tracking_threshold,
            2
        )
        self.screen.blit(tracking_surface, (0, 0))
        
        # 繪製游標指示器
        is_tracking = self.check_tracking()
        cursor_color = GREEN if is_tracking else RED
        pygame.draw.circle(self.screen, cursor_color, (mouse_x, mouse_y), 5)
        pygame.draw.circle(self.screen, cursor_color, (mouse_x, mouse_y), 8, 2)
        
        # 顯示即時追蹤準確度
        font = pygame.font.Font(None, 36)
        accuracy = self.recorder.tracking_accuracy
        accuracy_text = font.render(f"Tracking Accuracy: {accuracy:.1f}%", True, BLACK)
        self.screen.blit(accuracy_text, (20, 20))
        
        # 顯示追蹤時間
        tracking_text = font.render(f"Tracking Time: {self.total_tracking_time:.1f}s", True, BLACK)
        self.screen.blit(tracking_text, (20, 60))
        
        # 顯示剩餘時間
        import time
        elapsed = time.time() - self.start_time
        remaining = max(0, self.config.game_duration - elapsed)
        time_text = font.render(f"Time: {remaining:.1f}s", True, BLACK)
        time_rect = time_text.get_rect(topright=(self.config.width - 20, 20))
        self.screen.blit(time_text, time_rect)
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """
        處理事件
        
        Args:
            event: pygame 事件
        """
        # Tracking 模式不需要處理點擊事件
        # 只需要追蹤滑鼠位置即可
        pass
