# Design Document

## Overview

本設計文件描述如何重構現有的 FPS 訓練遊戲，從單一的函數式實作轉變為可擴展的物件導向架構。核心設計理念是建立一個抽象基礎類別 `TrainingMode`，所有訓練模式都繼承自此類別，並實作統一的介面。這種設計允許輕鬆新增新的訓練模式，同時保持程式碼的可維護性和一致性。

系統將支援五種訓練模式：
1. **Flick Training** - 快速點擊目標（重構現有功能）
2. **Tracking Training** - 追蹤移動目標
3. **Switching Training** - 在多個目標間快速切換
4. **Precision Training** - 精確瞄準小目標
5. **Reaction Training** - 測試反應速度

## Architecture

### High-Level Architecture

```mermaid
graph TD
    A[Main Menu] --> B[Mode Selector]
    B --> C[Training Mode Factory]
    C --> D[Flick Mode]
    C --> E[Tracking Mode]
    C --> F[Switching Mode]
    C --> G[Precision Mode]
    C --> H[Reaction Mode]
    D --> I[Results Screen]
    E --> I
    F --> I
    G --> I
    H --> I
    I --> A
```

### Class Hierarchy

```mermaid
classDiagram
    class TrainingMode {
        <<abstract>>
        +screen: Surface
        +config: ModeConfig
        +recorder: Recorder
        +running: bool
        +start_time: float
        +clock: Clock
        +__init__(screen, config, recorder)
        +run()
        +update(dt)*
        +render()*
        +handle_event(event)*
        +show_countdown()
        +show_results()
        +is_game_over() bool
    }

    class FlickMode {
        +targets: List~Target~
        +show_center: bool
        +target_lifetime: float
        +update(dt)
        +render()
        +handle_event(event)
        +spawn_target()
    }
    
    class TrackingMode {
        +target: MovingTarget
        +tracking_time: float
        +total_tracking_time: float
        +update(dt)
        +render()
        +handle_event(event)
        +check_tracking() bool
    }
    
    class SwitchingMode {
        +targets: List~Target~
        +active_target_index: int
        +switch_times: List~float~
        +update(dt)
        +render()
        +handle_event(event)
        +activate_next_target()
    }
    
    class PrecisionMode {
        +target: Target
        +hit_positions: List~tuple~
        +update(dt)
        +render()
        +handle_event(event)
        +calculate_precision(hit_pos) float
    }
    
    class ReactionMode {
        +target: Target
        +target_spawn_time: float
        +reaction_times: List~float~
        +waiting_for_spawn: bool
        +update(dt)
        +render()
        +handle_event(event)
        +schedule_next_target()
    }
    
    TrainingMode <|-- FlickMode
    TrainingMode <|-- TrackingMode
    TrainingMode <|-- SwitchingMode
    TrainingMode <|-- PrecisionMode
    TrainingMode <|-- ReactionMode
```

### Directory Structure

```
src/
├── config.py                 # 現有配置檔案（擴展）
├── main.py                   # 主程式入口（修改）
├── record.py                 # 記錄器（擴展）
├── setting.py                # 設定頁面（現有）
├── training.py               # 舊訓練模式（將被棄用）
├── modes/                    # 新增：訓練模式目錄
│   ├── __init__.py
│   ├── base.py              # TrainingMode 基礎類別
│   ├── flick.py             # Flick 訓練模式
│   ├── tracking.py          # Tracking 訓練模式
│   ├── switching.py         # Switching 訓練模式
│   ├── precision.py         # Precision 訓練模式
│   └── reaction.py          # Reaction 訓練模式
├── ui/                       # 新增：UI 組件目錄
│   ├── __init__.py
│   ├── mode_selector.py     # 模式選擇器
│   └── results_screen.py    # 結果顯示畫面
└── entities/                 # 新增：遊戲實體目錄
    ├── __init__.py
    └── target.py            # Target 類別
```

## Components and Interfaces

### 1. TrainingMode Base Class (modes/base.py)

抽象基礎類別，定義所有訓練模式的共同介面和行為。

**職責：**
- 提供統一的遊戲循環
- 管理計時和遊戲狀態
- 處理倒數計時
- 顯示結果畫面
- 定義子類別必須實作的抽象方法

**關鍵方法：**

```python
# 抽象方法（子類別必須實作）
def update(self, dt: float) -> None
def render(self) -> None
def handle_event(self, event: pygame.event.Event) -> None

# 具體方法（提供給所有子類別）
def run(self) -> dict  # 返回統計數據
def show_countdown(self) -> None
def show_results(self) -> None
def is_game_over(self) -> bool
```

### 2. Target Entity (entities/target.py)

表示遊戲中的目標物件。

**屬性：**
- `x, y`: 位置座標
- `radius`: 半徑大小
- `color`: 顏色
- `spawn_time`: 生成時間
- `is_active`: 是否為活躍目標

**方法：**
```python
def draw(self, screen: pygame.Surface) -> None
def contains_point(self, x: int, y: int) -> bool
def distance_from_center(self, x: int, y: int) -> float
```

**MovingTarget 子類別：**
```python
def update(self, dt: float) -> None  # 更新位置
def set_velocity(self, vx: float, vy: float) -> None
def bounce_off_walls(self, width: int, height: int) -> None
```

### 3. Mode-Specific Configurations (config.py)

擴展現有的 `config.py`，為每個訓練模式提供專屬配置。

```python
@dataclass
class ModeConfig:
    """所有模式的基礎配置"""
    width: int = 1200
    height: int = 800
    fps: int = 60
    game_duration: int = 30
    countdown_duration: int = 3

@dataclass
class FlickConfig(ModeConfig):
    """Flick 模式配置"""
    target_lifetime: float = 2.0
    target_color: tuple = RED
    min_radius: int = 10
    max_radius: int = 40
    alternate_center: bool = True

@dataclass
class TrackingConfig(ModeConfig):
    """Tracking 模式配置"""
    target_speed: int = 200
    target_radius: int = 30
    target_color: tuple = BLUE
    tracking_threshold: int = 50  # 游標距離目標多遠算追蹤成功

@dataclass
class SwitchingConfig(ModeConfig):
    """Switching 模式配置"""
    num_targets: int = 4
    target_radius: int = 35
    active_color: tuple = RED
    inactive_color: tuple = (150, 150, 150)

@dataclass
class PrecisionConfig(ModeConfig):
    """Precision 模式配置"""
    min_radius: int = 15
    max_radius: int = 30
    target_color: tuple = ORANGE
    center_bonus_threshold: float = 0.3  # 中心區域佔半徑的比例

@dataclass
class ReactionConfig(ModeConfig):
    """Reaction 模式配置"""
    target_radius: int = 40
    target_color: tuple = YELLOW
    min_delay: float = 0.5
    max_delay: float = 2.0
    num_trials: int = 10
```

### 4. Enhanced Recorder (record.py)

擴展現有的 `Recorder` 類別以支援更詳細的統計。

**新增屬性：**
```python
class Recorder:
    def __init__(self):
        # 基礎統計
        self.target_count: int = 0
        self.hit_count: int = 0
        
        # 新增統計
        self.mode_name: str = ""
        self.reaction_times: List[float] = []
        self.tracking_accuracy: float = 0.0
        self.precision_scores: List[float] = []
        self.switch_times: List[float] = []
        self.start_time: float = 0.0
        self.end_time: float = 0.0
```

**新增方法：**
```python
def record_hit(self, reaction_time: float = None) -> None
def record_miss(self) -> None
def record_tracking_frame(self, is_tracking: bool) -> None
def record_precision(self, distance_from_center: float, radius: float) -> None
def record_switch(self, switch_time: float) -> None
def get_accuracy(self) -> float
def get_average_reaction_time(self) -> float
def get_statistics(self) -> dict
def reset(self) -> None
```

### 5. Mode Selector UI (ui/mode_selector.py)

提供圖形化介面讓玩家選擇訓練模式。

**職責：**
- 顯示所有可用的訓練模式
- 提供每個模式的描述和圖示
- 處理玩家的選擇
- 返回選中的模式類別

**介面設計：**

```
┌─────────────────────────────────────────────────┐
│              FPS Training Lab                    │
│                                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  Flick   │  │ Tracking │  │Switching │      │
│  │   🎯     │  │    ➡️    │  │    🔄    │      │
│  └──────────┘  └──────────┘  └──────────┘      │
│                                                  │
│  ┌──────────┐  ┌──────────┐                    │
│  │Precision │  │ Reaction │                    │
│  │    🔍    │  │    ⚡    │                    │
│  └──────────┘  └──────────┘                    │
│                                                  │
│              [Back to Main Menu]                │
└─────────────────────────────────────────────────┘
```

**關鍵方法：**
```python
def show(self, screen: pygame.Surface) -> Optional[Type[TrainingMode]]
def render_mode_cards(self) -> None
def handle_click(self, pos: tuple) -> Optional[Type[TrainingMode]]
```

### 6. Results Screen (ui/results_screen.py)

訓練結束後顯示統計結果。

**顯示內容：**
- 準確率
- 命中數 / 總目標數
- 平均反應時間（如適用）
- 模式特定統計（追蹤準確度、精準度分數等）
- 返回主選單按鈕
- 重新開始按鈕

**方法：**
```python
def show(self, screen: pygame.Surface, stats: dict) -> str
    # 返回 "menu" 或 "retry"
```

## Data Models

### Target Data Model

```python
class Target:
    """基礎目標類別"""
    def __init__(self, x: int, y: int, radius: int, color: tuple):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.spawn_time = time.time()
        self.is_active = True
```

### MovingTarget Data Model

```python
class MovingTarget(Target):
    """移動目標類別（用於 Tracking 模式）"""
    def __init__(self, x: int, y: int, radius: int, color: tuple, 
                 vx: float, vy: float):
        super().__init__(x, y, radius, color)
        self.vx = vx  # x 方向速度
        self.vy = vy  # y 方向速度
```

### Statistics Data Model

```python
@dataclass
class TrainingStatistics:
    """訓練統計數據"""
    mode_name: str
    duration: float
    target_count: int
    hit_count: int
    accuracy: float
    average_reaction_time: Optional[float] = None
    tracking_accuracy: Optional[float] = None
    precision_score: Optional[float] = None
    average_switch_time: Optional[float] = None
```

## Error Handling

### 1. Configuration Validation

在初始化訓練模式時驗證配置參數：

```python
def validate_config(config: ModeConfig) -> None:
    if config.game_duration <= 0:
        raise ValueError("game_duration must be positive")
    if config.width <= 0 or config.height <= 0:
        raise ValueError("Screen dimensions must be positive")
    if config.fps <= 0:
        raise ValueError("FPS must be positive")
```

### 2. Target Spawning

確保目標生成在有效範圍內：

```python
def spawn_target_safe(self, min_margin: int = 50) -> Target:
    """生成目標，確保不會太靠近邊緣"""
    x = random.randint(min_margin, self.config.width - min_margin)
    y = random.randint(min_margin, self.config.height - min_margin)
    return Target(x, y, radius, color)
```

### 3. Event Handling

安全處理所有 pygame 事件：

```python
def handle_event(self, event: pygame.event.Event) -> None:
    try:
        if event.type == pygame.MOUSEBUTTONDOWN:
            self._handle_click(event.pos)
        elif event.type == pygame.KEYDOWN:
            self._handle_keypress(event.key)
    except Exception as e:
        print(f"Error handling event: {e}")
```

### 4. Division by Zero Protection

在計算統計數據時防止除以零：

```python
def get_accuracy(self) -> float:
    if self.target_count == 0:
        return 0.0
    return (self.hit_count / self.target_count) * 100
```

## Testing Strategy

### 1. Unit Tests

**測試目標：**
- `Target` 類別的碰撞檢測
- `MovingTarget` 的移動邏輯
- `Recorder` 的統計計算
- 配置驗證邏輯

**範例測試：**
```python
def test_target_contains_point():
    target = Target(100, 100, 30, RED)
    assert target.contains_point(100, 100) == True
    assert target.contains_point(150, 150) == False

def test_recorder_accuracy():
    recorder = Recorder()
    recorder.target_count = 10
    recorder.hit_count = 7
    assert recorder.get_accuracy() == 70.0
```

### 2. Integration Tests

**測試場景：**

- 完整的訓練模式流程（倒數計時 → 遊戲 → 結果）
- 模式選擇器與訓練模式的整合
- 從主選單到訓練模式再返回的完整流程

**範例測試：**
```python
def test_flick_mode_complete_flow():
    config = FlickConfig(game_duration=5)
    recorder = Recorder()
    mode = FlickMode(screen, config, recorder)
    
    # 模擬遊戲流程
    stats = mode.run()
    
    assert stats['mode_name'] == 'Flick'
    assert stats['duration'] >= 5
    assert 'accuracy' in stats
```

### 3. Manual Testing Checklist

每個訓練模式需要手動測試以下項目：

**Flick Mode:**
- [ ] 目標在中心和隨機位置之間交替
- [ ] 點擊目標後立即生成新目標
- [ ] 目標在 2 秒後自動消失並生成新目標
- [ ] 計時器正確倒數
- [ ] 結果畫面顯示正確的統計數據

**Tracking Mode:**
- [ ] 目標平滑移動
- [ ] 目標碰到邊界時反彈
- [ ] 游標在目標上時正確記錄追蹤時間
- [ ] 追蹤準確度計算正確

**Switching Mode:**
- [ ] 同時顯示多個目標
- [ ] 活躍目標有明顯的視覺區別
- [ ] 點擊活躍目標後切換到下一個
- [ ] 記錄切換時間

**Precision Mode:**
- [ ] 目標尺寸較小
- [ ] 顯示命中位置的視覺反饋
- [ ] 中心命中給予額外分數
- [ ] 精準度分數計算正確

**Reaction Mode:**
- [ ] 目標出現前有隨機延遲
- [ ] 準確記錄反應時間
- [ ] 一次只顯示一個目標
- [ ] 完成指定數量的試驗後結束

### 4. Performance Testing

**目標：**
- 確保所有模式在 60 FPS 下流暢運行
- 記憶體使用穩定，無記憶體洩漏
- 事件處理響應迅速

**測試方法：**
```python
def test_performance():
    # 運行訓練模式 30 秒
    # 監控 FPS 和記憶體使用
    assert average_fps >= 58  # 允許小幅波動
    assert memory_increase < 10_000_000  # 10MB
```

## Implementation Phases

### Phase 1: Core Infrastructure
1. 建立 `modes/base.py` - TrainingMode 基礎類別
2. 建立 `entities/target.py` - Target 和 MovingTarget 類別
3. 擴展 `config.py` - 新增所有模式配置類別
4. 擴展 `record.py` - 增強 Recorder 功能

### Phase 2: Flick Mode Refactoring
1. 建立 `modes/flick.py`
2. 將現有 `flick_trainning` 函數邏輯遷移到 FlickMode 類別
3. 測試確保功能一致性
4. 更新 `main.py` 使用新的 FlickMode

### Phase 3: New Training Modes
1. 實作 `modes/tracking.py`
2. 實作 `modes/switching.py`
3. 實作 `modes/precision.py`
4. 實作 `modes/reaction.py`

### Phase 4: UI Components
1. 建立 `ui/mode_selector.py`
2. 建立 `ui/results_screen.py`
3. 整合到 `main.py`

### Phase 5: Testing and Polish
1. 撰寫單元測試
2. 執行整合測試
3. 手動測試所有模式
4. 效能優化
5. 文件更新

## Migration Strategy

為了確保平滑過渡，採用以下遷移策略：

1. **保留舊程式碼**：在完成重構前，保留 `training.py` 中的原始函數
2. **並行開發**：新架構在 `modes/` 目錄下開發，不影響現有功能
3. **逐步替換**：先替換 Flick 模式，確認無誤後再新增其他模式
4. **向後相容**：確保 `main.py` 可以同時支援舊函數和新類別
5. **最終清理**：所有模式遷移完成後，移除 `training.py` 中的舊程式碼

## Design Decisions and Rationales

### 1. 為什麼使用抽象基礎類別？

**決策**：使用 ABC (Abstract Base Class) 定義 TrainingMode

**理由**：
- 強制所有訓練模式實作必要的方法（update, render, handle_event）
- 提供共用功能（倒數計時、結果顯示）避免程式碼重複
- 確保所有模式有一致的介面，便於管理和擴展

### 2. 為什麼分離 Target 為獨立類別？

**決策**：將目標邏輯從訓練模式中分離出來

**理由**：
- 單一職責原則：Target 負責自己的繪製和碰撞檢測
- 可重用性：所有模式都可以使用相同的 Target 類別
- 易於測試：可以獨立測試 Target 的行為
- 擴展性：可以輕鬆建立特殊類型的目標（如 MovingTarget）

### 3. 為什麼每個模式有獨立的配置類別？

**決策**：為每個訓練模式建立專屬的配置類別

**理由**：
- 類型安全：每個模式只能訪問相關的配置參數
- 清晰性：明確顯示每個模式需要哪些配置
- 靈活性：不同模式可以有完全不同的配置需求
- 可維護性：修改一個模式的配置不影響其他模式

### 4. 為什麼使用 Factory Pattern 概念？

**決策**：透過 Mode Selector 返回訓練模式類別

**理由**：
- 解耦：主程式不需要知道所有訓練模式的細節
- 擴展性：新增模式只需在 Mode Selector 中註冊
- 一致性：所有模式透過相同的方式建立和啟動

### 5. 為什麼將 UI 組件分離？

**決策**：建立獨立的 `ui/` 目錄存放 UI 組件

**理由**：
- 關注點分離：UI 邏輯與遊戲邏輯分開
- 可重用性：Results Screen 可用於所有訓練模式
- 易於修改：UI 改動不影響核心遊戲邏輯
- 測試友好：可以獨立測試 UI 組件

## Future Enhancements

以下功能可在基礎架構完成後考慮新增：

1. **統計數據持久化**：將訓練記錄儲存到檔案或資料庫
2. **進度追蹤**：顯示玩家在不同模式下的進步曲線
3. **難度設定**：為每個模式提供簡單/中等/困難選項
4. **自訂模式**：允許玩家調整模式參數
5. **排行榜**：本地或線上排行榜系統
6. **成就系統**：解鎖成就和獎勵
7. **訓練計畫**：建議的訓練順序和目標
8. **音效和音樂**：增加聽覺反饋
9. **更多訓練模式**：如 Strafe Training、180° Flick 等
10. **多語言支援**：支援不同語言介面
