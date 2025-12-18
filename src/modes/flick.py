"""
Flick 訓練模式模組

實作快速點擊訓練模式。
目標在中心和隨機位置交替出現，玩家需要快速點擊目標。
目標會在指定時間後自動消失並生成新目標。
"""

import pygame
import random
import time
from typing import Optional

from modes.base import TrainingMode
from entities.target import Target
from config import FlickConfig, BLACK
from record import Recorder


class FlickMode(TrainingMode):
    """
    Flick 訓練模式 - 快速點擊目標
    
    訓練快速瞄準和點擊能力。
    目標在中心和隨機位置交替出現，玩家需要在目標消失前點擊。
    
    Attributes:
        target: 當前目標物件
        show_center: 下一個目標是否顯示在中心
        target_spawn_time: 目標生成時間戳
    """
    
    def __init__(self, screen: pygame.Surface, config: FlickConfig, recorder: Recorder):
        """
        初始化 Flick 訓練模式
        
        Args:
            screen: pygame 螢幕表面
            config: Flick 模式配置
            recorder: 記錄器
        """
        super().__init__(screen, config, recorder)
        self.config: FlickConfig = config  # 類型提示
        self.recorder.mode_name = "Flick"
        
        # Flick 模式特定屬性
        self.target: Optional[Target] = None
        self.show_center = True  # 是否顯示在中心
        self.target_spawn_time = 0.0
        
        # 字體
        self.font = pygame.font.Font(None, 48)
        
        # 生成第一個目標
        self._spawn_first_target()
    
    def _spawn_first_target(self) -> None:
        """生成第一個目標"""
        radius = random.randint(self.config.min_radius, self.config.max_radius)
        x = self.config.width // 2
        y = self.config.height // 2
        self.target = Target(x, y, radius, self.config.target_color)
        self.target_spawn_time = time.time()
        self.show_center = not self.show_center
    
    def spawn_target(self) -> None:
        """
        生成新目標（中心/隨機交替）
        
        根據 show_center 標誌決定目標位置。
        
        Args:
            count_as_new: 是否計入新目標（玩家點擊時為 True，超時時為 False）
        """
        # 生成隨機半徑
        radius = random.randint(self.config.min_radius, self.config.max_radius)
        
        # 根據 show_center 決定位置
        if self.show_center:
            x = self.config.width // 2
            y = self.config.height // 2
        else:
            # 隨機位置，確保不會太靠近邊緣
            margin = 50
            x = random.randint(margin, self.config.width - margin)
            y = random.randint(margin, self.config.height - margin)
        
        # 建立目標
        self.target = Target(x, y, radius, self.config.target_color)
        self.target_spawn_time = time.time()

        self.recorder.target_count += 1
        
        # 切換下次生成位置
        self.show_center = not self.show_center
    
    def update(self, dt: float) -> None:
        """
        更新遊戲狀態
        
        Args:
            dt: 時間增量（秒）
        """
        # 檢查目標是否超時
        if self.target and time.time() - self.target_spawn_time >= self.config.target_lifetime:
            # 目標超時（玩家沒有擊中），記錄未命中
            self.recorder.record_miss()
            # 生成新目標
            self.spawn_target()
    
    def render(self) -> None:
        """渲染遊戲畫面"""
        # 繪製目標
        if self.target:
            self.target.draw(self.screen)
        
        # 顯示剩餘時間
        elapsed_time = time.time() - self.start_time
        remaining_time = max(0, int(self.config.game_duration - elapsed_time))
        timer_text = self.font.render(f"Remains: {remaining_time}s", True, BLACK)
        self.screen.blit(timer_text, (20, 20))
        
        # 顯示統計
        stats_text = self.font.render(
            f"Hits: {self.recorder.hit_count} / {self.recorder.target_count}",
            True,
            BLACK
        )
        self.screen.blit(stats_text, (20, 70))
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """
        處理事件
        
        Args:
            event: pygame 事件
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            
            # 檢查是否點中目標
            if self.target and self.target.contains_point(mouse_x, mouse_y):
                # 記錄命中
                self.recorder.record_hit()
                
                # 生成新目標
                self.spawn_target()

            else:
                # 生成新目標
                self.spawn_target()
