"""
模式選擇器 UI 模組

提供圖形化介面讓玩家選擇訓練模式。
顯示所有可用的訓練模式卡片，包含名稱、描述和圖示。
"""

import pygame
from typing import Optional
from config import WHITE, BLACK, RED, BLUE, ORANGE, YELLOW, PURPLE


class ModeSelector:
    """
    模式選擇器 UI
    顯示所有可用的訓練模式並處理玩家選擇
    """
    
    def __init__(self, screen: pygame.Surface):
        """
        初始化模式選擇器
        
        Args:
            screen: pygame 顯示表面
        """
        self.screen = screen
        self.width = screen.get_width()
        self.height = screen.get_height()
        
        # 字體設置
        self.title_font = pygame.font.Font(None, 64)
        self.mode_font = pygame.font.Font(None, 36)
        self.desc_font = pygame.font.Font(None, 24)
        
        # 定義訓練模式資訊
        self.modes = [
            {
                'name': 'Flick',
                'display_name': 'Flick',
                'description': '快速點擊目標',
                'icon': '🎯',
                'color': RED
            },
            {
                'name': 'Tracking',
                'display_name': 'Tracking',
                'description': '追蹤移動目標',
                'icon': '➡️',
                'color': BLUE
            },
            {
                'name': 'Switching',
                'display_name': 'Switching',
                'description': '快速切換目標',
                'icon': '🔄',
                'color': PURPLE
            },
            {
                'name': 'Precision',
                'display_name': 'Precision',
                'description': '精確瞄準小目標',
                'icon': '🔍',
                'color': ORANGE
            },
            {
                'name': 'Reaction',
                'display_name': 'Reaction',
                'description': '測試反應速度',
                'icon': '⚡',
                'color': YELLOW
            }
        ]
        
        # 計算卡片佈局
        self.card_width = 200
        self.card_height = 180
        self.card_margin = 30
        self.cards_per_row = 3
        
        # 建立卡片矩形區域
        self.mode_rects = []
        self._create_card_layout()
        
        # 返回按鈕
        self.back_button = pygame.Rect(
            self.width // 2 - 100,
            self.height - 100,
            200,
            50
        )
        
        self.selected_mode = None
    
    def _create_card_layout(self):
        """建立模式卡片的佈局"""
        # 計算起始位置使卡片居中
        total_width = (self.card_width * self.cards_per_row + 
                      self.card_margin * (self.cards_per_row - 1))
        start_x = (self.width - total_width) // 2
        start_y = 150
        
        for i, mode in enumerate(self.modes):
            row = i // self.cards_per_row
            col = i % self.cards_per_row
            
            x = start_x + col * (self.card_width + self.card_margin)
            y = start_y + row * (self.card_height + self.card_margin)
            
            rect = pygame.Rect(x, y, self.card_width, self.card_height)
            self.mode_rects.append(rect)
    
    def show(self) -> Optional[str]:
        """
        顯示模式選擇器並處理事件循環
        
        Returns:
            選中的模式名稱，如果返回主選單則返回 None
        """
        clock = pygame.time.Clock()
        running = True
        
        while running:
            self.render()
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                
                if event.type == pygame.MOUSEBUTTONDOWN:
                    result = self.handle_click(event.pos)
                    if result is not None:
                        return result
                    
                    # 檢查返回按鈕
                    if self.back_button.collidepoint(event.pos):
                        return None
            
            pygame.display.flip()
            clock.tick(60)
        
        return None
    
    def render(self):
        """渲染模式選擇器畫面"""
        self.screen.fill(WHITE)
        
        # 繪製標題
        title_text = self.title_font.render("FPS Training Lab", True, BLACK)
        title_rect = title_text.get_rect(center=(self.width // 2, 60))
        self.screen.blit(title_text, title_rect)
        
        # 繪製模式卡片
        self.render_mode_cards()
        
        # 繪製返回按鈕
        pygame.draw.rect(self.screen, (200, 200, 200), self.back_button)
        pygame.draw.rect(self.screen, BLACK, self.back_button, 2)
        back_text = self.mode_font.render("Back to Menu", True, BLACK)
        back_rect = back_text.get_rect(center=self.back_button.center)
        self.screen.blit(back_text, back_rect)
    
    def render_mode_cards(self):
        """渲染所有模式卡片"""
        mouse_pos = pygame.mouse.get_pos()
        
        for i, (mode, rect) in enumerate(zip(self.modes, self.mode_rects)):
            # 檢查滑鼠懸停
            is_hovered = rect.collidepoint(mouse_pos)
            
            # 繪製卡片背景
            if is_hovered:
                # 懸停時使用模式顏色
                card_color = mode['color']
                border_width = 4
            else:
                # 正常狀態使用淺色
                card_color = self._lighten_color(mode['color'])
                border_width = 2
            
            pygame.draw.rect(self.screen, card_color, rect)
            pygame.draw.rect(self.screen, BLACK, rect, border_width)
            
            # 繪製圖示（使用圓形代替 emoji）
            icon_center = (rect.centerx, rect.top + 50)
            pygame.draw.circle(self.screen, WHITE, icon_center, 30)
            pygame.draw.circle(self.screen, BLACK, icon_center, 30, 2)
            
            # 在圓形中繪製模式首字母
            icon_text = self.mode_font.render(mode['name'][0], True, BLACK)
            icon_rect = icon_text.get_rect(center=icon_center)
            self.screen.blit(icon_text, icon_rect)
            
            # 繪製模式名稱
            name_text = self.mode_font.render(mode['display_name'], True, BLACK)
            name_rect = name_text.get_rect(center=(rect.centerx, rect.top + 110))
            self.screen.blit(name_text, name_rect)
            
            # 繪製描述
            desc_text = self.desc_font.render(mode['description'], True, BLACK)
            desc_rect = desc_text.get_rect(center=(rect.centerx, rect.top + 145))
            self.screen.blit(desc_text, desc_rect)
    
    def handle_click(self, pos: tuple) -> Optional[str]:
        """
        處理點擊事件
        
        Args:
            pos: 點擊位置 (x, y)
            
        Returns:
            選中的模式名稱，如果沒有點擊模式則返回 None
        """
        for i, rect in enumerate(self.mode_rects):
            if rect.collidepoint(pos):
                return self.modes[i]['name']
        
        return None
    
    def _lighten_color(self, color: tuple) -> tuple:
        """
        將顏色變淺
        
        Args:
            color: RGB 顏色元組
            
        Returns:
            變淺後的顏色
        """
        factor = 0.6
        return tuple(int(c + (255 - c) * factor) for c in color)
