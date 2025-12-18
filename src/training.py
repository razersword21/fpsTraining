"""
訓練模組（已棄用）

警告：此模組中的函數已被棄用，僅保留以向後相容。
請使用 modes/ 目錄下的新訓練模式類別。

已棄用的函數：
- flick_trainning(): 使用 modes.flick.FlickMode 替代
- reciprocal(): 使用 TrainingMode.show_countdown() 替代
"""

import pygame
import os
import random
import time
import warnings

from config import GameConfig, WHITE


def flick_trainning(screen):
    """
    訓練頁面（已棄用）
    
    警告：此函數已被棄用，請使用 modes.flick.FlickMode 替代。
    
    Args:
        screen: pygame 顯示表面
        
    Deprecated:
        使用 FlickMode 類別替代此函數
    """
    warnings.warn(
        "flick_trainning() is deprecated. Use modes.flick.FlickMode instead.",
        DeprecationWarning,
        stacklevel=2
    )
    """訓練頁面"""
    config = GameConfig()
    WIDTH, HEIGHT = config.WIDTH, config.HEIGHT
    game_duration = config.game_duration
    target_lifetime = config.target_lifetime
    start_time = time.time()

    font = pygame.font.SysFont("Arial", 36, bold=True)
    
    reciprocal(screen, font, WIDTH, HEIGHT)

    show_center = True
    target_radius = random.randint(10, 40)
    target_time = time.time()
    target_x, target_y = 1200 // 2, 900 // 2

    target_count = 1
    hit_count = 0

    running = True
    while running:
        screen.fill(WHITE)

        pygame.draw.circle(screen, config.target_color, (target_x, target_y), target_radius)

        # 剩餘時間
        elapsed_time = time.time() - start_time
        remaining_time = max(0, int(game_duration - elapsed_time))
        timer_text = font.render(f"Remains: {remaining_time}s", True, (0, 0, 0))
        screen.blit(timer_text, (20, 20))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                if ((mouse_x - target_x) ** 2 + (mouse_y - target_y) ** 2) <= target_radius ** 2:
                    hit_count += 1
                    # 點中目標，切換位置
                show_center = not show_center  # 切換中心/隨機
                if show_center:
                    target_x, target_y = WIDTH // 2, HEIGHT // 2
                else:
                    target_x = random.randint(50, WIDTH - 50)
                    target_y = random.randint(50, HEIGHT - 50)
                target_radius = random.randint(10, 40)
                target_time = time.time()
                target_count += 1

        if time.time() - target_time >= target_lifetime:
            show_center = not show_center
            if show_center:
                target_x, target_y = WIDTH // 2, HEIGHT // 2
            else:
                target_x = random.randint(50, WIDTH - 50)
                target_y = random.randint(50, HEIGHT - 50)
            target_radius = random.randint(10, 40)
            target_time = time.time()
            target_count += 1

        if time.time() - start_time >= game_duration:
            print(f"Total Targets: {target_count}, Hits: {hit_count}")
            print(f"Accuracy: {hit_count / target_count * 100:.2f}%")
            running = False

        pygame.display.flip()

def reciprocal(screen, font, WIDTH, HEIGHT):
    """
    倒數計時函數（已棄用）
    
    警告：此函數已被棄用，請使用 TrainingMode.show_countdown() 替代。
    
    Args:
        screen: pygame 顯示表面
        font: 字體物件
        WIDTH: 螢幕寬度
        HEIGHT: 螢幕高度
        
    Deprecated:
        使用 TrainingMode.show_countdown() 替代此函數
    """
    warnings.warn(
        "reciprocal() is deprecated. Use TrainingMode.show_countdown() instead.",
        DeprecationWarning,
        stacklevel=2
    )
    small_font = pygame.font.SysFont("Arial", 36, bold=True)

    for i in range(3, 0, -1):
        screen.fill(WHITE)
        countdown_text = font.render(str(i), True, (0, 0, 0))
        tip_text = small_font.render("Get Ready!", True, (0, 0, 0))
        screen.blit(countdown_text, countdown_text.get_rect(center=(WIDTH//2, HEIGHT//2)))
        screen.blit(tip_text, tip_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 100)))
        pygame.display.flip()
        time.sleep(1)

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("頁面")

    trainning(screen)