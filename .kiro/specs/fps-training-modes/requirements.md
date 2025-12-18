# Requirements Document

## Introduction

本專案旨在重構現有的 FPS 訓練遊戲，建立可擴展的架構以支援多種訓練模式。目標是將現有的 flick training 模式重構為基於類別的系統，並新增多種訓練模式來提升玩家的瞄準技能。系統將提供統一的介面來管理不同的訓練模式，並記錄詳細的表現數據。

## Glossary

- **Training System**: 整個 FPS 訓練遊戲系統
- **Training Mode**: 特定類型的訓練模式（如 Flick、Tracking 等）
- **Target**: 玩家需要點擊或追蹤的遊戲目標物件
- **Recorder**: 記錄玩家表現數據的系統組件
- **Game Config**: 遊戲配置參數的資料結構
- **Mode Selector**: 允許玩家選擇訓練模式的使用者介面

## Requirements

### Requirement 1

**User Story:** 作為開發者，我想要建立一個可擴展的訓練模式架構，以便未來能輕鬆新增新的訓練模式

#### Acceptance Criteria

1. THE Training System SHALL provide a base class that defines the common interface for all training modes
2. WHEN a new training mode is created, THE Training System SHALL allow it to inherit from the base class without modifying existing code
3. THE Training System SHALL separate game logic, rendering, and event handling into distinct methods
4. THE Training System SHALL provide a common game loop that all training modes can utilize
5. THE Training System SHALL support mode-specific configuration parameters

### Requirement 2

**User Story:** 作為開發者，我想要重構現有的 flick training 功能，使其符合新的架構設計

#### Acceptance Criteria

1. THE Training System SHALL convert the existing flick_trainning function into a class-based implementation
2. THE Training System SHALL preserve all existing flick training functionality during refactoring
3. THE Training System SHALL maintain the same visual appearance and game mechanics as the original implementation
4. THE Training System SHALL use the base training mode class for the refactored flick training
5. WHEN the refactored flick training runs, THE Training System SHALL produce identical gameplay experience to the original version

### Requirement 3

**User Story:** 作為玩家，我想要使用 Tracking 訓練模式來練習追蹤移動目標的能力

#### Acceptance Criteria

1. THE Training System SHALL provide a Tracking training mode where targets move continuously across the screen
2. WHEN a target is active, THE Training System SHALL move it at a configurable speed
3. THE Training System SHALL require the player to keep their cursor on the moving target
4. THE Training System SHALL award points based on how long the player successfully tracks the target
5. THE Training System SHALL display real-time feedback showing tracking accuracy

### Requirement 4

**User Story:** 作為玩家，我想要使用 Switching 訓練模式來練習在多個目標間快速切換的能力

#### Acceptance Criteria

1. THE Training System SHALL provide a Switching training mode with multiple targets displayed simultaneously
2. WHEN the mode starts, THE Training System SHALL highlight one target as the active target
3. WHEN the player clicks the active target, THE Training System SHALL immediately highlight a different target
4. THE Training System SHALL record the time taken to switch between targets
5. THE Training System SHALL display at least 3 targets on screen at any time

### Requirement 5

**User Story:** 作為玩家，我想要使用 Precision 訓練模式來練習精確瞄準小目標的能力

#### Acceptance Criteria

1. THE Training System SHALL provide a Precision training mode with smaller targets than standard modes
2. THE Training System SHALL spawn targets with sizes between 20 and 40 pixels in diameter
3. WHEN a player clicks a target, THE Training System SHALL provide visual feedback indicating hit accuracy
4. THE Training System SHALL award bonus points for hitting the center of targets
5. THE Training System SHALL display a precision percentage based on hit locations

### Requirement 6

**User Story:** 作為玩家，我想要使用 Reaction 訓練模式來練習快速反應能力

#### Acceptance Criteria

1. THE Training System SHALL provide a Reaction training mode that measures click response time
2. WHEN a target appears, THE Training System SHALL record the exact timestamp
3. WHEN the player clicks the target, THE Training System SHALL calculate and display the reaction time in milliseconds
4. THE Training System SHALL display only one target at a time in reaction mode
5. THE Training System SHALL provide a delay between 500ms and 2000ms before spawning each new target

### Requirement 7

**User Story:** 作為玩家，我想要在開始訓練前選擇不同的訓練模式

#### Acceptance Criteria

1. THE Training System SHALL provide a mode selection interface accessible from the main menu
2. THE Training System SHALL display all available training modes with descriptions
3. WHEN a player selects a mode, THE Training System SHALL load the corresponding training mode
4. THE Training System SHALL show a preview or icon for each training mode
5. THE Training System SHALL allow the player to return to mode selection after completing a training session

### Requirement 8

**User Story:** 作為玩家，我想要查看每個訓練模式的詳細統計數據，以追蹤我的進步

#### Acceptance Criteria

1. THE Training System SHALL record mode-specific performance metrics for each training session
2. THE Training System SHALL track accuracy, reaction time, and hit count for all modes
3. WHEN a training session ends, THE Training System SHALL display a summary of performance statistics
4. THE Training System SHALL store historical data for each training mode separately
5. WHERE Tracking mode is active, THE Training System SHALL record average tracking accuracy percentage

### Requirement 9

**User Story:** 作為開發者，我想要為每個訓練模式提供獨立的配置選項

#### Acceptance Criteria

1. THE Training System SHALL support mode-specific configuration classes
2. THE Training System SHALL allow each mode to define its own configurable parameters
3. THE Training System SHALL load the appropriate configuration when a training mode is initialized
4. THE Training System SHALL maintain backward compatibility with the existing GameConfig class
5. THE Training System SHALL validate configuration parameters before starting a training mode

### Requirement 10

**User Story:** 作為玩家，我想要在所有訓練模式中看到一致的倒數計時和準備畫面

#### Acceptance Criteria

1. THE Training System SHALL display a countdown before each training session starts
2. THE Training System SHALL show "Get Ready!" message during the countdown
3. THE Training System SHALL use consistent visual styling across all training modes
4. THE Training System SHALL count down from 3 to 1 before starting gameplay
5. THE Training System SHALL allow the countdown duration to be configurable
