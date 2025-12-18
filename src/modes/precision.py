"""
Precision 訓練模式模組

實作精準瞄準訓練模式。
使用較小的目標測試精確度，點擊位置越接近中心分數越高。
中心區域命中會獲得額外獎勵分數。
"""

import pygame
import random
import time
from typing import Optional

from modes.base import TrainingMode
from entities.target import Target
from config import PrecisionConfig, BLACK, GREEN, RED
from record import Recorder


class PrecisionMode(TrainingMode):
    """
    Precision 訓練模式 - 精確瞄準小目標
    
    訓練精確瞄準能力。
    使用較小的目標，點擊位置越接近中心分數越高。
    中心區域命中會獲得額外獎勵。
    
    Attributes:
        target: 當前目標物件
        last_hit_precision: 上次命中的精準度
        last_hit_time: 上次命中時間戳
        hit_feedback_duration: 命中反饋顯示時間
        last_hit_pos: 上次命中位置
    """
    
    def __init__(self, screen: pygame.Surface, config: PrecisionConfig, recorder: Recorder):
        """
        初始化 Precision 訓練模式
        
        Args:
            screen: pygame 螢幕表面
            config: Precision 模式配置
            recorder: 記錄器
        """
        super().__init__(screen, config, recorder)
        self.config: PrecisionConfig = config  # 類型提示
        self.recorder.mode_name = "Precision"
        
        # Precision 模式特定屬性
        self.target: Optional[Target] = None
        self.last_hit_precision: Optional[float] = None
        self.last_hit_time: float = 0.0
        self.hit_feedback_duration: float = 0.5  # 顯示命中反饋的時間
        self.last_hit_pos: Optional[tuple] = None
        
        # 字體
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 36)
        
        # 生成第一個目標
        self.spawn_target()
    
    def spawn_target(self) -> None:
        """生成新的小目標"""
        # 生成隨機半徑（較小）
        radius = random.randint(self.config.min_radius, self.config.max_radius)
        
        # 隨機位置，確保不會太靠近邊緣
        margin = 50
        x = random.randint(margin, self.config.width - margin)
        y = random.randint(margin, self.config.height - margin)
        
        # 建立目標
        self.target = Target(x, y, radius, self.config.target_color)
        
        # 增加目標計數
        self.recorder.target_count += 1
    
    def calculate_precision(self, hit_x: int, hit_y: int) -> float:
        """
        計算點擊位置的精準度
        
        Args:
            hit_x: 點擊的 X 座標
            hit_y: 點擊的 Y 座標
            
        Returns:
            精準度分數（0-100），距離中心越近分數越高
        """
        if not self.target:
            return 0.0
        
        # 計算距離中心的距離
        distance = self.target.distance_from_center(hit_x, hit_y)
        
        # 計算精準度分數
        # 如果在目標內，分數基於距離中心的比例
        if distance <= self.target.radius:
            precision = max(0, (1 - distance / self.target.radius) * 100)
            
            # 中心命中獎勵
            center_threshold = self.target.radius * self.config.center_bonus_threshold
            if distance <= center_threshold:
                # 在中心區域，給予額外獎勵
                bonus = 10  # 額外 10 分
                precision = min(100, precision + bonus)
            
            return precision
        else:
            return 0.0
    
    def update(self, dt: float) -> None:
        """
        更新遊戲狀態
        
        Args:
            dt: 時間增量（秒）
        """
        # Precision 模式不需要特殊的更新邏輯
        # 目標不會自動消失，只有被點擊後才會生成新目標
        pass
    
    def render(self) -> None:
        """渲染遊戲畫面"""
        # 繪製目標
        if self.target:
            self.target.draw(self.screen)
            
            # 繪製中心獎勵區域（半透明圓圈）
            center_radius = int(self.target.radius * self.config.center_bonus_threshold)
            center_surface = pygame.Surface((center_radius * 2, center_radius * 2), pygame.SRCALPHA)
            pygame.draw.circle(center_surface, (255, 255, 0, 80), (center_radius, center_radius), center_radius)
            self.screen.blit(center_surface, (int(self.target.x - center_radius), int(self.target.y - center_radius)))
        
        # 顯示命中反饋
        if self.last_hit_precision is not None and time.time() - self.last_hit_time < self.hit_feedback_duration:
            # 根據精準度選擇顏色
            if self.last_hit_precision >= 90:
                feedback_color = GREEN
                feedback_text = "Perfect!"
            elif self.last_hit_precision >= 70:
                feedback_color = (0, 200, 0)
                feedback_text = "Great!"
            elif self.last_hit_precision >= 50:
                feedback_color = (200, 200, 0)
                feedback_text = "Good"
            else:
                feedback_color = (200, 100, 0)
                feedback_text = "OK"
            
            # 顯示精準度分數
            precision_text = self.font.render(f"{self.last_hit_precision:.1f}%", True, feedback_color)
            feedback_label = self.small_font.render(feedback_text, True, feedback_color)
            
            if self.last_hit_pos:
                # 在點擊位置附近顯示
                self.screen.blit(precision_text, (self.last_hit_pos[0] + 30, self.last_hit_pos[1] - 40))
                self.screen.blit(feedback_label, (self.last_hit_pos[0] + 30, self.last_hit_pos[1] - 10))
        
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
        
        # 顯示平均精準度
        if len(self.recorder.precision_scores) > 0:
            avg_precision = sum(self.recorder.precision_scores) / len(self.recorder.precision_scores)
            precision_display = self.font.render(
                f"Avg Precision: {avg_precision:.1f}%",
                True,
                BLACK
            )
            self.screen.blit(precision_display, (20, 120))
    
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
                # 計算精準度
                precision = self.calculate_precision(mouse_x, mouse_y)
                
                # 記錄命中和精準度
                distance = self.target.distance_from_center(mouse_x, mouse_y)
                self.recorder.record_hit()
                self.recorder.record_precision(distance, self.target.radius)
                
                # 保存命中反饋信息
                self.last_hit_precision = precision
                self.last_hit_time = time.time()
                self.last_hit_pos = (mouse_x, mouse_y)
                
                # 生成新目標
                self.spawn_target()
