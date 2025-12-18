"""
記錄器模組

提供 Recorder 類別用於記錄和統計訓練模式的表現數據。
支援多種統計類型：命中率、反應時間、追蹤準確度、精準度分數、切換時間等。
"""

from typing import List, Dict, Optional
import time


class Recorder:
    """
    訓練表現記錄器
    
    記錄和統計訓練模式中的各種表現數據。
    支援多種訓練模式的專屬統計指標。
    
    Attributes:
        target_count: 總目標數量
        hit_count: 命中數量
        mode_name: 訓練模式名稱
        reaction_times: 反應時間列表（秒）
        tracking_accuracy: 追蹤準確度（百分比）
        precision_scores: 精準度分數列表
        switch_times: 切換時間列表（秒）
        start_time: 開始時間戳
        end_time: 結束時間戳
    """
    
    def __init__(self):
        """初始化記錄器，所有統計數據設為初始值"""
        # 基礎統計
        self.target_count = -1
        self.hit_count = 0
        
        # 模式資訊
        self.mode_name: str = ""
        
        # 各種統計數據
        self.reaction_times: List[float] = []
        self.tracking_accuracy: float = 0.0
        self.precision_scores: List[float] = []
        self.switch_times: List[float] = []
        
        # 時間記錄
        self.start_time: float = 0.0
        self.end_time: float = 0.0
        
        # 追蹤模式專用（內部使用）
        self._tracking_frames: int = 0
        self._successful_tracking_frames: int = 0
    
    def record_hit(self, reaction_time: Optional[float] = None) -> None:
        """
        記錄命中
        
        Args:
            reaction_time: 反應時間（可選）
        """
        self.hit_count += 1
        if reaction_time is not None:
            self.reaction_times.append(reaction_time)
    
    def record_miss(self) -> None:
        """記錄未命中"""
        pass
    
    def record_tracking_frame(self, is_tracking: bool) -> None:
        """
        記錄追蹤幀
        
        Args:
            is_tracking: 是否成功追蹤
        """
        self._tracking_frames += 1
        if is_tracking:
            self._successful_tracking_frames += 1
        
        # 更新追蹤準確度
        if self._tracking_frames > 0:
            self.tracking_accuracy = (self._successful_tracking_frames / self._tracking_frames) * 100
    
    def record_precision(self, distance_from_center: float, radius: float) -> None:
        """
        記錄精準度
        
        Args:
            distance_from_center: 距離中心的距離
            radius: 目標半徑
        """
        # 計算精準度分數（0-100）
        # 距離越近分數越高
        if radius > 0:
            precision = max(0, (1 - distance_from_center / radius) * 100)
            self.precision_scores.append(precision)
    
    def record_switch(self, switch_time: float) -> None:
        """
        記錄切換時間
        
        Args:
            switch_time: 切換所需時間
        """
        self.switch_times.append(switch_time)
    
    def get_accuracy(self) -> float:
        """
        獲取準確率
        
        Returns:
            準確率百分比
        """
        if self.target_count == 0:
            return 0.0
        return (self.hit_count / self.target_count) * 100
    
    def get_average_reaction_time(self) -> float:
        """
        獲取平均反應時間
        
        Returns:
            平均反應時間（毫秒）
        """
        if len(self.reaction_times) == 0:
            return 0.0
        return sum(self.reaction_times) / len(self.reaction_times) * 1000  # 轉換為毫秒
    
    def get_statistics(self) -> Dict:
        """
        獲取所有統計數據
        
        Returns:
            包含所有統計數據的字典
        """
        stats = {
            'mode_name': self.mode_name,
            'duration': self.end_time - self.start_time if self.end_time > 0 else 0,
            'target_count': self.target_count,
            'hit_count': self.hit_count,
            'accuracy': self.get_accuracy(),
        }
        
        # 添加反應時間統計
        if len(self.reaction_times) > 0:
            stats['average_reaction_time'] = self.get_average_reaction_time()
            stats['min_reaction_time'] = min(self.reaction_times) * 1000
            stats['max_reaction_time'] = max(self.reaction_times) * 1000
        
        # 添加追蹤準確度
        if self._tracking_frames > 0:
            stats['tracking_accuracy'] = self.tracking_accuracy
        
        # 添加精準度分數
        if len(self.precision_scores) > 0:
            stats['average_precision'] = sum(self.precision_scores) / len(self.precision_scores)
            stats['precision_scores'] = self.precision_scores
        
        # 添加切換時間
        if len(self.switch_times) > 0:
            stats['average_switch_time'] = sum(self.switch_times) / len(self.switch_times) * 1000
            stats['switch_times'] = [t * 1000 for t in self.switch_times]
        
        return stats
    
    def reset(self) -> None:
        """重置所有統計數據"""
        self.target_count = 0
        self.hit_count = 0
        self.mode_name = ""
        self.reaction_times = []
        self.tracking_accuracy = 0.0
        self.precision_scores = []
        self.switch_times = []
        self.start_time = 0.0
        self.end_time = 0.0
        self._tracking_frames = 0
        self._successful_tracking_frames = 0