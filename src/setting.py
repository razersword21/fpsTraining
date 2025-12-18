import pygame

from config import GameConfig, WHITE, RED, GREEN, BLUE, LIGHT_BLUE, PINK, ORANGE, YELLOW, PURPLE

def setting_page(screen):
    """設置頁面"""
    config = GameConfig()

    plus_button = pygame.Rect(100, 150, 70, 50)
    minus_button = pygame.Rect(200, 150, 70, 50)
    color_button = pygame.Rect(100, 250, 300, 50)
    back_button = pygame.Rect(700, 700, 200, 50)

    colors = [RED, GREEN, BLUE, LIGHT_BLUE, PINK, ORANGE, PURPLE]
    color_names = ["RED", "GREEN", "BLUE", "LIGHT BLUE", "PINK", "ORANGE", "PURPLE"]

    color_index = colors.index(config.target_color) if config.target_color in colors else 0

    font = pygame.font.SysFont("Arial", 32, bold=True)

    # 是否顯示顏色清單
    show_color_menu = False
    color_rects = []

    running = True
    while running:
        screen.fill(WHITE)

        # 顯示當前遊戲時間
        duration_text = font.render(f"Target Lifetime: {config.target_lifetime}s", True, (0, 0, 0))
        screen.blit(duration_text, (100, 100))

        # 畫加減按鈕
        pygame.draw.rect(screen, (200, 200, 200), plus_button)
        pygame.draw.rect(screen, (200, 200, 200), minus_button)
        screen.blit(font.render("+1", True, (0, 0, 0)), plus_button.move(15, 5))
        screen.blit(font.render("-1", True, (0, 0, 0)), minus_button.move(15, 5))

        # 顯示目標顏色按鈕
        pygame.draw.rect(screen, config.target_color, color_button)
        color_text = font.render("Change Target Color", True, (0, 0, 0))
        color_text_rect = color_text.get_rect(center=color_button.center)
        screen.blit(color_text, color_text_rect)

        # 如果展開選單 → 畫所有顏色
        if show_color_menu:
            color_rects = []
            for i, color in enumerate(colors):
                rect = pygame.Rect(100, 310 + i * 55, 200, 50)
                pygame.draw.rect(screen, color, rect)
                label = font.render(color_names[i], True, (0, 0, 0))
                screen.blit(label, rect.move(10, 5))
                color_rects.append((rect, color))

        # 返回主選單
        pygame.draw.rect(screen, (150, 150, 150), back_button)
        back_text = font.render("Back", True, (0, 0, 0))
        screen.blit(back_text, back_button.move(30, 5))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if plus_button.collidepoint(event.pos):
                    config.target_lifetime += 1  # 遊戲時間 +10s

                if minus_button.collidepoint(event.pos):
                    if config.target_lifetime > 2:
                        config.target_lifetime -= 1  # 遊戲時間 -10s

                if color_button.collidepoint(event.pos):
                    show_color_menu = not show_color_menu  # 點擊後展開/收起選單

                if show_color_menu:
                    for rect, color in color_rects:
                        if rect.collidepoint(event.pos):
                            config.target_color = color
                            show_color_menu = False  # 選完顏色關閉選單

                if back_button.collidepoint(event.pos):
                    running = False  # 返回主選單
        pygame.display.flip()
