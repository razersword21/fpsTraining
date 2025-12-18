"""
Switching 訓練模式模組

實作多目標切換訓練模式。
同時顯示多個目標，其中一個為活躍目標。
玩家需要快速點擊活躍目標，系統會記錄切換時間。
"""

import pygame
import random
import time
from typing import List

from modes.base import TrainingMode
from entities.target import Target
from config import SwitchingConfig, BLACK
from record import Recorder


class SwitchingMode(TrainingMode):
    """
    Switching 訓練模式 - 在多個目標間快速切換
    
    訓練快速切換目標的能力。
    同時顯示多個目標，活躍目標以不同顏色標示。
    玩家點擊活躍目標後，系統會隨機選擇下一個活躍目標。
    
    Attributes:
        targets: 目標列表
        active_target_index: 活躍目標索引
        last_switch_time: 上次切換時間戳
    """
    
    def __init__(self, screen: pygame.Surface, config: SwitchingConfig, recorder: Recorder):
        """
        初始化 Switching 訓練模式
        
        Args:
            screen: pygame 螢幕表面
            config: Switching 模式配置
            recorder: 記錄器
        """
        super().__init__(screen, config, recorder)
        self.config: SwitchingConfig = config  # 類型提示
        self.recorder.mode_name = "Switching"
        
        # Switching 模式特定屬性
        self.targets: List[Target] = []
        self.active_target_index: int = 0
        self.last_switch_time: float = 0.0
        
        # 字體
        self.font = pygame.font.Font(None, 48)
        
        # 生成多個目標
        self._spawn_targets()
        
        # 記錄開始時間
        self.last_switch_time = time.time()
    
    def _spawn_targets(self) -> None:
        """生成多個目標"""
        # 清空現有目標
        self.targets = []
        
        # 計算目標位置，確保它們不會重疊且分布均勻
        margin = 100
        min_distance = self.config.target_radius * 3  # 目標之間的最小距離
        
        attempts = 0
        max_attempts = 100
        
        while len(self.targets) < self.config.num_targets and attempts < max_attempts:
            # 生成隨機位置
            x = random.randint(margin, self.config.width - margin)
            y = random.randint(margin, self.config.height - margin)
            
            # 檢查是否與現有目標重疊
            valid_position = True
            for existing_target in self.targets:
                distance = ((x - existing_target.x) ** 2 + (y - existing_target.y) ** 2) ** 0.5
                if distance < min_distance:
                    valid_position = False
                    break
            
            if valid_position:
                # 建立目標（初始顏色為非活躍顏色）
                target = Target(x, y, self.config.target_radius, self.config.inactive_color)
                target.is_active = False
                self.targets.append(target)
            
            attempts += 1
        
        # 如果無法生成足夠的目標，使用網格佈局
        if len(self.targets) < self.config.num_targets:
            self.targets = []
            self._spawn_targets_grid()
        
        # 激活第一個目標
        if self.targets:
            self.activate_next_target()
    
    def _spawn_targets_grid(self) -> None:
        """使用網格佈局生成目標（備用方案）"""
        # 計算網格大小
        cols = int(self.config.num_targets ** 0.5) + 1
        rows = (self.config.num_targets + cols - 1) // cols
        
        # 計算間距
        x_spacing = (self.config.width - 200) // (cols + 1)
        y_spacing = (self.config.height - 200) // (rows + 1)
        
        # 生成目標
        for i in range(self.config.num_targets):
            row = i // cols
            col = i % cols
            
            x = 100 + (col + 1) * x_spacing
            y = 100 + (row + 1) * y_spacing
            
            target = Target(x, y, self.config.target_radius, self.config.inactive_color)
            target.is_active = False
            self.targets.append(target)
    
    def activate_next_target(self) -> None:
        """隨機選擇下一個活躍目標"""
        if not self.targets:
            return
        
        # 將當前活躍目標設為非活躍
        if 0 <= self.active_target_index < len(self.targets):
            self.targets[self.active_target_index].is_active = False
            self.targets[self.active_target_index].color = self.config.inactive_color
        
        # 隨機選擇下一個目標（不能是當前目標）
        available_indices = [i for i in range(len(self.targets)) if i != self.active_target_index]
        if available_indices:
            self.active_target_index = random.choice(available_indices)
        else:
            self.active_target_index = 0
        
        # 激活新目標
        self.targets[self.active_target_index].is_active = True
        self.targets[self.active_target_index].color = self.config.active_color
    
    def update(self, dt: float) -> None:
        """
        更新遊戲狀態
        
        Args:
            dt: 時間增量（秒）
        """
        # Switching 模式不需要在 update 中做特殊處理
        pass
    
    def render(self) -> None:
        """渲染遊戲畫面"""
        # 繪製所有目標
        for target in self.targets:
            target.draw(self.screen)
        
        # 顯示剩餘時間
        elapsed_time = time.time() - self.start_time
        remaining_time = max(0, int(self.config.game_duration - elapsed_time))
        timer_text = self.font.render(f"Remains: {remaining_time}s", True, BLACK)
        self.screen.blit(timer_text, (20, 20))
        
        # 顯示統計
        stats_text = self.font.render(
            f"Switches: {self.recorder.hit_count}",
            True,
            BLACK
        )
        self.screen.blit(stats_text, (20, 70))
        
        # 顯示平均切換時間（如果有數據）
        if len(self.recorder.switch_times) > 0:
            avg_switch = sum(self.recorder.switch_times) / len(self.recorder.switch_times) * 1000
            avg_text = self.font.render(f"Avg: {avg_switch:.0f}ms", True, BLACK)
            self.screen.blit(avg_text, (20, 120))
    
    def handle_event(self, event: pygame.event.Event) -> None:
        """
        處理事件
        
        Args:
            event: pygame 事件
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            
            # 檢查是否點中活躍目標
            if 0 <= self.active_target_index < len(self.targets):
                active_target = self.targets[self.active_target_index]
                
                if active_target.contains_point(mouse_x, mouse_y):
                    # 記錄切換時間
                    current_time = time.time()
                    switch_time = current_time - self.last_switch_time
                    self.recorder.record_switch(switch_time)
                    self.last_switch_time = current_time
                    
                    # 記錄命中
                    self.recorder.record_hit()
                    
                    # 激活下一個目標
                    self.activate_next_target()
