"""
Reaction 訓練模式模組

實作反應速度測試訓練模式。
目標在隨機延遲後出現，玩家需要盡快點擊。
系統會記錄每次的反應時間並計算平均值。
"""

import pygame
import random
import time
from typing import Optional

from modes.base import TrainingMode
from entities.target import Target
from config import ReactionConfig, BLACK
from record import Recorder


class ReactionMode(TrainingMode):
    """
    Reaction 訓練模式 - 測試反應速度
    
    訓練快速反應能力。
    目標在隨機延遲後出現，玩家需要盡快點擊。
    完成指定次數的試驗後結束。
    
    Attributes:
        target: 當前目標物件
        target_spawn_time: 目標出現時間戳
        waiting_for_spawn: 是否正在等待目標出現
        next_spawn_time: 下次目標出現時間
        trials_completed: 已完成的試驗次數
        last_reaction_time: 上次反應時間
    """
    
    def __init__(self, screen: pygame.Surface, config: ReactionConfig, recorder: Recorder):
        """
        初始化 Reaction 訓練模式
        
        Args:
            screen: pygame 螢幕表面
            config: Reaction 模式配置
            recorder: 記錄器
        """
        super().__init__(screen, config, recorder)
        self.config: ReactionConfig = config  # 類型提示
        self.recorder.mode_name = "Reaction"
        
        # Reaction 模式特定屬性
        self.target: Optional[Target] = None
        self.target_spawn_time: float = 0.0
        self.waiting_for_spawn: bool = True
        self.next_spawn_time: float = 0.0
        self.trials_completed: int = 0
        self.last_reaction_time: Optional[float] = None
        
        # 字體
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 36)
        
        # 排程第一個目標
        self.schedule_next_target()
    
    def schedule_next_target(self) -> None:
        """在隨機延遲後排程下一個目標"""
        # 計算隨機延遲
        delay = random.uniform(self.config.min_delay, self.config.max_delay)
        self.next_spawn_time = time.time() + delay
        self.waiting_for_spawn = True
        self.target = None
    
    def spawn_target(self) -> None:
        """生成新目標"""
        # 隨機位置，確保不會太靠近邊緣
        margin = 50
        x = random.randint(margin, self.config.width - margin)
        y = random.randint(margin, self.config.height - margin)
        
        # 建立目標
        self.target = Target(x, y, self.config.target_radius, self.config.target_color)
        self.target_spawn_time = time.time()
        self.waiting_for_spawn = False
        
        # 增加目標計數
        self.recorder.target_count += 1
    
    def update(self, dt: float) -> None:
        """
        更新遊戲狀態
        
        Args:
            dt: 時間增量（秒）
        """
        # 檢查是否該生成目標
        if self.waiting_for_spawn and time.time() >= self.next_spawn_time:
            self.spawn_target()
    
    def render(self) -> None:
        """渲染遊戲畫面"""
        # 繪製目標（如果存在）
        if self.target:
            self.target.draw(self.screen)
        
        # 顯示試驗進度
        trials_text = self.font.render(
            f"Trial: {self.trials_completed} / {self.config.num_trials}",
            True,
            BLACK
        )
        self.screen.blit(trials_text, (20, 20))
        
        # 顯示上一次反應時間
        if self.last_reaction_time is not None:
            reaction_text = self.small_font.render(
                f"Last Reaction: {self.last_reaction_time:.0f}ms",
                True,
                BLACK
            )
            self.screen.blit(reaction_text, (20, 80))
        
        # 顯示平均反應時間
        if len(self.recorder.reaction_times) > 0:
            avg_reaction = self.recorder.get_average_reaction_time()
            avg_text = self.small_font.render(
                f"Average: {avg_reaction:.0f}ms",
                True,
                BLACK
            )
            self.screen.blit(avg_text, (20, 130))
        
        # 如果正在等待目標出現，顯示提示
        if self.waiting_for_spawn:
            hint_text = self.small_font.render(
                "Wait for the target...",
                True,
                BLACK
            )
            hint_rect = hint_text.get_rect(center=(self.config.width // 2, self.config.height // 2))
            self.screen.blit(hint_text, hint_rect)
    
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
                # 計算反應時間（點擊時間 - 出現時間）
                click_time = time.time()
                reaction_time = click_time - self.target_spawn_time
                
                # 記錄命中和反應時間
                self.recorder.record_hit(reaction_time)
                self.last_reaction_time = reaction_time * 1000  # 轉換為毫秒
                
                # 完成一次試驗
                self.trials_completed += 1
                
                # 排程下一個目標
                if self.trials_completed < self.config.num_trials:
                    self.schedule_next_target()
    
    def is_game_over(self) -> bool:
        """
        檢查遊戲是否結束
        
        Returns:
            如果遊戲結束返回 True
        """
        # Reaction 模式根據試驗數量結束，而不是時間
        return self.trials_completed >= self.config.num_trials
