"""
訓練模式基礎類別模組

定義所有訓練模式的抽象基礎類別 TrainingMode。
提供統一的遊戲循環、倒數計時、結果顯示等共用功能。
所有具體的訓練模式都應繼承此類別並實作抽象方法。
"""

import pygame
import time
from abc import ABC, abstractmethod
from typing import Dict, Optional

from config import ModeConfig, WHITE, BLACK
from record import Recorder
from ui.results_screen import ResultsScreen


class TrainingMode(ABC):
    """
    訓練模式抽象基礎類別
    
    定義所有訓練模式的共同介面和行為。
    子類別必須實作 update()、render()、handle_event() 方法。
    
    Attributes:
        screen: pygame 螢幕表面
        config: 模式配置物件
        recorder: 記錄器物件
        running: 遊戲是否正在運行
        start_time: 遊戲開始時間戳
        clock: pygame 時鐘物件
    """
    
    def __init__(self, screen: pygame.Surface, config: ModeConfig, recorder: Recorder):
        """
        初始化訓練模式
        
        Args:
            screen: pygame 螢幕表面
            config: 模式配置
            recorder: 記錄器
        """
        self.screen = screen
        self.config = config
        self.recorder = recorder
        self.running = False
        self.start_time = 0.0
        self.clock = pygame.time.Clock()
        
    def run(self) -> tuple[Dict, Optional[str]]:
        """
        執行訓練模式
        
        Returns:
            (統計數據字典, 使用者選擇: "menu" 或 "retry" 或 None)
        """
        # 顯示倒數計時
        self.show_countdown()
        
        # 初始化
        self.running = True
        self.start_time = time.time()
        self.recorder.start_time = self.start_time
        
        # 主遊戲循環
        while self.running:
            dt = self.clock.tick(self.config.fps) / 1000.0  # 轉換為秒
            
            # 處理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    pygame.quit()
                    return self.recorder.get_statistics(), None
                
                try:
                    self.handle_event(event)
                except Exception as e:
                    print(f"Error handling event: {e}")
            
            # 更新遊戲狀態
            try:
                self.update(dt)
            except Exception as e:
                print(f"Error updating game state: {e}")
            
            # 檢查遊戲是否結束
            if self.is_game_over():
                self.running = False
            
            # 渲染
            self.screen.fill(WHITE)
            try:
                self.render()
            except Exception as e:
                print(f"Error rendering: {e}")
            
            pygame.display.flip()
        
        # 記錄結束時間
        self.recorder.end_time = time.time()
        
        # 顯示結果並獲取使用者選擇
        user_choice = self.show_results()
        
        return self.recorder.get_statistics(), user_choice
    
    @abstractmethod
    def update(self, dt: float) -> None:
        """
        更新遊戲狀態（子類別必須實作）
        
        Args:
            dt: 時間增量（秒）
        """
        pass
    
    @abstractmethod
    def render(self) -> None:
        """渲染遊戲畫面（子類別必須實作）"""
        pass
    
    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> None:
        """
        處理事件（子類別必須實作）
        
        Args:
            event: pygame 事件
        """
        pass
    
    def show_countdown(self) -> None:
        """
        顯示倒數計時
        
        使用 ModeConfig 中的 countdown_duration 參數來控制倒數時間。
        顯示統一的倒數計時視覺效果，確保所有訓練模式的體驗一致。
        """
        # 使用 Arial 字體以保持與原始實作的一致性
        font = pygame.font.SysFont("Arial", 72, bold=True)
        small_font = pygame.font.SysFont("Arial", 36, bold=True)
        
        for i in range(self.config.countdown_duration, 0, -1):
            self.screen.fill(WHITE)
            
            # 顯示倒數數字（中心位置）
            countdown_text = font.render(str(i), True, BLACK)
            countdown_rect = countdown_text.get_rect(
                center=(self.config.width // 2, self.config.height // 2)
            )
            self.screen.blit(countdown_text, countdown_rect)
            
            # 顯示 "Get Ready!" 提示（數字下方）
            tip_text = small_font.render("Get Ready!", True, BLACK)
            tip_rect = tip_text.get_rect(
                center=(self.config.width // 2, self.config.height // 2 + 100)
            )
            self.screen.blit(tip_text, tip_rect)
            
            pygame.display.flip()
            
            # 等待 1 秒，同時處理事件避免無響應
            start = time.time()
            while time.time() - start < 1.0:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return
                pygame.time.wait(10)
    
    def show_results(self) -> Optional[str]:
        """
        顯示結果畫面
        
        Returns:
            使用者選擇: "menu" 返回主選單, "retry" 重新開始
        """
        stats = self.recorder.get_statistics()
        results_screen = ResultsScreen(self.screen)
        return results_screen.show(stats)
    
    def is_game_over(self) -> bool:
        """
        檢查遊戲是否結束
        
        Returns:
            如果遊戲結束返回 True
        """
        elapsed_time = time.time() - self.start_time
        return elapsed_time >= self.config.game_duration
