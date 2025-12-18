# Implementation Plan

- [x] 1. 建立核心基礎架構





  - 建立 `modes/` 目錄結構和 `__init__.py`
  - 實作 `modes/base.py` 中的 TrainingMode 抽象基礎類別，包含 `run()`, `show_countdown()`, `show_results()`, `is_game_over()` 方法
  - 定義抽象方法 `update()`, `render()`, `handle_event()` 供子類別實作
  - _Requirements: 1.1, 1.2, 1.3, 1.4_

- [x] 1.1 建立 Target 實體類別


  - 建立 `entities/` 目錄和 `__init__.py`
  - 在 `entities/target.py` 中實作 Target 類別，包含位置、半徑、顏色屬性
  - 實作 `draw()`, `contains_point()`, `distance_from_center()` 方法
  - 實作 MovingTarget 子類別，新增速度屬性和 `update()`, `bounce_off_walls()` 方法
  - _Requirements: 1.1, 3.2, 4.2_

- [x] 1.2 擴展配置系統


  - 在 `config.py` 中建立 ModeConfig 基礎類別
  - 實作 FlickConfig, TrackingConfig, SwitchingConfig, PrecisionConfig, ReactionConfig 配置類別
  - 為每個配置類別定義模式特定的參數（目標大小、速度、顏色等）
  - 新增配置驗證函數 `validate_config()`
  - _Requirements: 1.5, 9.1, 9.2, 9.3, 9.4, 9.5_


- [x] 1.3 增強 Recorder 類別

  - 在 `record.py` 中擴展 Recorder 類別，新增 `mode_name`, `reaction_times`, `tracking_accuracy`, `precision_scores`, `switch_times` 屬性
  - 實作 `record_hit()`, `record_miss()`, `record_tracking_frame()`, `record_precision()`, `record_switch()` 方法
  - 實作 `get_accuracy()`, `get_average_reaction_time()`, `get_statistics()`, `reset()` 方法
  - 確保除零保護和錯誤處理
  - _Requirements: 8.1, 8.2, 8.3, 8.4, 8.5_

- [x] 2. 重構 Flick 訓練模式





  - 建立 `modes/flick.py` 檔案
  - 實作 FlickMode 類別繼承自 TrainingMode
  - 將 `training.py` 中的 `flick_trainning()` 邏輯遷移到 FlickMode 的 `update()`, `render()`, `handle_event()` 方法
  - 實作 `spawn_target()` 方法處理目標生成邏輯（中心/隨機交替）
  - 使用 Target 類別替代原始的座標和半徑變數
  - 整合 FlickConfig 和 Recorder
  - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5_

- [x] 2.1 整合 Flick 模式到主程式


  - 修改 `main.py` 中的 flick_button 點擊處理
  - 建立 FlickMode 實例並呼叫 `run()` 方法
  - 確保倒數計時和結果顯示正常運作
  - 驗證遊戲體驗與原始版本一致
  - _Requirements: 2.5, 10.1, 10.2, 10.3, 10.4, 10.5_

- [ ]* 2.2 測試 Flick 模式重構
  - 撰寫單元測試驗證 FlickMode 的目標生成邏輯
  - 測試中心/隨機位置交替功能
  - 測試目標生命週期和自動消失機制
  - 手動測試完整遊戲流程確保功能一致性
  - _Requirements: 2.2, 2.3, 2.4, 2.5_

- [x] 3. 實作 Tracking 訓練模式





  - 建立 `modes/tracking.py` 檔案
  - 實作 TrackingMode 類別繼承自 TrainingMode
  - 在 `update()` 中實作移動目標邏輯，使用 MovingTarget 類別
  - 實作 `check_tracking()` 方法檢測游標是否在目標上
  - 在 `render()` 中繪製移動目標和追蹤準確度即時反饋
  - 使用 TrackingConfig 設定目標速度和追蹤閾值
  - 使用 Recorder 記錄追蹤時間和準確度
  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

- [ ]* 3.1 測試 Tracking 模式
  - 撰寫單元測試驗證 MovingTarget 的移動和反彈邏輯
  - 測試追蹤檢測的準確性
  - 測試追蹤準確度計算
  - 手動測試目標移動的流暢性和邊界反彈
  - _Requirements: 3.2, 3.3, 3.4, 3.5_


- [x] 4. 實作 Switching 訓練模式





  - 建立 `modes/switching.py` 檔案
  - 實作 SwitchingMode 類別繼承自 TrainingMode
  - 在初始化時生成多個目標（使用 SwitchingConfig.num_targets）
  - 實作 `activate_next_target()` 方法隨機選擇下一個活躍目標
  - 在 `handle_event()` 中處理點擊，檢查是否點中活躍目標
  - 在 `render()` 中以不同顏色繪製活躍和非活躍目標
  - 記錄每次切換的時間到 Recorder
  - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5_

- [ ]* 4.1 測試 Switching 模式
  - 撰寫單元測試驗證目標切換邏輯
  - 測試活躍目標選擇的隨機性
  - 測試切換時間記錄
  - 手動測試多目標顯示和視覺區分
  - _Requirements: 4.2, 4.3, 4.4, 4.5_

- [x] 5. 實作 Precision 訓練模式




  - 建立 `modes/precision.py` 檔案
  - 實作 PrecisionMode 類別繼承自 TrainingMode
  - 生成較小的目標（使用 PrecisionConfig 的 min_radius 和 max_radius）
  - 實作 `calculate_precision()` 方法計算點擊位置距離目標中心的距離
  - 在 `handle_event()` 中記錄命中位置並計算精準度分數
  - 在 `render()` 中顯示精準度百分比和視覺反饋
  - 為中心命中提供額外分數（使用 center_bonus_threshold）
  - _Requirements: 5.1, 5.2, 5.3, 5.4, 5.5_

- [ ]* 5.1 測試 Precision 模式
  - 撰寫單元測試驗證精準度計算邏輯
  - 測試中心命中獎勵機制
  - 測試不同命中位置的分數計算
  - 手動測試小目標的可見性和點擊體驗
  - _Requirements: 5.2, 5.3, 5.4, 5.5_

- [x] 6. 實作 Reaction 訓練模式





  - 建立 `modes/reaction.py` 檔案
  - 實作 ReactionMode 類別繼承自 TrainingMode
  - 實作 `schedule_next_target()` 方法在隨機延遲後生成目標
  - 在目標出現時記錄時間戳
  - 在 `handle_event()` 中計算反應時間（點擊時間 - 出現時間）
  - 在 `render()` 中顯示當前試驗數和反應時間
  - 完成指定數量的試驗後結束遊戲
  - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_

- [ ]* 6.1 測試 Reaction 模式
  - 撰寫單元測試驗證反應時間計算
  - 測試隨機延遲範圍
  - 測試試驗計數和遊戲結束條件
  - 手動測試反應時間的準確性
  - _Requirements: 6.2, 6.3, 6.4, 6.5_

- [x] 7. 建立模式選擇器 UI





  - 建立 `ui/` 目錄和 `__init__.py`
  - 建立 `ui/mode_selector.py` 檔案
  - 實作 ModeSelector 類別，顯示所有可用訓練模式的卡片
  - 為每個模式建立按鈕區域（Rect）和描述文字
  - 實作 `show()` 方法處理顯示和事件循環
  - 實作 `handle_click()` 方法返回選中的訓練模式類別
  - 設計視覺化的模式卡片佈局（參考設計文件中的 UI 草圖）
  - _Requirements: 7.1, 7.2, 7.3, 7.4_

- [x] 7.1 整合模式選擇器到主選單


  - 修改 `main.py`，新增「Training Modes」按鈕
  - 點擊按鈕時顯示 ModeSelector
  - 根據選擇的模式建立對應的訓練模式實例
  - 執行訓練模式並在結束後返回模式選擇器或主選單
  - _Requirements: 7.1, 7.2, 7.3, 7.5_

- [x] 8. 建立結果顯示畫面





  - 建立 `ui/results_screen.py` 檔案
  - 實作 ResultsScreen 類別
  - 實作 `show()` 方法接收統計數據字典並顯示結果
  - 顯示基礎統計：準確率、命中數、總目標數
  - 根據模式類型顯示特定統計（反應時間、追蹤準確度、精準度分數、切換時間）
  - 新增「返回主選單」和「重新開始」按鈕
  - 返回使用者選擇（"menu" 或 "retry"）
  - _Requirements: 8.2, 8.3, 8.4_


- [x] 8.1 整合結果畫面到訓練模式

  - 修改 TrainingMode 基礎類別的 `show_results()` 方法
  - 使用 ResultsScreen 顯示統計數據
  - 處理使用者選擇（重試或返回選單）
  - 確保所有訓練模式都使用統一的結果顯示
  - _Requirements: 8.2, 8.3, 7.5_

- [x] 9. 統一倒數計時功能





  - 將 `training.py` 中的 `reciprocal()` 函數遷移到 TrainingMode 基礎類別
  - 重新命名為 `show_countdown()` 並整合到 `run()` 方法中
  - 確保所有訓練模式使用相同的倒數計時視覺效果
  - 使用 ModeConfig 中的 countdown_duration 參數
  - 支援配置倒數計時的持續時間
  - _Requirements: 10.1, 10.2, 10.3, 10.4, 10.5_

- [x] 10. 更新主選單整合所有模式





  - 修改 `main.py` 的主選單佈局
  - 移除或保留原始的 Flick 按鈕（向後相容）
  - 新增「Training Modes」按鈕進入模式選擇器
  - 確保所有按鈕正確連接到對應功能
  - 測試從主選單到各個訓練模式的完整流程
  - _Requirements: 7.1, 7.2, 7.3_

- [x] 11. 程式碼清理和文件更新





  - 在所有新模組中新增 docstrings 和註解
  - 確保程式碼符合 Python 編碼規範（PEP 8）
  - 移除或標記 `training.py` 中的舊程式碼為已棄用
  - 更新專案 README（如果存在）說明新的訓練模式
  - 新增使用說明和模式描述
  - Hit總數會從2開始計算(錯誤)
  - flick模式當玩家沒有點到目標則視為沒命中，直接跳下一個並記數
  - 標題頁面將快速訓練部分刪除
  - _Requirements: 1.1, 1.2_

- [x] 11.1 修正錯誤







  - flick模式訓練開始時Hit總數應該從0開始，但目前會從1開始