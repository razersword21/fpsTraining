"""
目標實體模組

定義遊戲中的目標物件類別。
包含基礎目標類別 Target 和移動目標類別 MovingTarget。
"""

import pygame
import time
import math


class Target:
    """
    基礎目標類別
    
    表示遊戲中的靜態目標物件。
    提供繪製、碰撞檢測、距離計算等基本功能。
    
    Attributes:
        x: X 座標
        y: Y 座標
        radius: 半徑（像素）
        color: 顏色 (R, G, B)
        spawn_time: 生成時間戳
        is_active: 是否為活躍目標
    """
    
    def __init__(self, x: int, y: int, radius: int, color: tuple):
        """
        初始化目標
        
        Args:
            x: X 座標
            y: Y 座標
            radius: 半徑
            color: 顏色 (R, G, B)
        """
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.spawn_time = time.time()
        self.is_active = True
    
    def draw(self, screen: pygame.Surface) -> None:
        """
        在螢幕上繪製目標
        
        Args:
            screen: pygame 螢幕表面
        """
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
    
    def contains_point(self, x: int, y: int) -> bool:
        """
        檢查點是否在目標內
        
        Args:
            x: 點的 X 座標
            y: 點的 Y 座標
            
        Returns:
            如果點在目標內返回 True，否則返回 False
        """
        distance = math.sqrt((x - self.x) ** 2 + (y - self.y) ** 2)
        return distance <= self.radius
    
    def distance_from_center(self, x: int, y: int) -> float:
        """
        計算點到目標中心的距離
        
        Args:
            x: 點的 X 座標
            y: 點的 Y 座標
            
        Returns:
            距離值
        """
        return math.sqrt((x - self.x) ** 2 + (y - self.y) ** 2)


class MovingTarget(Target):
    """
    移動目標類別（用於 Tracking 模式）
    
    繼承自 Target，增加移動功能。
    目標會根據速度向量移動，並在碰到邊界時反彈。
    
    Attributes:
        vx: X 方向速度（像素/秒）
        vy: Y 方向速度（像素/秒）
    """
    
    def __init__(self, x: int, y: int, radius: int, color: tuple, vx: float, vy: float):
        """
        初始化移動目標
        
        Args:
            x: X 座標
            y: Y 座標
            radius: 半徑
            color: 顏色 (R, G, B)
            vx: X 方向速度
            vy: Y 方向速度
        """
        super().__init__(x, y, radius, color)
        self.vx = vx
        self.vy = vy
    
    def update(self, dt: float) -> None:
        """
        更新目標位置
        
        Args:
            dt: 時間增量（秒）
        """
        self.x += self.vx * dt
        self.y += self.vy * dt
    
    def set_velocity(self, vx: float, vy: float) -> None:
        """
        設定速度
        
        Args:
            vx: X 方向速度
            vy: Y 方向速度
        """
        self.vx = vx
        self.vy = vy
    
    def bounce_off_walls(self, width: int, height: int) -> None:
        """
        處理邊界反彈
        
        Args:
            width: 螢幕寬度
            height: 螢幕高度
        """
        # 左右邊界反彈
        if self.x - self.radius <= 0 or self.x + self.radius >= width:
            self.vx = -self.vx
            # 確保目標在邊界內
            self.x = max(self.radius, min(self.x, width - self.radius))
        
        # 上下邊界反彈
        if self.y - self.radius <= 0 or self.y + self.radius >= height:
            self.vy = -self.vy
            # 確保目標在邊界內
            self.y = max(self.radius, min(self.y, height - self.radius))
