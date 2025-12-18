# FPS Training Lab

FPS Training Lab 是一個專為 FPS 遊戲玩家設計的瞄準訓練工具，提供多種訓練模式來提升不同方面的瞄準技能。

## 功能特色

- **五種訓練模式**：針對不同技能的專業訓練
- **詳細統計數據**：追蹤你的表現並查看進步
- **可自訂配置**：調整訓練參數以符合你的需求
- **直觀的使用者介面**：簡潔易用的圖形介面

## 訓練模式

### 1. Flick Training（快速點擊）
訓練快速瞄準和點擊能力。目標在中心和隨機位置交替出現，玩家需要在目標消失前快速點擊。

**訓練技能**：
- 快速瞄準
- 肌肉記憶
- 反射動作

**統計數據**：
- 準確率
- 命中數 / 總目標數

### 2. Tracking Training（追蹤訓練）
訓練持續追蹤移動目標的能力。目標會在螢幕上移動，玩家需要保持游標在目標上。

**訓練技能**：
- 平滑追蹤
- 預測移動
- 持續瞄準

**統計數據**：
- 追蹤準確度
- 追蹤時間

### 3. Switching Training（切換訓練）
訓練在多個目標間快速切換的能力。同時顯示多個目標，玩家需要快速點擊活躍目標。

**訓練技能**：
- 目標切換
- 視野掃描
- 快速反應

**統計數據**：
- 切換次數
- 平均切換時間

### 4. Precision Training（精準訓練）
訓練精確瞄準能力。使用較小的目標，點擊位置越接近中心分數越高。

**訓練技能**：
- 精確瞄準
- 微調控制
- 中心命中

**統計數據**：
- 平均精準度
- 命中數 / 總目標數

### 5. Reaction Training（反應訓練）
測試和訓練反應速度。目標在隨機延遲後出現，玩家需要盡快點擊。

**訓練技能**：
- 反應速度
- 注意力集中
- 快速決策

**統計數據**：
- 平均反應時間
- 最快/最慢反應時間

## 安裝與執行

### 系統需求
- Python 3.8 或更高版本
- pygame 函式庫

### 安裝步驟

1. 克隆或下載此專案：
```bash
git clone <repository-url>
cd fps-training-lab
```

2. 安裝依賴套件：
```bash
pip install pygame
```

3. 執行遊戲：
```bash
python src/main.py
```

## 使用說明

### 主選單
啟動遊戲後，你會看到主選單，包含以下選項：
- **Training Modes**：進入訓練模式選擇器
- **Settings**：調整遊戲設定
- **Quit**：退出遊戲

### 選擇訓練模式
點擊 "Training Modes" 按鈕，會顯示所有可用的訓練模式。每個模式都有簡短的描述，點擊卡片即可開始訓練。

### 訓練過程
1. **倒數計時**：訓練開始前會有 3 秒倒數計時
2. **訓練進行**：根據選擇的模式進行訓練
3. **結果顯示**：訓練結束後顯示詳細統計數據
4. **選擇動作**：可以選擇返回主選單或重新開始

### 鍵盤快捷鍵
在結果畫面：
- **ESC**：返回主選單
- **R**：重新開始訓練

## 專案結構

```
fps-training-lab/
├── src/
│   ├── main.py              # 主程式入口
│   ├── config.py            # 配置類別和常數
│   ├── record.py            # 記錄器類別
│   ├── setting.py           # 設定頁面
│   ├── training.py          # 舊訓練模式（已棄用）
│   ├── modes/               # 訓練模式模組
│   │   ├── base.py          # 基礎類別
│   │   ├── flick.py         # Flick 模式
│   │   ├── tracking.py      # Tracking 模式
│   │   ├── switching.py     # Switching 模式
│   │   ├── precision.py     # Precision 模式
│   │   └── reaction.py      # Reaction 模式
│   ├── entities/            # 遊戲實體
│   │   └── target.py        # 目標類別
│   └── ui/                  # UI 組件
│       ├── mode_selector.py # 模式選擇器
│       └── results_screen.py# 結果顯示畫面
└── README.md                # 本文件
```

## 自訂配置

你可以修改 `src/config.py` 中的配置類別來自訂訓練參數：

```python
@dataclass
class FlickConfig(ModeConfig):
    target_lifetime: float = 2.0  # 目標存在時間
    min_radius: int = 10          # 最小半徑
    max_radius: int = 40          # 最大半徑
    # ... 更多參數
```

每個訓練模式都有專屬的配置類別，你可以根據需求調整參數。

## 開發指南

### 新增訓練模式

1. 在 `src/modes/` 目錄下建立新的模式檔案
2. 繼承 `TrainingMode` 基礎類別
3. 實作必要的抽象方法：`update()`, `render()`, `handle_event()`
4. 在 `config.py` 中建立配置類別
5. 在 `main.py` 和 `ui/mode_selector.py` 中註冊新模式

### 程式碼規範

本專案遵循 PEP 8 Python 編碼規範：
- 使用 4 個空格縮排
- 類別名稱使用 PascalCase
- 函數和變數名稱使用 snake_case
- 所有模組、類別、函數都應有 docstring

## 貢獻

歡迎提交 Issue 和 Pull Request！

## 授權

本專案採用 MIT 授權條款。

## 更新日誌

### Version 2.0
- 重構為物件導向架構
- 新增四種訓練模式（Tracking、Switching、Precision、Reaction）
- 實作模式選擇器 UI
- 增強統計數據記錄
- 統一結果顯示畫面
- 完整的 docstring 和註解

### Version 1.0
- 基礎 Flick 訓練模式
- 簡單的統計記錄

## 聯絡方式

如有問題或建議，請透過 Issue 系統聯絡我們。
