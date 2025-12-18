"""
結果顯示畫面模組

訓練結束後顯示統計結果。
提供返回主選單和重試選項。
根據不同訓練模式顯示對應的統計數據。
"""

import pygame
from typing import Dict, Optional
from config import WHITE, BLACK, GREEN, RED


class ResultsScreen:
    """
    結果顯示畫面
    顯示訓練結束後的統計數據並提供返回選單或重試選項
    """
    
    def __init__(self, screen: pygame.Surface):
        """
        初始化結果畫面
        
        Args:
            screen: pygame 顯示表面
        """
        self.screen = screen
        self.width = screen.get_width()
        self.height = screen.get_height()
        
        # 字體設置
        self.title_font = pygame.font.Font(None, 72)
        self.stat_font = pygame.font.Font(None, 42)
        self.button_font = pygame.font.Font(None, 36)
        
        # 按鈕設置
        button_width = 200
        button_height = 60
        button_spacing = 40
        button_y = self.height - 120
        
        # 返回主選單按鈕
        self.menu_button = pygame.Rect(
            self.width // 2 - button_width - button_spacing // 2,
            button_y,
            button_width,
            button_height
        )
        
        # 重新開始按鈕
        self.retry_button = pygame.Rect(
            self.width // 2 + button_spacing // 2,
            button_y,
            button_width,
            button_height
        )
    
    def show(self, stats: Dict) -> str:
        """
        顯示結果畫面並處理使用者選擇
        
        Args:
            stats: 統計數據字典
            
        Returns:
            "menu" 返回主選單，"retry" 重新開始
        """
        clock = pygame.time.Clock()
        running = True
        
        while running:
            self.render(stats)
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return "menu"
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    result = self.handle_click(event.pos)
                    if result:
                        return result
                
                # 支援鍵盤快捷鍵
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return "menu"
                    if event.key == pygame.K_r:
                        return "retry"
            
            pygame.display.flip()
            clock.tick(60)
        
        return "menu"
    
    def render(self, stats: Dict):
        """
        渲染結果畫面
        
        Args:
            stats: 統計數據字典
        """
        self.screen.fill(WHITE)
        
        # 繪製標題
        title_text = self.title_font.render("Training Complete!", True, GREEN)
        title_rect = title_text.get_rect(center=(self.width // 2, 80))
        self.screen.blit(title_text, title_rect)
        
        # 顯示模式名稱（如果有）
        if stats.get('mode_name'):
            mode_text = self.stat_font.render(f"Mode: {stats['mode_name']}", True, BLACK)
            mode_rect = mode_text.get_rect(center=(self.width // 2, 150))
            self.screen.blit(mode_text, mode_rect)
            y_offset = 220
        else:
            y_offset = 180
        
        # 顯示基礎統計
        line_height = 55
        
        # 準確率
        accuracy = stats.get('accuracy', 0)
        accuracy_color = GREEN if accuracy >= 70 else (ORANGE if accuracy >= 50 else RED)
        accuracy_text = self.stat_font.render(f"Accuracy: {accuracy:.1f}%", True, accuracy_color)
        accuracy_rect = accuracy_text.get_rect(center=(self.width // 2, y_offset))
        self.screen.blit(accuracy_text, accuracy_rect)
        y_offset += line_height
        
        # 命中數 / 總目標數
        hits_text = self.stat_font.render(
            f"Hits: {stats.get('hit_count', 0)} / {stats.get('target_count', 0)}", 
            True, BLACK
        )
        hits_rect = hits_text.get_rect(center=(self.width // 2, y_offset))
        self.screen.blit(hits_text, hits_rect)
        y_offset += line_height
        
        # 持續時間
        duration_text = self.stat_font.render(
            f"Duration: {stats.get('duration', 0):.1f}s", 
            True, BLACK
        )
        duration_rect = duration_text.get_rect(center=(self.width // 2, y_offset))
        self.screen.blit(duration_text, duration_rect)
        y_offset += line_height
        
        # 顯示模式特定統計
        y_offset = self._render_mode_specific_stats(stats, y_offset, line_height)
        
        # 繪製按鈕
        self._render_buttons()
    
    def _render_mode_specific_stats(self, stats: Dict, y_offset: int, line_height: int) -> int:
        """
        渲染模式特定的統計數據
        
        Args:
            stats: 統計數據字典
            y_offset: 當前 Y 偏移量
            line_height: 行高
            
        Returns:
            更新後的 Y 偏移量
        """
        # 平均反應時間
        if 'average_reaction_time' in stats:
            reaction_time = stats['average_reaction_time']
            reaction_color = GREEN if reaction_time < 300 else (ORANGE if reaction_time < 500 else RED)
            reaction_text = self.stat_font.render(
                f"Avg Reaction: {reaction_time:.0f}ms", 
                True, reaction_color
            )
            reaction_rect = reaction_text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(reaction_text, reaction_rect)
            y_offset += line_height
        
        # 追蹤準確度
        if 'tracking_accuracy' in stats:
            tracking = stats['tracking_accuracy']
            tracking_color = GREEN if tracking >= 70 else (ORANGE if tracking >= 50 else RED)
            tracking_text = self.stat_font.render(
                f"Tracking: {tracking:.1f}%", 
                True, tracking_color
            )
            tracking_rect = tracking_text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(tracking_text, tracking_rect)
            y_offset += line_height
        
        # 精準度分數
        if 'average_precision' in stats:
            precision = stats['average_precision']
            precision_color = GREEN if precision >= 70 else (ORANGE if precision >= 50 else RED)
            precision_text = self.stat_font.render(
                f"Precision: {precision:.1f}%", 
                True, precision_color
            )
            precision_rect = precision_text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(precision_text, precision_rect)
            y_offset += line_height
        
        # 平均切換時間
        if 'average_switch_time' in stats:
            switch_time = stats['average_switch_time']
            switch_color = GREEN if switch_time < 500 else (ORANGE if switch_time < 800 else RED)
            switch_text = self.stat_font.render(
                f"Avg Switch: {switch_time:.0f}ms", 
                True, switch_color
            )
            switch_rect = switch_text.get_rect(center=(self.width // 2, y_offset))
            self.screen.blit(switch_text, switch_rect)
            y_offset += line_height
        
        return y_offset
    
    def _render_buttons(self):
        """渲染按鈕"""
        mouse_pos = pygame.mouse.get_pos()
        
        # 返回主選單按鈕
        menu_hovered = self.menu_button.collidepoint(mouse_pos)
        menu_color = (180, 180, 180) if menu_hovered else (220, 220, 220)
        pygame.draw.rect(self.screen, menu_color, self.menu_button)
        pygame.draw.rect(self.screen, BLACK, self.menu_button, 3)
        
        menu_text = self.button_font.render("Main Menu", True, BLACK)
        menu_rect = menu_text.get_rect(center=self.menu_button.center)
        self.screen.blit(menu_text, menu_rect)
        
        # 重新開始按鈕
        retry_hovered = self.retry_button.collidepoint(mouse_pos)
        retry_color = (150, 220, 150) if retry_hovered else (180, 240, 180)
        pygame.draw.rect(self.screen, retry_color, self.retry_button)
        pygame.draw.rect(self.screen, BLACK, self.retry_button, 3)
        
        retry_text = self.button_font.render("Retry", True, BLACK)
        retry_rect = retry_text.get_rect(center=self.retry_button.center)
        self.screen.blit(retry_text, retry_rect)
        
        # 顯示鍵盤快捷鍵提示
        hint_font = pygame.font.Font(None, 24)
        hint_text = hint_font.render("ESC: Menu  |  R: Retry", True, (100, 100, 100))
        hint_rect = hint_text.get_rect(center=(self.width // 2, self.height - 40))
        self.screen.blit(hint_text, hint_rect)
    
    def handle_click(self, pos: tuple) -> Optional[str]:
        """
        處理點擊事件
        
        Args:
            pos: 點擊位置 (x, y)
            
        Returns:
            "menu" 或 "retry"，如果沒有點擊按鈕則返回 None
        """
        if self.menu_button.collidepoint(pos):
            return "menu"
        
        if self.retry_button.collidepoint(pos):
            return "retry"
        
        return None


# 為了向後相容，定義 ORANGE 顏色（如果 config.py 中沒有）
try:
    from config import ORANGE
except ImportError:
    ORANGE = (255, 165, 0)
