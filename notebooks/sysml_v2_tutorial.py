import marimo

__generated_with = "0.9.0"
app = marimo.App(width="medium")


@app.cell
def __():
    """
    # 🚀 SysML v2 完全チュートリアル
    ## 目標達成システムのモデリングで学ぶシステムズエンジニアリング

    **対象者**: システムモデリング初学者
    **目標**: 身近な目標達成（ダイエット・筋力向上）をモデリングしながらSysML v2を習得
    """
    import marimo as mo
    mo.md("""
    ## なぜSysML v2を学ぶのか？
    
    ### 🎯 このチュートリアルの目的
    1. **システム思考を身につける** - 複雑な目標を構造化して理解する
    2. **明確な計画を立てる** - 曖昧な目標を具体的な要求とシステムに変換
    3. **検証可能な設計** - 目標達成を客観的に評価できる仕組みを作る
    
    ### 📚 学習の流れ
    ```
    基本概念 → 目標のモデリング → システム統合 → 
    進化とシナリオ → 最適化 → トレードオフ分析 → 実践演習
    ```
    
    ### ⚙️ SysML v2の特徴
    - **テキストベース**: プログラムのようにモデルを記述
    - **API連携**: Pythonから直接操作可能
    - **厳密性**: 曖昧さのない定義が可能
    - **検証可能**: 要求を満たしているか自動チェック
    
    ### 💪 今日のシナリオ
    **「3ヶ月後の結婚式までに、体重を7kg落として体脂肪率を18%以下にし、
    ベンチプレス80kgを挙げられるようになりたい」**
    
    この具体的な目標を、SysML v2でどうモデリングするか学びましょう！
    """)
    return mo,


@app.cell
def _imports():
    # 必要なライブラリのインポート
    import json
    from dataclasses import dataclass, field
    from typing import List, Dict, Optional
    from datetime import datetime, timedelta
    import math
    import random

    print("✅ 環境セットアップ完了")
    return Dict, List, Optional, dataclass, datetime, field, json, math, random, timedelta


@app.cell
def __(mo):
    """
    パート1: SysML v2の基本概念
    """
    mo.md("""
    # 📖 Part 1: 基本概念の理解
    
    ## SysML v2の主要な要素
    
    ### 1. Package（パッケージ）
    モデル要素を整理するための名前空間
    ```
    例: 「フィットネス変革システム」というパッケージ
    ```
    
    ### 2. Part Definition（パート定義）
    システムの構成要素の「型」を定義
    ```
    例: 「トレーニングメニュー」「食事プラン」「進捗記録」
    ```
    
    ### 3. Part Usage（パート使用）
    定義された型の「インスタンス」
    ```
    例: 「月曜日の胸トレ」「今日の朝食」
    ```
    
    ### 4. Requirement（要求）
    システムが満たすべき条件
    ```
    例: 「3ヶ月で体重を7kg減らすこと」
    ```
    
    ### 5. Attribute（属性）
    要素の性質を表す値
    ```
    例: 体重、体脂肪率、筋力レベル
    ```
    
    ### 6. Constraint（制約）
    システムの振る舞いを制限する条件
    ```
    例: 「総カロリーは基礎代謝 + 運動消費 - 目標減量分」
    ```
    """)
    return


@app.cell
def __(mo):
    """
    目標の定義
    """
    mo.md("""
    # 🎯 Part 2: 目標のモデリング（Requirements）
    
    ## 曖昧な目標 → 明確な要求へ
    
    ### ❌ 曖昧な目標
    「痩せたい」「筋肉をつけたい」「かっこよくなりたい」
    
    ### ✅ 明確な要求
    1. **期限**: 2025年11月18日（12週間後）
    2. **体重目標**: 現在75kg → 68kg（-7kg）
    3. **体脂肪率**: 現在23% → 18%以下
    4. **筋力目標**: ベンチプレス60kg → 80kg
    5. **制約**: 週4回のトレーニング時間を確保
    
    これをSysML v2でモデリングします。
    """)
    return


@app.cell
def __(mo):
    """
    SysML v2とPython実装の関係
    """
    mo.md("""
    ## 🔍 SysML v2とPythonの役割分担
    
    このチュートリアルでは、2つの表現を並行して使用します：
    
    ### 📐 SysML v2モデル（What - 何を作るか）
    - システムの**構造・要求・制約**を定義
    - チーム間で共有できる共通言語
    - ツールに依存しない抽象的な設計
    - **役割**: 「このシステムは何であるべきか」を定義
```
    例: requirement weightLossReq {
        attribute targetWeight: Real = 68.0;
    }
```
    
    ### 🐍 Python実装（How - どう実現するか）
    - SysML v2で定義したモデルを**実行可能なコード**に変換
    - 実際の計算・シミュレーション・検証を実行
    - **役割**: 「どのように動作するか」を実装
```python
    例: @dataclass
    class FitnessGoal:
        target_weight: float = 68.0
```
    
    ### 🔄 MBSE（Model-Based Systems Engineering）の実践
```
    SysML v2モデル（設計）→ Python実装（検証）→ フィードバック → モデル改善
```
    
    この往復により、**設計と実装の一貫性**を保ちます。
    
    ---
    
    それでは、要求定義から始めましょう！
    """)
    return


@app.cell
def __(dataclass, datetime, timedelta):
    """
    要求のモデル定義
    """

    sysml_requirements = """
    package FitnessTransformationRequirements {
        
        // ミッション要求
        requirement def MissionRequirement {
            doc /* フィットネス変革の最上位要求 */
            attribute deadline: DateTime;
        }
        
        requirement mainGoal: MissionRequirement {
            doc /* 3ヶ月後の結婚式でベストコンディションになる */
            attribute deadline = "2025-11-18";
        }
        
        // 体重要求
        requirement weightLossReq {
            doc /* 体重を75kgから68kgに削減すること */
            
            attribute currentWeight: Real = 75.0;
            attribute targetWeight: Real = 68.0;
            attribute weightLoss: Real = 7.0;
            
            require constraint {
                targetWeight == currentWeight - weightLoss
            }
        }
        
        // 体脂肪率要求
        requirement bodyFatReq {
            doc /* 体脂肪率を18%以下にすること */
            
            attribute currentBodyFat: Real = 23.0;
            attribute targetBodyFat: Real = 18.0;
            
            require constraint {
                targetBodyFat <= 18.0
            }
        }
        
        // 筋力要求
        requirement strengthReq {
            doc /* ベンチプレスで80kgを挙上できること */
            
            attribute currentBenchPress: Real = 60.0;
            attribute targetBenchPress: Real = 80.0;
            attribute strengthGain: Real = 20.0;
            
            require constraint {
                targetBenchPress >= 80.0
            }
        }
        
        // 時間制約
        requirement timeConstraint {
            doc /* 週4回、各60-90分のトレーニング時間を確保 */
            
            attribute weeklyFrequency: Integer = 4;
            attribute sessionDuration: Real = 75.0;  // 分
            
            require constraint {
                weeklyFrequency >= 4 and
                sessionDuration >= 60.0 and
                sessionDuration <= 90.0
            }
        }
        
        // 健康制約
        requirement healthConstraint {
            doc /* 健康的な減量ペースを守る */
            
            attribute weeklyWeightLossRate: Real = 0.5;  // kg/week
            
            require constraint {
                weeklyWeightLossRate <= 1.0  // 週1kg以上は危険
            }
        }
    }
    """

    print("📝 要求のSysML v2定義:")
    print(sysml_requirements)

    # Python実装
    @dataclass
    class FitnessGoal:
        """フィットネス目標の要求定義"""
        name: str
        deadline: datetime

        # 現在の状態
        current_weight: float  # kg
        current_body_fat: float  # %
        current_bench_press: float  # kg

        # 目標
        target_weight: float  # kg
        target_body_fat: float  # %
        target_bench_press: float  # kg

        # 制約
        weekly_training_frequency: int = 4
        session_duration: float = 75.0  # 分

        @property
        def weight_loss(self):
            return self.current_weight - self.target_weight

        @property
        def strength_gain(self):
            return self.target_bench_press - self.current_bench_press

        @property
        def weeks_available(self):
            return (self.deadline - datetime.now()).days / 7

        @property
        def weekly_weight_loss_required(self):
            return self.weight_loss / self.weeks_available if self.weeks_available > 0 else 0

        def validate_requirements(self):
            """要求が実現可能かチェック"""
            results = []

            # 減量ペースの検証
            if self.weekly_weight_loss_required <= 1.0:
                results.append("✅ 減量ペース: 健康的な範囲内")
            else:
                results.append(
                    f"❌ 減量ペース: 週{self.weekly_weight_loss_required:.2f}kgは急激すぎる")

            # 期間の検証
            if self.weeks_available >= 8:
                results.append(f"✅ 期間: {self.weeks_available:.1f}週間は十分")
            else:
                results.append(f"⚠️ 期間: {self.weeks_available:.1f}週間は短い")

            # トレーニング頻度の検証
            if self.weekly_training_frequency >= 3:
                results.append("✅ トレーニング頻度: 適切")
            else:
                results.append("❌ トレーニング頻度: 不足")

            return results

    # 具体的な目標を設定
    my_goal = FitnessGoal(
        name="結婚式に向けた身体改造",
        deadline=datetime(2025, 11, 18),
        current_weight=75.0,
        current_body_fat=23.0,
        current_bench_press=60.0,
        target_weight=68.0,
        target_body_fat=18.0,
        target_bench_press=80.0
    )

    print("\n✅ 目標設定完了")
    return FitnessGoal, my_goal, sysml_requirements


@app.cell
def __(mo, my_goal):
    """
    目標の検証
    """
    validation = my_goal.validate_requirements()
    validation_text = "\n".join([f"- {v}" for v in validation])

    mo.md(f"""
    ## 📋 設定した目標
    
    ### 🎯 ミッション
    **{my_goal.name}**
    
    ### 📅 期限
    {my_goal.deadline.strftime('%Y年%m月%d日')} まで（あと {my_goal.weeks_available:.1f} 週間）
    
    ### 📊 現在の状態 → 目標
    | 項目 | 現在 | 目標 | 変化 |
    |------|------|------|------|
    | 体重 | {my_goal.current_weight} kg | {my_goal.target_weight} kg | **-{my_goal.weight_loss} kg** |
    | 体脂肪率 | {my_goal.current_body_fat}% | {my_goal.target_body_fat}% | **-{my_goal.current_body_fat - my_goal.target_body_fat}%** |
    | ベンチプレス | {my_goal.current_bench_press} kg | {my_goal.target_bench_press} kg | **+{my_goal.strength_gain} kg** |
    
    ### ⚙️ 制約条件
    - トレーニング頻度: 週{my_goal.weekly_training_frequency}回
    - セッション時間: {my_goal.session_duration}分/回
    - 必要な週間減量ペース: {my_goal.weekly_weight_loss_required:.2f} kg/週
    
    ### 🔍 要求検証結果
    {validation_text}
    
    ---
    
    **💡 学んだこと**: 
    - 曖昧な目標を数値化・具体化した
    - 実現可能性を客観的に評価できる
    - 制約を明示することでリスクを事前に把握
    """)
    return validation, validation_text


@app.cell
def __(mo):
    """
    システム構成要素の定義
    """
    mo.md("""
    # 🏗️ Part 3: システム構成（Part Definitions）
    
    ## 目標達成に必要な要素
    
    目標を達成するには、複数のサブシステムが協調して動作する必要があります：
    
    1. **トレーニングシステム** - 筋力向上と代謝アップ
    2. **栄養管理システム** - カロリーとマクロ栄養素の最適化
    3. **進捗追跡システム** - 測定と評価
    4. **回復管理システム** - 休息と睡眠
    
    それぞれをモデリングしていきます。
    """)
    return


@app.cell
def _training_system(dataclass, field, List):
    """
    トレーニングシステムの詳細モデル
    """

    sysml_training_system = """
    package TrainingSystem {
        
        part def Exercise {
            attribute name: String;
            attribute type: String;  // 筋力、有酸素、機能的
            attribute targetMuscle: String;
            attribute sets: Integer;
            attribute reps: Integer;
            attribute weight: Real;  // kg
            attribute restTime: Real;  // 秒
            attribute caloriesBurnedPerSet: Real;
            
            // 派生属性: トレーニングボリューム
            attribute volume: Real = sets * reps * weight;
        }
        
        part def TrainingSession {
            attribute date: String;
            attribute sessionType: String;  // プッシュ、プル、レッグ
            attribute duration: Real;  // 分
            
            part exercises: Exercise[3..8];
            
            // 派生属性
            attribute totalVolume: Real = sum(exercises.volume);
            attribute totalCaloriesBurned: Real = sum(exercises.caloriesBurnedPerSet * exercises.sets);
        }
        
        part def TrainingProgram {
            attribute programName: String;
            attribute weeklyFrequency: Integer;
            attribute progressionScheme: String;  // リニア、波状、etc
            
            part sessions: TrainingSession[1..*];
            
            // 制約: プログレッシブオーバーロード
            assert constraint progressiveOverload {
                // 週ごとにボリュームまたは重量が増加
                forall week in weeks {
                    week.totalVolume >= previousWeek.totalVolume * 1.02
                }
            }
        }
    }
    """

    print("📝 トレーニングシステムのSysML v2定義")

    @dataclass
    class Exercise:
        name: str
        exercise_type: str  # strength, cardio, functional
        target_muscle: str
        sets: int
        reps: int
        weight: float  # kg
        rest_time: float  # 秒
        calories_per_set: float = 15.0  # 概算

        @property
        def volume(self):
            """トレーニングボリューム（セット×レップ×重量）"""
            return self.sets * self.reps * self.weight

        @property
        def total_calories(self):
            """このエクササイズでの総消費カロリー"""
            return self.calories_per_set * self.sets

    @dataclass
    class TrainingSession:
        date: str
        session_type: str  # Push, Pull, Legs, Upper, Lower
        duration: float
        exercises: List = field(default_factory=list)

        @property
        def total_volume(self):
            return sum(ex.volume for ex in self.exercises)

        @property
        def total_calories_burned(self):
            return sum(ex.total_calories for ex in self.exercises)

        @property
        def exercise_count(self):
            return len(self.exercises)

    @dataclass
    class TrainingProgram:
        program_name: str
        weekly_frequency: int
        progression_scheme: str
        weeks: List = field(default_factory=list)

        def add_week(self, sessions: List[TrainingSession]):
            """週のトレーニングを追加"""
            self.weeks.append(sessions)

        def get_weekly_volume(self, week_number):
            """指定週の総ボリュームを取得"""
            if week_number < len(self.weeks):
                return sum(session.total_volume for session in self.weeks[week_number])
            return 0

        def validate_progressive_overload(self):
            """プログレッシブオーバーロードを検証"""
            if len(self.weeks) < 2:
                return True, []

            results = []
            for i in range(1, len(self.weeks)):
                current = self.get_weekly_volume(i)
                previous = self.get_weekly_volume(i-1)
                increase = ((current - previous) / previous *
                            100) if previous > 0 else 0

                if current >= previous * 1.02:
                    results.append(f"✅ 週{i+1}: ボリューム増加 (+{increase:.1f}%)")
                else:
                    results.append(
                        f"⚠️ 週{i+1}: ボリューム停滞または減少 ({increase:+.1f}%)")

            return all("✅" in r for r in results), results

    print("✅ トレーニングシステム実装完了")
    return (
        Exercise,
        TrainingProgram,
        TrainingSession,
        sysml_training_system,
    )


@app.cell
def _(Exercise, TrainingProgram, TrainingSession, mo, List):
    """
    12週間のトレーニングプログラム作成
    """

    # 週1のプッシュセッション（胸・肩・三頭）
    def create_push_session(week, base_weight=60):
        """プッシュセッションを作成（プログレッシブオーバーロード適用）"""
        weight_multiplier = 1 + (week * 0.025)  # 週ごとに2.5%増加

        return TrainingSession(
            date=f"2025-W{week:02d}-Mon",
            session_type="Push",
            duration=75.0,
            exercises=[
                Exercise("ベンチプレス", "strength", "胸", 4, 8,
                         base_weight * weight_multiplier, 120, 20),
                Exercise("ダンベルプレス", "strength", "胸", 3, 10,
                         30 * weight_multiplier, 90, 15),
                Exercise("ショルダープレス", "strength", "肩", 3, 10,
                         40 * weight_multiplier, 90, 15),
                Exercise("トライセップスプッシュダウン", "strength", "三頭", 3,
                         12, 30 * weight_multiplier, 60, 10),
            ]
        )

    # 週2のプルセッション（背中・二頭）
    def create_pull_session(week, base_weight=70):
        weight_multiplier = 1 + (week * 0.025)

        return TrainingSession(
            date=f"2025-W{week:02d}-Wed",
            session_type="Pull",
            duration=70.0,
            exercises=[
                Exercise("デッドリフト", "strength", "背中", 4, 6,
                         base_weight * weight_multiplier, 180, 25),
                Exercise("ラットプルダウン", "strength", "背中", 3,
                         10, 50 * weight_multiplier, 90, 15),
                Exercise("バーベルロウ", "strength", "背中", 3, 8,
                         60 * weight_multiplier, 90, 15),
                Exercise("バイセップスカール", "strength", "二頭", 3,
                         12, 20 * weight_multiplier, 60, 10),
            ]
        )

    # 週3のレッグセッション
    def create_leg_session(week, base_weight=80):
        weight_multiplier = 1 + (week * 0.025)

        return TrainingSession(
            date=f"2025-W{week:02d}-Fri",
            session_type="Legs",
            duration=80.0,
            exercises=[
                Exercise("スクワット", "strength", "脚", 4, 8,
                         base_weight * weight_multiplier, 150, 25),
                Exercise("レッグプレス", "strength", "脚", 3, 12,
                         150 * weight_multiplier, 90, 20),
                Exercise("ルーマニアンデッドリフト", "strength", "ハムストリング",
                         3, 10, 60 * weight_multiplier, 90, 15),
                Exercise("レッグカール", "strength", "ハムストリング", 3,
                         12, 40 * weight_multiplier, 60, 12),
            ]
        )

    # 週4の有酸素+補助
    def create_cardio_session(week):
        return TrainingSession(
            date=f"2025-W{week:02d}-Sat",
            session_type="Cardio",
            duration=45.0,
            exercises=[
                Exercise("インターバルランニング", "cardio", "全身", 1, 30, 0, 60, 300),
                Exercise("プランク", "functional", "コア", 3, 60, 0, 30, 5),
                Exercise("サイドプランク", "functional", "コア", 3, 45, 0, 30, 5),
            ]
        )

    # 12週間のプログラムを構築
    def build_transformation_program():
        program = TrainingProgram(
            program_name="12週間ボディトランスフォーメーション",
            weekly_frequency=4,
            progression_scheme="Linear Periodization"
        )

        # 最初の4週間を作成（サンプル）
        for week_num in range(4):
            weekly_sessions = [
                create_push_session(week_num),
                create_pull_session(week_num),
                create_leg_session(week_num),
                create_cardio_session(week_num)
            ]
            program.add_week(weekly_sessions)

        return program

    transformation_program = build_transformation_program()

    # プログレッシブオーバーロードの検証
    overload_ok, overload_results = transformation_program.validate_progressive_overload()

    # 週1の詳細を表示
    week1_push = transformation_program.weeks[0][0]
    week4_push = transformation_program.weeks[3][0]

    mo.md(f"""
    ## 🏋️ 12週間トレーニングプログラム
    
    ### プログラム概要
    - **名前**: {transformation_program.program_name}
    - **頻度**: 週{transformation_program.weekly_frequency}回
    - **方式**: {transformation_program.progression_scheme}
    
    ### 📅 週間スケジュール
    - **月曜**: プッシュ（胸・肩・三頭）
    - **水曜**: プル（背中・二頭）
    - **金曜**: レッグ（脚・ハムストリング）
    - **土曜**: 有酸素+コア
    
    ### 📈 プログレッシブオーバーロード検証
    {chr(10).join([f"- {r}" for r in overload_results])}
    
    ---
    
    ### 第1週 vs 第4週の比較（プッシュセッション）
    
    #### 第1週のベンチプレス
    - セット×レップ: {week1_push.exercises[0].sets} × {week1_push.exercises[0].reps}
    - 重量: {week1_push.exercises[0].weight:.1f} kg
    - ボリューム: {week1_push.exercises[0].volume:.0f} kg
    
    #### 第4週のベンチプレス
    - セット×レップ: {week4_push.exercises[0].sets} × {week4_push.exercises[0].reps}
    - 重量: {week4_push.exercises[0].weight:.1f} kg
    - ボリューム: {week4_push.exercises[0].volume:.0f} kg
    
    **重量増加**: {week4_push.exercises[0].weight - week1_push.exercises[0].weight:.1f} kg ({(week4_push.exercises[0].weight / week1_push.exercises[0].weight - 1) * 100:.1f}%)
    
    ---
    
    **💡 学んだこと**:
    - プログレッシブオーバーロード（漸進的負荷）の原則をモデル化
    - 週ごとの進捗を定量的に追跡
    - システムとして一貫性のあるプログラムを構築
    """)
    return (
        create_cardio_session,
        create_leg_session,
        create_pull_session,
        create_push_session,
        overload_ok,
        overload_results,
        transformation_program,
        week1_push,
        week4_push,
    )


@app.cell
def _nutrition_system(dataclass, field, List):
    """
    栄養管理システムの詳細モデル
    """

    sysml_nutrition_system = """
    package NutritionSystem {
        
        part def Nutrient {
            attribute name: String;
            attribute amount: Real;  // グラム
            attribute caloriesPerGram: Real;
            
            attribute totalCalories: Real = amount * caloriesPerGram;
        }
        
        part def Meal {
            attribute mealType: String;
            attribute time: String;
            
            part protein: Nutrient;
            part carbs: Nutrient;
            part fat: Nutrient;
            
            attribute totalCalories: Real = 
                protein.totalCalories + carbs.totalCalories + fat.totalCalories;
        }
        
        part def DailyNutrition {
            attribute date: String;
            
            part meals: Meal[3..6];
            
            // 派生属性
            attribute totalCalories: Real = sum(meals.totalCalories);
            attribute totalProtein: Real = sum(meals.protein.amount);
            attribute totalCarbs: Real = sum(meals.carbs.amount);
            attribute totalFat: Real = sum(meals.fat.amount);
        }
        
        part def NutritionPlan {
            attribute planName: String;
            attribute dailyCalorieTarget: Real;
            attribute proteinTarget: Real;  // g/kg体重
            
            part days: DailyNutrition[1..*];
            
            // 制約: カロリー目標
            assert constraint calorieBalance {
                forall day in days {
                    day.totalCalories >= dailyCalorieTarget * 0.95 and
                    day.totalCalories <= dailyCalorieTarget * 1.05
                }
            }
            
            // 制約: タンパク質要求
            assert constraint proteinRequirement {
                forall day in days {
                    day.totalProtein >= bodyWeight * proteinTarget
                }
            }
        }
    }
    """

    print("📝 栄養管理システムのSysML v2定義")

    @dataclass
    class Nutrient:
        name: str  # Protein, Carbs, Fat
        amount: float  # グラム
        calories_per_gram: float  # タンパク質=4, 炭水化物=4, 脂質=9

        @property
        def total_calories(self):
            return self.amount * self.calories_per_gram

    @dataclass
    class Meal:
        meal_type: str
        time: str
        protein: Nutrient
        carbs: Nutrient
        fat: Nutrient

        @property
        def total_calories(self):
            return self.protein.total_calories + self.carbs.total_calories + self.fat.total_calories

        @property
        def macro_ratio(self):
            """マクロ栄養素の比率（P:C:F）"""
            p = self.protein.amount
            c = self.carbs.amount
            f = self.fat.amount
            total = p + c + f
            if total > 0:
                return f"{p/total*100:.0f}:{c/total*100:.0f}:{f/total*100:.0f}"
            return "0:0:0"

    @dataclass
    class DailyNutrition:
        date: str
        meals: List = field(default_factory=list)

        @property
        def total_calories(self):
            return sum(m.total_calories for m in self.meals)

        @property
        def total_protein(self):
            return sum(m.protein.amount for m in self.meals)

        @property
        def total_carbs(self):
            return sum(m.carbs.amount for m in self.meals)

        @property
        def total_fat(self):
            return sum(m.fat.amount for m in self.meals)

    @dataclass
    class NutritionPlan:
        plan_name: str
        daily_calorie_target: float
        protein_target: float  # g/kg
        body_weight: float  # kg
        days: List = field(default_factory=list)

        def add_day(self, day: DailyNutrition):
            self.days.append(day)

        def validate_calorie_balance(self):
            """カロリーバランスを検証"""
            results = []
            for i, day in enumerate(self.days):
                lower = self.daily_calorie_target * 0.95
                upper = self.daily_calorie_target * 1.05

                if lower <= day.total_calories <= upper:
                    results.append(
                        f"✅ Day {i+1}: {day.total_calories:.0f} kcal（目標内）")
                else:
                    diff = day.total_calories - self.daily_calorie_target
                    results.append(
                        f"⚠️ Day {i+1}: {day.total_calories:.0f} kcal（{diff:+.0f} kcal）")

            return results

        def validate_protein_requirement(self):
            """タンパク質要求を検証"""
            required = self.body_weight * self.protein_target
            results = []

            for i, day in enumerate(self.days):
                if day.total_protein >= required:
                    results.append(
                        f"✅ Day {i+1}: {day.total_protein:.1f}g（必要量 {required:.1f}g）")
                else:
                    shortage = required - day.total_protein
                    results.append(
                        f"❌ Day {i+1}: {day.total_protein:.1f}g（不足 {shortage:.1f}g）")

            return results

    print("✅ 栄養管理システム実装完了")
    return (
        DailyNutrition,
        Meal,
        Nutrient,
        NutritionPlan,
        sysml_nutrition_system,
    )


@app.cell
def _(
    DailyNutrition,
    Meal,
    Nutrient,
    NutritionPlan,
    mo,
    my_goal,
):
    """
    カロリー計算と栄養プラン作成
    """

    # カロリー計算
    def calculate_tdee(weight, body_fat_percentage, activity_level="moderate"):
        """総消費カロリー（TDEE）を計算"""
        # 除脂肪体重
        lean_mass = weight * (1 - body_fat_percentage / 100)

        # Katch-McArdle式で基礎代謝を計算
        bmr = 370 + (21.6 * lean_mass)

        # 活動レベル係数
        activity_multipliers = {
            "sedentary": 1.2,
            "light": 1.375,
            "moderate": 1.55,
            "active": 1.725,
            "very_active": 1.9
        }

        tdee = bmr * activity_multipliers.get(activity_level, 1.55)
        return bmr, tdee

    # 現在のTDEE
    current_bmr, current_tdee = calculate_tdee(
        my_goal.current_weight,
        my_goal.current_body_fat,
        "moderate"  # 週4回トレーニング
    )

    # 減量に必要なカロリー欠損
    # 7kg × 7700kcal/kg = 53,900kcal を 12週間（84日）で
    total_deficit_needed = my_goal.weight_loss * 7700  # kcal
    daily_deficit = total_deficit_needed / (my_goal.weeks_available * 7)
    target_daily_calories = current_tdee - daily_deficit

    # タンパク質目標: 減量中は体重×2.0g
    protein_per_kg = 2.0

    # 典型的な1日の食事プランを作成
    def create_daily_meal_plan(calorie_target, protein_target_g):
        """カロリーとタンパク質目標に基づいた食事プランを作成"""

        # マクロ配分: タンパク質30%, 炭水化物40%, 脂質30%
        protein_calories = calorie_target * 0.30
        carbs_calories = calorie_target * 0.40
        fat_calories = calorie_target * 0.30

        protein_g = protein_calories / 4
        carbs_g = carbs_calories / 4
        fat_g = fat_calories / 9

        breakfast = Meal(
            "朝食", "07:00",
            Nutrient("Protein", protein_g * 0.25, 4),
            Nutrient("Carbs", carbs_g * 0.30, 4),
            Nutrient("Fat", fat_g * 0.25, 9)
        )

        lunch = Meal(
            "昼食", "12:30",
            Nutrient("Protein", protein_g * 0.35, 4),
            Nutrient("Carbs", carbs_g * 0.40, 4),
            Nutrient("Fat", fat_g * 0.35, 9)
        )

        snack = Meal(
            "間食", "16:00",
            Nutrient("Protein", protein_g * 0.15, 4),
            Nutrient("Carbs", carbs_g * 0.10, 4),
            Nutrient("Fat", fat_g * 0.15, 9)
        )

        dinner = Meal(
            "夕食", "19:30",
            Nutrient("Protein", protein_g * 0.25, 4),
            Nutrient("Carbs", carbs_g * 0.20, 4),
            Nutrient("Fat", fat_g * 0.25, 9)
        )

        return [breakfast, lunch, snack, dinner]

    # 栄養プランを作成
    def create_nutrition_plan():
        plan = NutritionPlan(
            plan_name="12週間カッティングプラン",
            daily_calorie_target=target_daily_calories,
            protein_target=protein_per_kg,
            body_weight=my_goal.current_weight
        )

        # 最初の7日間のプランを作成
        for day_num in range(7):
            daily_meals = create_daily_meal_plan(
                target_daily_calories,
                my_goal.current_weight * protein_per_kg
            )
            daily_nutrition = DailyNutrition(
                date=f"2025-10-{19+day_num:02d}",
                meals=daily_meals
            )
            plan.add_day(daily_nutrition)

        return plan

    nutrition_plan = create_nutrition_plan()

    # 検証
    calorie_validation = nutrition_plan.validate_calorie_balance()
    protein_validation = nutrition_plan.validate_protein_requirement()

    # サンプル日の詳細
    sample_day = nutrition_plan.days[0]

    mo.md(f"""
    ## 🍽️ 栄養管理システムと計算
    
    ### 📊 カロリー計算
    
    #### 現在の消費カロリー
    - **基礎代謝（BMR）**: {current_bmr:.0f} kcal/日
    - **総消費カロリー（TDEE）**: {current_tdee:.0f} kcal/日
      - 活動レベル: 中程度（週4回トレーニング）
    
    #### 減量に必要な計算
    - **総カロリー欠損**: {total_deficit_needed:.0f} kcal（{my_goal.weight_loss}kg × 7700kcal/kg）
    - **1日の必要欠損**: {daily_deficit:.0f} kcal
    - **目標摂取カロリー**: {target_daily_calories:.0f} kcal/日
    
    #### マクロ栄養素目標
    - **タンパク質**: {my_goal.current_weight * protein_per_kg:.0f}g/日（{protein_per_kg}g/kg × {my_goal.current_weight}kg）
    - **炭水化物**: {target_daily_calories * 0.40 / 4:.0f}g/日（カロリーの40%）
    - **脂質**: {target_daily_calories * 0.30 / 9:.0f}g/日（カロリーの30%）
    
    ---
    
    ### 🍱 典型的な1日の食事プラン
    
    | 食事 | 時間 | カロリー | P:C:F比率 |
    |------|------|---------|----------|
    | {sample_day.meals[0].meal_type} | {sample_day.meals[0].time} | {sample_day.meals[0].total_calories:.0f} kcal | {sample_day.meals[0].macro_ratio} |
    | {sample_day.meals[1].meal_type} | {sample_day.meals[1].time} | {sample_day.meals[1].total_calories:.0f} kcal | {sample_day.meals[1].macro_ratio} |
    | {sample_day.meals[2].meal_type} | {sample_day.meals[2].time} | {sample_day.meals[2].total_calories:.0f} kcal | {sample_day.meals[2].macro_ratio} |
    | {sample_day.meals[3].meal_type} | {sample_day.meals[3].time} | {sample_day.meals[3].total_calories:.0f} kcal | {sample_day.meals[3].macro_ratio} |
    | **合計** | - | **{sample_day.total_calories:.0f} kcal** | - |
    
    #### 1日の栄養素合計
    - タンパク質: {sample_day.total_protein:.1f}g
    - 炭水化物: {sample_day.total_carbs:.1f}g
    - 脂質: {sample_day.total_fat:.1f}g
    
    ---
    
    ### 🔍 検証結果（最初の7日間）
    
    #### カロリーバランス
    {chr(10).join([f"- {v}" for v in calorie_validation[:3]])}
    
    #### タンパク質要求
    {chr(10).join([f"- {v}" for v in protein_validation[:3]])}
    
    ---
    
    **💡 学んだこと**:
    - 科学的な計算式でカロリー目標を設定
    - マクロ栄養素のバランスを定量的に管理
    - 目標達成に必要な具体的な数値を導出
    """)
    return (
        calculate_tdee,
        calorie_validation,
        create_daily_meal_plan,
        current_bmr,
        current_tdee,
        daily_deficit,
        nutrition_plan,
        protein_per_kg,
        protein_validation,
        sample_day,
        target_daily_calories,
        total_deficit_needed,
    )


@app.cell
def __(mo):
    """
    Part 4: システムの統合
    """
    mo.md("""
    # 🔗 Part 4: システムの統合（System Integration）
    
    ## なぜ統合が必要か？
    
    これまで、トレーニングシステムと栄養管理システムを個別に設計しました。
    しかし、現実には**これらは強く連携**しています：
    
    - トレーニングでカロリーを消費 → 栄養計画に影響
    - 栄養不足 → トレーニング効果が低下
    - 体重減少 → 基礎代謝が変化 → カロリー計算を再調整
    
    ### システムズエンジニアリングの原則
    
    **「サブシステムは統合されて初めて、システム全体の価値を生む」**
    
    統合では以下を定義します：
    1. **インターフェース** - サブシステム間のデータのやり取り
    2. **依存関係** - どのシステムが他のシステムに依存するか
    3. **フィードバックループ** - 動的な相互作用
    
    これをSysML v2でモデリングしましょう。
    """)
    return


@app.cell
def _system_integration(
    TrainingProgram,
    NutritionPlan,
    FitnessGoal,
    dataclass,
    field,
    List,
):
    """
    統合システムのモデル定義
    """

    sysml_integrated_system = """
    package IntegratedFitnessSystem {
        
        // 最上位システム定義
        part def FitnessTransformationSystem {
            doc /* 目標達成のための統合フィットネスシステム */
            
            // サブシステム
            part trainingProgram: TrainingProgram;
            part nutritionPlan: NutritionPlan;
            part progressTracker: ProgressTracker;
            
            // システムレベルの属性
            attribute currentWeight: Real;
            attribute currentBodyFat: Real;
            
            // インターフェース定義: トレーニング → 栄養
            interface TrainingToNutrition {
                out totalCaloriesBurned: Real;  // トレーニングの消費カロリー
                in adjustedCalorieTarget: Real;  // 調整後の目標カロリー
            }
            
            // 接続: トレーニングの消費カロリーを栄養計画に連携
            connection trainingToNutrition: TrainingToNutrition connect
                trainingProgram.totalCaloriesBurned to 
                nutritionPlan.activityCalories;
            
            // 制約: システム全体のエネルギーバランス
            assert constraint energyBalance {
                doc /* カロリー収支 = 摂取 - (基礎代謝 + 運動消費) */
                
                dailyDeficit = nutritionPlan.totalCalories - 
                              (BMR + trainingProgram.totalCaloriesBurned);
                
                // 健康的な範囲内であること
                dailyDeficit >= -1000 and dailyDeficit <= -300
            }
            
            // 制約: 進捗とシステム調整
            assert constraint adaptiveSystem {
                doc /* 進捗に応じてシステムパラメータを調整 */
                
                if progressTracker.weightProgress < expectedProgress * 0.9 {
                    // 進捗が遅れている場合
                    nutritionPlan.dailyCalorieTarget *= 0.95  // 5%削減
                    or
                    trainingProgram.weeklyFrequency += 1  // 頻度増加
                }
            }
        }
        
        // システムのライフサイクル
        part def SystemLifecycle {
            part initialization: InitializationPhase;
            part execution: ExecutionPhase;
            part monitoring: MonitoringPhase;
            part adaptation: AdaptationPhase;
            
            // フェーズの遷移
            succession initialization then execution;
            succession execution then monitoring;
            succession monitoring then adaptation;
            succession adaptation then execution;  // ループ
        }
    }
    """

    print("📝 統合システムのSysML v2定義")

    # Python実装: 統合システム
    @dataclass
    class FitnessTransformationSystem:
        """最上位の統合システム"""
        goal: FitnessGoal
        training_program: TrainingProgram
        nutrition_plan: NutritionPlan

        @property
        def training_calories_burned(self):
            """トレーニングシステムからの消費カロリー"""
            if not self.training_program.weeks:
                return 0
            # 直近週の総消費カロリー
            latest_week = self.training_program.weeks[-1]
            return sum(session.total_calories_burned for session in latest_week)

        def calculate_integrated_tdee(self, current_weight, current_body_fat):
            """統合TDEE計算（トレーニング消費を考慮）"""
            # 基礎代謝
            lean_mass = current_weight * (1 - current_body_fat / 100)
            bmr = 370 + (21.6 * lean_mass)

            # 日常活動（座りがち〜軽度活動）
            daily_activity = bmr * 0.3

            # トレーニング消費（週平均を日割り）
            weekly_training = self.training_calories_burned
            daily_training = weekly_training / 7

            # 統合TDEE
            integrated_tdee = bmr + daily_activity + daily_training

            return bmr, daily_activity, daily_training, integrated_tdee

        def validate_energy_balance(self, current_weight, current_body_fat):
            """エネルギーバランスの検証"""
            bmr, daily_activity, daily_training, tdee = self.calculate_integrated_tdee(
                current_weight, current_body_fat
            )

            # 栄養計画の摂取カロリー
            intake = self.nutrition_plan.daily_calorie_target

            # カロリー収支
            balance = intake - tdee

            results = {
                'bmr': bmr,
                'daily_activity': daily_activity,
                'daily_training': daily_training,
                'tdee': tdee,
                'intake': intake,
                'balance': balance
            }

            # 検証
            if -1000 <= balance <= -300:
                results['status'] = "✅ 健康的な範囲内"
            elif balance < -1000:
                results['status'] = "⚠️ カロリー欠損が大きすぎる（健康リスク）"
            elif balance > -300:
                results['status'] = "⚠️ カロリー欠損が小さすぎる（進捗遅延の可能性）"
            else:
                results['status'] = "⚠️ カロリー過剰（減量不可）"

            return results

        def suggest_adjustments(self, progress_rate, expected_rate):
            """進捗に応じた調整提案"""
            suggestions = []

            if progress_rate < expected_rate * 0.9:
                suggestions.append("📉 進捗が遅れています。以下の調整を検討：")
                suggestions.append("  - 摂取カロリーを5%削減")
                suggestions.append("  - トレーニング頻度を週1回増加")
                suggestions.append("  - 有酸素運動の時間を延長")
            elif progress_rate > expected_rate * 1.2:
                suggestions.append("📈 進捗が早すぎます。以下の調整を検討：")
                suggestions.append("  - 摂取カロリーを5%増加")
                suggestions.append("  - 無理な減量ペースを避ける")
            else:
                suggestions.append("✅ 進捗は予定通りです。現在の計画を継続してください。")

            return suggestions

    print("✅ 統合システム実装完了")
    return FitnessTransformationSystem, sysml_integrated_system


@app.cell
def __(
    FitnessTransformationSystem,
    mo,
    my_goal,
    nutrition_plan,
    transformation_program,
):
    """
    統合システムの実例
    """

    # 統合システムを作成
    integrated_system = FitnessTransformationSystem(
        goal=my_goal,
        training_program=transformation_program,
        nutrition_plan=nutrition_plan
    )

    # エネルギーバランスの検証（開始時）
    energy_balance = integrated_system.validate_energy_balance(
        my_goal.current_weight,
        my_goal.current_body_fat
    )

    # 進捗に応じた調整提案（例: 進捗率50%、予定60%の場合）
    adjustments = integrated_system.suggest_adjustments(
        progress_rate=50,
        expected_rate=60
    )

    mo.md(f"""
    ## 🔗 統合されたシステムの動作
    
    ### エネルギー収支の詳細分析
    
    #### エネルギー消費の内訳
    | 項目 | 値 |
    |------|-----|
    | **基礎代謝（BMR）** | {energy_balance['bmr']:.0f} kcal/日 |
    | **日常活動** | {energy_balance['daily_activity']:.0f} kcal/日 |
    | **トレーニング消費** | {energy_balance['daily_training']:.0f} kcal/日 |
    | **総消費（統合TDEE）** | {energy_balance['tdee']:.0f} kcal/日 |
    
    #### エネルギー収支
    | 項目 | 値 |
    |------|-----|
    | **摂取カロリー** | {energy_balance['intake']:.0f} kcal/日 |
    | **カロリー収支** | {energy_balance['balance']:.0f} kcal/日 |
    
    **判定**: {energy_balance['status']}
    
    ---
    
    ### 🎯 統合の価値
    
    #### 従来の方法（非統合）
    - トレーニング: 「週4回、各種目のセット数を決める」
    - 栄養: 「摂取カロリーを2000kcalに設定」
    - ❌ 問題: トレーニング強度が変わっても栄養計画が固定
    
    #### 統合システム（今回のアプローチ）
    - トレーニングの実消費カロリー = {energy_balance['daily_training']:.0f} kcal/日
    - これを**自動的に**TDEE計算に反映
    - 栄養計画が動的に調整可能
    - ✅ 利点: システム全体が一貫性を保つ
    
    ---
    
    ### 🔄 適応的システム（進捗に応じた調整）
    
    #### シナリオ: 6週間経過時点で進捗が遅れている場合
    
    {chr(10).join([f"{s}" for s in adjustments])}
    
    この「フィードバックループ」により、システムは**自己調整**します。
    
    ---
    
    **💡 学んだこと**:
    - サブシステムを統合し、インターフェースを定義
    - エネルギー収支を包括的に管理
    - 進捗に応じてシステムパラメータを動的に調整
    - **これが真のシステムズエンジニアリング！**
    """)
    return adjustments, energy_balance, integrated_system


@app.cell
def __(mo):
    """
    進捗追跡システム
    """
    mo.md("""
    # 📈 Part 5: 進捗追跡システム
    
    ## システム全体の統合と測定
    
    目標達成には定期的な測定と評価が不可欠です。
    進捗追跡システムは：
    
    1. **定期測定** - 体重、体脂肪率、筋力を記録
    2. **トレンド分析** - 進捗が目標通りか評価
    3. **調整判断** - 計画の修正が必要か判定
    
    SysML v2では、時系列データと動的な振る舞いもモデリングできます。
    """)
    return


@app.cell
def _progress_tracking(dataclass, datetime, field, timedelta, List):
    """
    進捗追跡システムのモデル
    """

    sysml_progress_tracking = """
    package ProgressTrackingSystem {
        
        part def Measurement {
            attribute date: DateTime;
            attribute weight: Real;
            attribute bodyFat: Real;
            attribute benchPress: Real;
            attribute waist: Real;  // cm
            attribute chest: Real;  // cm
            attribute arms: Real;  // cm
        }
        
        part def ProgressTracker {
            attribute startDate: DateTime;
            attribute targetDate: DateTime;
            
            part measurements: Measurement[1..*];
            part goal: FitnessGoal;
            
            // 派生属性: 進捗率
            attribute weightProgress: Real = 
                (initialWeight - currentWeight) / (initialWeight - goal.targetWeight) * 100;
            
            attribute bodyFatProgress: Real = 
                (initialBodyFat - currentBodyFat) / (initialBodyFat - goal.targetBodyFat) * 100;
            
            attribute strengthProgress: Real = 
                (currentBenchPress - initialBenchPress) / (goal.targetBenchPress - initialBenchPress) * 100;
            
            // 制約: オントラックチェック
            assert constraint onTrack {
                elapsedWeeks = (today - startDate) / 7;
                expectedProgress = elapsedWeeks / totalWeeks * 100;
                
                weightProgress >= expectedProgress * 0.9 and
                bodyFatProgress >= expectedProgress * 0.9 and
                strengthProgress >= expectedProgress * 0.8
            }
        }
    }
    """

    print("📝 進捗追跡システムのSysML v2定義")

    @dataclass
    class Measurement:
        date: datetime
        weight: float
        body_fat: float
        bench_press: float
        waist: float = 0.0
        chest: float = 0.0
        arms: float = 0.0

    @dataclass
    class ProgressTracker:
        start_date: datetime
        target_date: datetime
        goal: object  # FitnessGoal
        measurements: List = field(default_factory=list)

        def add_measurement(self, measurement: Measurement):
            self.measurements.append(measurement)
            self.measurements.sort(key=lambda m: m.date)

        @property
        def initial_measurement(self):
            return self.measurements[0] if self.measurements else None

        @property
        def latest_measurement(self):
            return self.measurements[-1] if self.measurements else None

        @property
        def elapsed_weeks(self):
            if not self.measurements:
                return 0
            return (self.latest_measurement.date - self.start_date).days / 7

        @property
        def total_weeks(self):
            return (self.target_date - self.start_date).days / 7

        @property
        def weight_progress(self):
            if not self.measurements or len(self.measurements) < 2:
                return 0
            initial = self.initial_measurement.weight
            current = self.latest_measurement.weight
            target = self.goal.target_weight

            if initial == target:
                return 100
            return (initial - current) / (initial - target) * 100

        @property
        def body_fat_progress(self):
            if not self.measurements or len(self.measurements) < 2:
                return 0
            initial = self.initial_measurement.body_fat
            current = self.latest_measurement.body_fat
            target = self.goal.target_body_fat

            if initial == target:
                return 100
            return (initial - current) / (initial - target) * 100

        @property
        def strength_progress(self):
            if not self.measurements or len(self.measurements) < 2:
                return 0
            initial = self.initial_measurement.bench_press
            current = self.latest_measurement.bench_press
            target = self.goal.target_bench_press

            if initial == target:
                return 100
            return (current - initial) / (target - initial) * 100

        def is_on_track(self):
            """進捗が予定通りか判定"""
            if not self.measurements or len(self.measurements) < 2:
                return True, []

            expected_progress = (self.elapsed_weeks / self.total_weeks) * 100

            results = []

            # 体重進捗
            if self.weight_progress >= expected_progress * 0.9:
                results.append(
                    f"✅ 体重: {self.weight_progress:.1f}% (予定: {expected_progress:.1f}%)")
            else:
                results.append(
                    f"⚠️ 体重: {self.weight_progress:.1f}% (予定: {expected_progress:.1f}%)")

            # 体脂肪進捗
            if self.body_fat_progress >= expected_progress * 0.9:
                results.append(
                    f"✅ 体脂肪: {self.body_fat_progress:.1f}% (予定: {expected_progress:.1f}%)")
            else:
                results.append(
                    f"⚠️ 体脂肪: {self.body_fat_progress:.1f}% (予定: {expected_progress:.1f}%)")

            # 筋力進捗
            if self.strength_progress >= expected_progress * 0.8:
                results.append(
                    f"✅ 筋力: {self.strength_progress:.1f}% (予定: {expected_progress:.1f}%)")
            else:
                results.append(
                    f"⚠️ 筋力: {self.strength_progress:.1f}% (予定: {expected_progress:.1f}%)")

            on_track = all("✅" in r for r in results)
            return on_track, results

        def get_trend_data(self):
            """トレンドデータを取得（可視化用）"""
            if not self.measurements:
                return [], [], [], []

            weeks = [(m.date - self.start_date).days /
                     7 for m in self.measurements]
            weights = [m.weight for m in self.measurements]
            body_fats = [m.body_fat for m in self.measurements]
            bench_presses = [m.bench_press for m in self.measurements]

            return weeks, weights, body_fats, bench_presses

    print("✅ 進捗追跡システム実装完了")
    return Measurement, ProgressTracker, sysml_progress_tracking


@app.cell
def _(Measurement, ProgressTracker, datetime, mo, my_goal, timedelta, random):
    """
    シミュレーション: 12週間の進捗
    """

    # 進捗トラッカーを作成
    def create_progress_tracker():
        tracker = ProgressTracker(
            start_date=datetime(2025, 10, 18),
            target_date=my_goal.deadline,
            goal=my_goal
        )

        # 12週間の測定データをシミュレート
        # 理想的な進捗（線形減少）+ ランダムな変動
        random.seed(42)  # 再現性のため

        for week_num in range(13):  # 0週目から12週目まで
            date = tracker.start_date + timedelta(weeks=week_num)

            # 体重: 線形減少 + ノイズ
            weight_progress = week_num / 12
            weight = my_goal.current_weight - \
                (my_goal.weight_loss * weight_progress) + \
                random.uniform(-0.5, 0.5)

            # 体脂肪率: やや非線形（最初は落ちやすい）
            bf_progress = 1 - (1 - weight_progress) ** 1.2
            body_fat = my_goal.current_body_fat - \
                ((my_goal.current_body_fat - my_goal.target_body_fat)
                 * bf_progress) + random.uniform(-0.3, 0.3)

            # 筋力: プログレッシブオーバーロードで増加
            strength_progress = week_num / 12
            bench_press = my_goal.current_bench_press + \
                (my_goal.strength_gain * strength_progress) + random.uniform(-1, 1)

            measurement = Measurement(
                date=date,
                weight=max(weight, my_goal.target_weight),
                body_fat=max(body_fat, my_goal.target_body_fat),
                bench_press=min(bench_press, my_goal.target_bench_press + 2),
                waist=90 - (week_num * 0.5),
                chest=95 + (week_num * 0.3),
                arms=35 + (week_num * 0.2)
            )

            tracker.add_measurement(measurement)

        return tracker

    tracker = create_progress_tracker()

    # 進捗状況の評価（第6週時点）
    tracker_week6 = ProgressTracker(
        start_date=tracker.start_date,
        target_date=tracker.target_date,
        goal=my_goal,
        measurements=tracker.measurements[:7]  # 0-6週
    )

    on_track_week6, progress_week6 = tracker_week6.is_on_track()

    # 最終結果
    final = tracker.latest_measurement
    initial = tracker.initial_measurement

    mo.md(f"""
    ## 📊 12週間の進捗シミュレーション
    
    ### 開始時（第0週） vs 最終（第12週）
    
    | 指標 | 開始時 | 最終 | 変化 | 目標 | 達成率 |
    |------|--------|------|------|------|--------|
    | **体重** | {initial.weight:.1f} kg | {final.weight:.1f} kg | **{final.weight - initial.weight:.1f} kg** | {my_goal.target_weight} kg | {tracker.weight_progress:.1f}% |
    | **体脂肪率** | {initial.body_fat:.1f}% | {final.body_fat:.1f}% | **{final.body_fat - initial.body_fat:.1f}%** | {my_goal.target_body_fat}% | {tracker.body_fat_progress:.1f}% |
    | **ベンチプレス** | {initial.bench_press:.1f} kg | {final.bench_press:.1f} kg | **+{final.bench_press - initial.bench_press:.1f} kg** | {my_goal.target_bench_press} kg | {tracker.strength_progress:.1f}% |
    | **ウエスト** | {initial.waist:.1f} cm | {final.waist:.1f} cm | **{final.waist - initial.waist:.1f} cm** | - | - |
    | **胸囲** | {initial.chest:.1f} cm | {final.chest:.1f} cm | **+{final.chest - initial.chest:.1f} cm** | - | - |
    
    ---
    
    ### 🔍 第6週時点の進捗チェック（中間評価）
    
    **経過**: {tracker_week6.elapsed_weeks:.1f} / {tracker_week6.total_weeks:.1f} 週間（{tracker_week6.elapsed_weeks / tracker_week6.total_weeks * 100:.1f}%）
    
    #### 予定通りか？
    {chr(10).join([f"- {p}" for p in progress_week6])}
    
    **総合判定**: {"✅ 順調に進捗中" if on_track_week6 else "⚠️ 調整が必要"}
    
    ---
    
    **💡 学んだこと**:
    - 定期的な測定で客観的な進捗を把握
    - 目標に対する進捗率を定量化
    - データに基づいた調整判断が可能
    
    次のセルで進捗を可視化します！
    """)
    return (
        final,
        initial,
        on_track_week6,
        progress_week6,
        random,
        tracker,
        tracker_week6,
    )


@app.cell
def __(mo, my_goal, tracker):
    """
    進捗の可視化
    """

    # データ取得
    weeks, weights, body_fats, bench_presses = tracker.get_trend_data()

    # 目標線の計算
    target_weeks = [0, 12]
    target_weights = [my_goal.current_weight, my_goal.target_weight]
    target_body_fats = [my_goal.current_body_fat, my_goal.target_body_fat]
    target_bench = [my_goal.current_bench_press, my_goal.target_bench_press]

    # HTMLでグラフを作成
    chart_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
        <style>
            .chart-container {{
                margin: 20px 0;
                padding: 20px;
                background: #f8f9fa;
                border-radius: 8px;
            }}
            .chart-wrapper {{
                position: relative;
                height: 300px;
                margin-bottom: 30px;
            }}
            h3 {{
                color: #2c3e50;
                margin-bottom: 15px;
            }}
        </style>
    </head>
    <body>
        <div class="chart-container">
            <h3>📉 体重の推移</h3>
            <div class="chart-wrapper">
                <canvas id="weightChart"></canvas>
            </div>
            
            <h3>📊 体脂肪率の推移</h3>
            <div class="chart-wrapper">
                <canvas id="bodyFatChart"></canvas>
            </div>
            
            <h3>💪 ベンチプレス重量の推移</h3>
            <div class="chart-wrapper">
                <canvas id="strengthChart"></canvas>
            </div>
        </div>
        
        <script>
            // 体重チャート
            new Chart(document.getElementById('weightChart'), {{
                type: 'line',
                data: {{
                    labels: {weeks},
                    datasets: [{{
                        label: '実測体重',
                        data: {weights},
                        borderColor: 'rgb(75, 192, 192)',
                        backgroundColor: 'rgba(75, 192, 192, 0.1)',
                        tension: 0.4,
                        pointRadius: 4
                    }}, {{
                        label: '目標線',
                        data: [{target_weights[0]}, null, null, null, null, null, null, null, null, null, null, null, {target_weights[1]}],
                        borderColor: 'rgb(255, 99, 132)',
                        borderDash: [5, 5],
                        pointRadius: 0,
                        fill: false
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {{
                        y: {{
                            beginAtZero: false,
                            title: {{
                                display: true,
                                text: '体重 (kg)'
                            }}
                        }},
                        x: {{
                            title: {{
                                display: true,
                                text: '週'
                            }}
                        }}
                    }},
                    plugins: {{
                        legend: {{
                            display: true,
                            position: 'top'
                        }}
                    }}
                }}
            }});
            
            // 体脂肪率チャート
            new Chart(document.getElementById('bodyFatChart'), {{
                type: 'line',
                data: {{
                    labels: {weeks},
                    datasets: [{{
                        label: '実測体脂肪率',
                        data: {body_fats},
                        borderColor: 'rgb(255, 159, 64)',
                        backgroundColor: 'rgba(255, 159, 64, 0.1)',
                        tension: 0.4,
                        pointRadius: 4
                    }}, {{
                        label: '目標線',
                        data: [{target_body_fats[0]}, null, null, null, null, null, null, null, null, null, null, null, {target_body_fats[1]}],
                        borderColor: 'rgb(255, 99, 132)',
                        borderDash: [5, 5],
                        pointRadius: 0,
                        fill: false
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {{
                        y: {{
                            beginAtZero: false,
                            title: {{
                                display: true,
                                text: '体脂肪率 (%)'
                            }}
                        }},
                        x: {{
                            title: {{
                                display: true,
                                text: '週'
                            }}
                        }}
                    }},
                    plugins: {{
                        legend: {{
                            display: true,
                            position: 'top'
                        }}
                    }}
                }}
            }});
            
            // 筋力チャート
            new Chart(document.getElementById('strengthChart'), {{
                type: 'line',
                data: {{
                    labels: {weeks},
                    datasets: [{{
                        label: '実測重量',
                        data: {bench_presses},
                        borderColor: 'rgb(153, 102, 255)',
                        backgroundColor: 'rgba(153, 102, 255, 0.1)',
                        tension: 0.4,
                        pointRadius: 4
                    }}, {{
                        label: '目標線',
                        data: [{target_bench[0]}, null, null, null, null, null, null, null, null, null, null, null, {target_bench[1]}],
                        borderColor: 'rgb(255, 99, 132)',
                        borderDash: [5, 5],
                        pointRadius: 0,
                        fill: false
                    }}]
                }},
                options: {{
                    responsive: true,
                    maintainAspectRatio: false,
                    scales: {{
                        y: {{
                            beginAtZero: false,
                            title: {{
                                display: true,
                                text: 'ベンチプレス (kg)'
                            }}
                        }},
                        x: {{
                            title: {{
                                display: true,
                                text: '週'
                            }}
                        }}
                    }},
                    plugins: {{
                        legend: {{
                            display: true,
                            position: 'top'
                        }}
                    }}
                }}
            }});
        </script>
    </body>
    </html>
    """

    mo.Html(chart_html)
    return (
        bench_presses,
        body_fats,
        chart_html,
        target_bench,
        target_body_fats,
        target_weeks,
        target_weights,
        weeks,
        weights,
    )


@app.cell
def __(mo):
    """
    トレードオフ分析
    """
    mo.md("""
    # ⚖️ Part 6: トレードオフ分析と意思決定
    
    ## 競合する目標のバランス
    
    減量と筋力向上は、ある意味で相反する目標です：
    
    ### 🔄 トレードオフの例
    
    1. **カロリー欠損 vs 筋力向上**
       - 大きな欠損 → 早く痩せるが筋力が落ちる
       - 小さな欠損 → 筋力維持しやすいが痩せるのに時間がかかる
    
    2. **トレーニング頻度 vs 回復**
       - 高頻度 → 早い進歩だが怪我のリスク
       - 低頻度 → 安全だが進歩が遅い
    
    3. **減量スピード vs 健康**
       - 急速減量 → 早く目標達成だが不健康
       - 緩やか減量 → 健康的だが時間がかかる
    
    異なるシナリオを比較してみましょう。
    """)
    return


@app.cell
def _strategies(
    DailyNutrition,
    FitnessGoal,
    Meal,
    Nutrient,
    NutritionPlan,
    calculate_tdee,
    create_daily_meal_plan,
    datetime,
    List,
):
    """
    3つの異なる戦略を比較
    """

    # 戦略1: アグレッシブ（速い減量）
    aggressive_goal = FitnessGoal(
        name="アグレッシブ戦略",
        deadline=datetime(2025, 11, 18),
        current_weight=75.0,
        current_body_fat=23.0,
        current_bench_press=60.0,
        target_weight=68.0,
        target_body_fat=18.0,
        target_bench_press=75.0,  # 筋力目標を下げる
        weekly_training_frequency=5,  # 頻度を上げる
        session_duration=90.0
    )

    _, tdee_agg = calculate_tdee(75.0, 23.0, "active")
    deficit_agg = 1000  # 大きなカロリー欠損
    calories_agg = tdee_agg - deficit_agg

    # 戦略2: バランス（中庸）
    balanced_goal = FitnessGoal(
        name="バランス戦略",
        deadline=datetime(2025, 11, 18),
        current_weight=75.0,
        current_body_fat=23.0,
        current_bench_press=60.0,
        target_weight=68.0,
        target_body_fat=18.0,
        target_bench_press=80.0,
        weekly_training_frequency=4,
        session_duration=75.0
    )

    _, tdee_bal = calculate_tdee(75.0, 23.0, "moderate")
    deficit_bal = 640  # 中程度のカロリー欠損
    calories_bal = tdee_bal - deficit_bal

    # 戦略3: コンサバティブ（筋力重視）
    conservative_goal = FitnessGoal(
        name="コンサバティブ戦略",
        deadline=datetime(2025, 11, 18),
        current_weight=75.0,
        current_body_fat=23.0,
        current_bench_press=60.0,
        target_weight=70.0,  # 減量目標を緩める
        target_body_fat=20.0,  # 体脂肪目標を緩める
        target_bench_press=85.0,  # 筋力目標を上げる
        weekly_training_frequency=4,
        session_duration=80.0
    )

    _, tdee_con = calculate_tdee(75.0, 23.0, "moderate")
    deficit_con = 350  # 小さなカロリー欠損
    calories_con = tdee_con - deficit_con

    # 各戦略の栄養プラン
    strategies = [
        {
            'name': 'アグレッシブ',
            'goal': aggressive_goal,
            'calories': calories_agg,
            'deficit': deficit_agg,
            'protein': 2.2,
            'pros': ['最速で減量', '見た目の変化が早い'],
            'cons': ['筋力低下リスク', '空腹感が強い', '継続困難', '代謝低下'],
            'risk': '高'
        },
        {
            'name': 'バランス',
            'goal': balanced_goal,
            'calories': calories_bal,
            'deficit': deficit_bal,
            'protein': 2.0,
            'pros': ['バランスの取れた進捗', '継続しやすい', '筋力も向上'],
            'cons': ['中程度のスピード'],
            'risk': '低'
        },
        {
            'name': 'コンサバティブ',
            'goal': conservative_goal,
            'calories': calories_con,
            'deficit': deficit_con,
            'protein': 1.8,
            'pros': ['筋力最大化', 'ほぼ空腹なし', '最も健康的'],
            'cons': ['減量が遅い', '期限内に目標未達の可能性'],
            'risk': '低'
        }
    ]

    print("✅ 3つの戦略を定義しました")
    return (
        aggressive_goal,
        balanced_goal,
        calories_agg,
        calories_bal,
        calories_con,
        conservative_goal,
        deficit_agg,
        deficit_bal,
        deficit_con,
        strategies,
        tdee_agg,
        tdee_bal,
        tdee_con,
    )


@app.cell
def __(mo, strategies):
    """
    戦略の比較表
    """

    mo.md(f"""
    ## 📊 3つの戦略の比較
    
    ### 戦略1: {strategies[0]['name']}
    
    | 項目 | 値 |
    |------|-----|
    | 目標体重 | {strategies[0]['goal'].target_weight} kg |
    | 目標体脂肪率 | {strategies[0]['goal'].target_body_fat}% |
    | 目標ベンチプレス | {strategies[0]['goal'].target_bench_press} kg |
    | 摂取カロリー | {strategies[0]['calories']:.0f} kcal/日 |
    | カロリー欠損 | {strategies[0]['deficit']} kcal/日 |
    | タンパク質 | {strategies[0]['protein']} g/kg |
    | トレーニング頻度 | 週{strategies[0]['goal'].weekly_training_frequency}回 |
    | **リスクレベル** | **{strategies[0]['risk']}** |
    
    #### ✅ メリット
    {chr(10).join([f"- {pro}" for pro in strategies[0]['pros']])}
    
    #### ❌ デメリット
    {chr(10).join([f"- {con}" for con in strategies[0]['cons']])}
    
    ---
    
    ### 戦略2: {strategies[1]['name']} ⭐ 推奨
    
    | 項目 | 値 |
    |------|-----|
    | 目標体重 | {strategies[1]['goal'].target_weight} kg |
    | 目標体脂肪率 | {strategies[1]['goal'].target_body_fat}% |
    | 目標ベンチプレス | {strategies[1]['goal'].target_bench_press} kg |
    | 摂取カロリー | {strategies[1]['calories']:.0f} kcal/日 |
    | カロリー欠損 | {strategies[1]['deficit']} kcal/日 |
    | タンパク質 | {strategies[1]['protein']} g/kg |
    | トレーニング頻度 | 週{strategies[1]['goal'].weekly_training_frequency}回 |
    | **リスクレベル** | **{strategies[1]['risk']}** |
    
    #### ✅ メリット
    {chr(10).join([f"- {pro}" for pro in strategies[1]['pros']])}
    
    #### ❌ デメリット
    {chr(10).join([f"- {con}" for con in strategies[1]['cons']])}
    
    ---
    
    ### 戦略3: {strategies[2]['name']}
    
    | 項目 | 値 |
    |------|-----|
    | 目標体重 | {strategies[2]['goal'].target_weight} kg |
    | 目標体脂肪率 | {strategies[2]['goal'].target_body_fat}% |
    | 目標ベンチプレス | {strategies[2]['goal'].target_bench_press} kg |
    | 摂取カロリー | {strategies[2]['calories']:.0f} kcal/日 |
    | カロリー欠損 | {strategies[2]['deficit']} kcal/日 |
    | タンパク質 | {strategies[2]['protein']} g/kg |
    | トレーニング頻度 | 週{strategies[2]['goal'].weekly_training_frequency}回 |
    | **リスクレベル** | **{strategies[2]['risk']}** |
    
    #### ✅ メリット
    {chr(10).join([f"- {pro}" for pro in strategies[2]['pros']])}
    
    #### ❌ デメリット
    {chr(10).join([f"- {con}" for con in strategies[2]['cons']])}
    
    ---
    
    ## 🎯 推奨: バランス戦略
    
    **理由**:
    1. 12週間で目標達成可能
    2. 筋力向上と減量を両立
    3. 継続可能で健康的
    4. リバウンドリスクが低い
    
    **💡 学んだこと**:
    - トレードオフを定量的に比較できる
    - 異なる制約下での最適解を探索
    - データに基づいた意思決定
    """)
    return


@app.cell
def __(mo):
    """
    レーダーチャートでの比較
    """

    radar_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/3.9.1/chart.min.js"></script>
        <style>
            .radar-container {
                margin: 20px auto;
                max-width: 600px;
                padding: 20px;
                background: #f8f9fa;
                border-radius: 8px;
            }
            h3 {
                text-align: center;
                color: #2c3e50;
            }
        </style>
    </head>
    <body>
        <div class="radar-container">
            <h3>⚖️ 戦略比較レーダーチャート</h3>
            <canvas id="radarChart"></canvas>
        </div>
        
        <script>
            new Chart(document.getElementById('radarChart'), {
                type: 'radar',
                data: {
                    labels: ['減量速度', '筋力向上', '継続性', '健康度', '難易度（逆）'],
                    datasets: [{
                        label: 'アグレッシブ',
                        data: [95, 60, 40, 50, 30],
                        borderColor: 'rgb(255, 99, 132)',
                        backgroundColor: 'rgba(255, 99, 132, 0.2)'
                    }, {
                        label: 'バランス',
                        data: [80, 85, 85, 90, 75],
                        borderColor: 'rgb(54, 162, 235)',
                        backgroundColor: 'rgba(54, 162, 235, 0.2)'
                    }, {
                        label: 'コンサバティブ',
                        data: [50, 95, 95, 95, 90],
                        borderColor: 'rgb(75, 192, 192)',
                        backgroundColor: 'rgba(75, 192, 192, 0.2)'
                    }]
                },
                options: {
                    scales: {
                        r: {
                            beginAtZero: true,
                            max: 100
                        }
                    },
                    plugins: {
                        legend: {
                            position: 'top'
                        }
                    }
                }
            });
        </script>
    </body>
    </html>
    """

    mo.Html(radar_html)
    return (radar_html,)


@app.cell
def __(mo):
    """
    インタラクティブ演習
    """
    mo.md("""
    # 🎓 Part 7: インタラクティブ演習
    
    ## あなた自身の目標をモデリングしよう！
    
    これまで学んだSysML v2の概念を使って、
    あなた自身の目標をモデリングしてみましょう。
    
    ### 📝 演習1: 自分の目標を定義
    
    以下のパラメータを設定してください：
    
    ```python
    my_custom_goal = FitnessGoal(
        name="[あなたの目標名]",
        deadline=datetime(2026, 1, 1),  # 目標期限
        current_weight=70.0,  # 現在の体重
        current_body_fat=20.0,  # 現在の体脂肪率
        current_bench_press=50.0,  # 現在の筋力
        target_weight=65.0,  # 目標体重
        target_body_fat=15.0,  # 目標体脂肪率
        target_bench_press=70.0,  # 目標筋力
        weekly_training_frequency=3,  # 週のトレーニング回数
        session_duration=60.0  # セッション時間
    )
    ```
    
    ### 🔍 演習2: 要求の検証
    
    ```python
    validation = my_custom_goal.validate_requirements()
    for v in validation:
        print(v)
    ```
    
    ### 📊 演習3: カロリー計算
    
    ```python
    bmr, tdee = calculate_tdee(
        my_custom_goal.current_weight,
        my_custom_goal.current_body_fat,
        "moderate"
    )
    
    # 必要なカロリー欠損を計算
    total_deficit = my_custom_goal.weight_loss * 7700
    daily_deficit = total_deficit / (my_custom_goal.weeks_available * 7)
    target_calories = tdee - daily_deficit
    
    print(f"TDEE: {tdee:.0f} kcal/日")
    print(f"目標カロリー: {target_calories:.0f} kcal/日")
    ```
    
    ### 🏋️ 演習4: トレーニングプログラム作成
    
    前述の`create_push_session`などの関数を使って、
    自分のトレーニングプログラムを作成してみましょう。
    
    ### 📈 演習5: 進捗シミュレーション
    
    自分の目標で12週間の進捗をシミュレートし、
    目標達成可能性を評価してみましょう。
    
    ---
    
    ## 💪 チャレンジ課題
    
    ### 初級
    1. 異なる期限（8週間 vs 16週間）での計画を比較
    2. 異なるトレーニング頻度（週3回 vs 週5回）の影響を評価
    
    ### 中級
    3. 「維持期」のモデリング（目標達成後の体重維持フェーズ）
    4. 食事タイミング（朝食前トレーニング vs 夕食後）の影響
    
    ### 上級
    5. 複数人のチームフィットネスプログラム
    6. 怪我のリスク評価モデルの追加
    7. サプリメント投与スケジュールの最適化
    """)
    return


@app.cell
def __(
    FitnessGoal,
    calculate_tdee,
    create_cardio_session,
    create_leg_session,
    create_pull_session,
    create_push_session,
    datetime,
    mo,
):
    """
    演習の実例: カスタム目標
    """

    # あなたの目標を設定してください！
    # 以下は例です
    custom_goal = FitnessGoal(
        name="私の夏までの身体改造",
        deadline=datetime(2026, 7, 1),
        current_weight=80.0,
        current_body_fat=25.0,
        current_bench_press=50.0,
        target_weight=70.0,
        target_body_fat=15.0,
        target_bench_press=75.0,
        weekly_training_frequency=4,
        session_duration=70.0
    )

    # 検証
    custom_validation = custom_goal.validate_requirements()

    # カロリー計算
    custom_bmr, custom_tdee = calculate_tdee(
        custom_goal.current_weight,
        custom_goal.current_body_fat,
        "moderate"
    )

    custom_total_deficit = custom_goal.weight_loss * 7700
    custom_daily_deficit = custom_total_deficit / \
        (custom_goal.weeks_available * 7)
    custom_target_calories = custom_tdee - custom_daily_deficit

    mo.md(f"""
    ## 🎯 カスタム目標の例
    
    ### 設定した目標
    - **名前**: {custom_goal.name}
    - **期限**: {custom_goal.deadline.strftime('%Y年%m月%d日')}（{custom_goal.weeks_available:.1f}週間）
    - **体重**: {custom_goal.current_weight}kg → {custom_goal.target_weight}kg（-{custom_goal.weight_loss}kg）
    - **体脂肪率**: {custom_goal.current_body_fat}% → {custom_goal.target_body_fat}%
    - **ベンチプレス**: {custom_goal.current_bench_press}kg → {custom_goal.target_bench_press}kg
    
    ### 検証結果
    {chr(10).join([f"- {v}" for v in custom_validation])}
    
    ### カロリー計算
    - **基礎代謝**: {custom_bmr:.0f} kcal/日
    - **TDEE**: {custom_tdee:.0f} kcal/日
    - **必要な総カロリー欠損**: {custom_total_deficit:.0f} kcal
    - **1日の必要欠損**: {custom_daily_deficit:.0f} kcal
    - **目標摂取カロリー**: {custom_target_calories:.0f} kcal/日
    
    ---
    
    **💡 ヒント**: 
    上のセルで`custom_goal`の値を変更して、
    異なるシナリオを試してみましょう！
    
    例えば：
    - 期限を短くすると？
    - 減量目標を大きくすると？
    - トレーニング頻度を変えると？
    """)
    return (
        custom_bmr,
        custom_daily_deficit,
        custom_goal,
        custom_target_calories,
        custom_tdee,
        custom_total_deficit,
        custom_validation,
    )


@app.cell
def __(mo):
    """
    まとめ
    """
    mo.md("""
    # 🎓 まとめ：SysML v2で何を学んだか
    
    ## 達成したこと
    
    ### ✅ SysML v2の核心概念を習得
    
    1. **Package（パッケージ）** - モデルの整理
    2. **Part Definition（パート定義）** - 構成要素の型定義
    3. **Part Usage（パート使用）** - インスタンス化
    4. **Attributes（属性）** - 要素の性質
    5. **Requirements（要求）** - システムが満たすべき条件
    6. **Constraints（制約）** - 振る舞いの制限
    7. **Connections（接続）** - 要素間の関係
    8. **Interfaces（インターフェース）** - システム間の境界
    
    ### ✅ システム思考を獲得
    
    - **分解**: 複雑な目標を管理可能な要素に分割
    - **統合**: 個別の要素を全体システムとして統合
    - **検証**: 要求充足を客観的に評価
    - **最適化**: トレードオフを分析して最適解を探索
    
    ### ✅ 実践的なスキル
    
    - 曖昧な目標を明確な要求に変換
    - システムをPythonコードで実装
    - 進捗を定量的に追跡
    - データに基づいた意思決定
    
    ---
    
    ## 🎯 SysML v2の本質
    
    SysML v2は単なるモデリング言語ではありません。
    **システム思考を形式化し、チーム全体で共有するための強力なツール**です。
    
    ### 学んだパターン
    ```
    目標定義 → 要求分解 → システム設計 → 
    統合 → 検証 → 最適化 → 実装 → 進捗追跡
    ```
    
    このサイクルは、**あらゆるエンジニアリングプロジェクトで有効**です。
    
    ---
    
    ## 🚀 宇宙システムへの展開
    
    このチュートリアルで学んだフィットネス目標のモデリングは、
    実は宇宙システムのモデリングと**本質的に同じ**です：
    
    | フィットネス | 宇宙システム |
    |------------|----------|
    | 体重目標 | 質量制約 |
    | カロリーバランス | 電力バランス |
    | トレーニング負荷 | 熱負荷 |
    | 栄養素配分 | サブシステム配分 |
    | 進捗追跡 | テレメトリ監視 |
    | トレードオフ分析 | システムトレードオフ |
    
    **人工衛星も、トレーニングプログラムも、同じシステムズエンジニアリングの原則で設計されます。**
    
    宇宙システムでは：
    - ミッション要求（目標）を定義
    - サブシステム（電源、通信、姿勢制御、ペイロード）を設計
    - 制約（質量、電力、コスト）を管理
    - トレードオフ（性能 vs コスト vs リスク）を分析
    - 要求追跡と検証を実施
    
    まったく同じアプローチです！
    
    ---
    
    ## 📚 参考リソース
    
    ### SysML v2を深く学ぶ
    - **SysML v2公式サイト**: https://www.omgsysml.org/
    - **SysML v2 Pilot Implementation**: GitHub repository
    - **OMG仕様書**: 正式な言語仕様
    
    ### システムズエンジニアリング
    - **NASA Systems Engineering Handbook**: 実践的な手法
    - **INCOSE**: 国際システムズエンジニアリング協議会
    - **Model-Based Systems Engineering (MBSE)**: 最新の開発手法
    
    ### Python & API
    - **marimo**: リアクティブなPythonノートブック
    - **SysML v2 API**: Pythonからのモデル操作
    
    ---
    
    ## 💪 次のステップ
    
    このチュートリアルを終えたあなたは：
    
    1. **より複雑なシステムに挑戦**
       - 複数人のチームトレーニング
       - 年間を通じた期分け（ピリオダイゼーション）
       - サプリメント・睡眠・ストレス管理の統合
    
    2. **他のドメインに応用**
       - ソフトウェア開発プロジェクト
       - ビジネスプロセス最適化
       - 学習計画・キャリア設計
       - そして、宇宙システム！
    
    3. **チームで活用**
       - 共通言語としてのSysML v2
       - Gitでモデルをバージョン管理
       - レビューとトレーサビリティ
    
    ---
    
    ## 🌟 最後のメッセージ
    
    **システム思考は、人生のあらゆる場面で役立ちます。**
    
    - 曖昧な目標を明確な要求に変換する
    - 複雑な問題を管理可能な要素に分解する
    - トレードオフを定量的に評価する
    - データに基づいて意思決定する
    - 進捗を客観的に追跡する
    
    これらのスキルは、エンジニアだけでなく、
    すべての人にとって価値があります。
    
    SysML v2は、このシステム思考を形式化し、
    コンピュータで処理可能にする強力なツールです。
    
    **あなたの目標達成を、システムで設計しましょう！**
    
    Happy Modeling! 🚀💪
    """)
    return
