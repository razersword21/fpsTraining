"""
FPS Training Lab 主程式

提供主選單介面，讓使用者選擇不同的訓練模式。
支援五種訓練模式：Flick、Tracking、Switching、Precision、Reaction。
"""

import pygame
import sys

from config import (
    GameConfig, FlickConfig, TrackingConfig, SwitchingConfig,
    PrecisionConfig, ReactionConfig, WHITE, BLACK, RED, GREEN,
    PINK, PURPLE
)
from setting import setting_page
from modes.flick import FlickMode
from modes.tracking import TrackingMode
from modes.switching import SwitchingMode
from modes.precision import PrecisionMode
from modes.reaction import ReactionMode
from record import Recorder
from ui.mode_selector import ModeSelector


def run_training_mode(screen, mode_name: str):
    """
    根據模式名稱建立並執行對應的訓練模式
    支援重試功能
    
    Args:
        screen: pygame 顯示表面
        mode_name: 訓練模式名稱
    """
    while True:
        recorder = Recorder()
        
        if mode_name == 'Flick':
            config = FlickConfig()
            mode = FlickMode(screen, config, recorder)
        elif mode_name == 'Tracking':
            config = TrackingConfig()
            mode = TrackingMode(screen, config, recorder)
        elif mode_name == 'Switching':
            config = SwitchingConfig()
            mode = SwitchingMode(screen, config, recorder)
        elif mode_name == 'Precision':
            config = PrecisionConfig()
            mode = PrecisionMode(screen, config, recorder)
        elif mode_name == 'Reaction':
            config = ReactionConfig()
            mode = ReactionMode(screen, config, recorder)
        else:
            return
        
        stats, user_choice = mode.run()
        
        # 如果使用者選擇重試，繼續循環；否則返回主選單
        if user_choice != "retry":
            break


def main_page():
    """
    主選單頁面
    
    顯示遊戲標題和各種按鈕，包括：
    - Training Modes: 進入訓練模式選擇器
    - Settings: 設定頁面
    - Quit: 退出遊戲
    """
    pygame.init()

    config = GameConfig()
    WIDTH, HEIGHT = config.WIDTH, config.HEIGHT
    FPS = config.FPS

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("FPS Lab")
    clock = pygame.time.Clock()

    # 按鈕設置
    # 主要按鈕（Training Modes）- 更大更顯眼
    training_modes_button = pygame.Rect(WIDTH // 2 - 125, 350, 250, 80)
    
    # 系統按鈕
    settings_button = pygame.Rect(WIDTH // 2 - 110, 500, 100, 50)
    quit_button = pygame.Rect(WIDTH // 2 + 10, 500, 100, 50)

    # 文字設置
    title_font = pygame.font.Font(None, 72)
    button_font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 28)
    label_font = pygame.font.Font(None, 24)

    # 遊戲主迴圈
    running = True
    while running:
        screen.fill(WHITE)
        
        # 繪製標題
        title_text = title_font.render("FPS Training Lab", True, BLACK)
        title_rect = title_text.get_rect(center=(WIDTH // 2, 150))
        screen.blit(title_text, title_rect)
        
        # 繪製副標題
        subtitle_text = label_font.render("Choose your training mode", True, (100, 100, 100))
        subtitle_rect = subtitle_text.get_rect(center=(WIDTH // 2, 220))
        screen.blit(subtitle_text, subtitle_rect)

        # 繪製主要按鈕 - Training Modes（更大更顯眼）
        pygame.draw.rect(screen, PURPLE, training_modes_button)
        pygame.draw.rect(screen, BLACK, training_modes_button, 3)
        training_modes_text = button_font.render("Training Modes", True, WHITE)
        training_modes_text_rect = training_modes_text.get_rect(
            center=training_modes_button.center
        )
        screen.blit(training_modes_text, training_modes_text_rect)
        
        # 繪製系統按鈕
        pygame.draw.rect(screen, PINK, settings_button)
        pygame.draw.rect(screen, BLACK, settings_button, 2)
        pygame.draw.rect(screen, RED, quit_button)
        pygame.draw.rect(screen, BLACK, quit_button, 2)
        
        settings_text = small_font.render("Settings", True, BLACK)
        quit_text = small_font.render("Quit", True, BLACK)
        settings_text_rect = settings_text.get_rect(center=settings_button.center)
        quit_text_rect = quit_text.get_rect(center=quit_button.center)
        screen.blit(settings_text, settings_text_rect)
        screen.blit(quit_text, quit_text_rect)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if training_modes_button.collidepoint(event.pos):
                    # 顯示模式選擇器
                    mode_selector = ModeSelector(screen)
                    selected_mode = mode_selector.show()
                    
                    # 如果選擇了模式，執行該模式
                    if selected_mode:
                        run_training_mode(screen, selected_mode)

                if settings_button.collidepoint(event.pos):
                    setting_page(screen)

                if quit_button.collidepoint(event.pos):
                    running = False

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main_page()