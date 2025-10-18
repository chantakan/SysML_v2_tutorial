/**
 * SysML v2 Vehicle Model Example
 * このファイルは電気自動車の簡単なシステムモデルを示しています
 */

package VehicleModel {
    
    // ========================================
    // Part Definitions (部品定義)
    // ========================================
    
    /**
     * 車両の基本定義
     */
    part def Vehicle {
        doc /* 
            車両全体のモデル
            エンジン、車輪、バッテリーで構成される
        */
        
        attribute mass : Real {
            doc /* 車両質量 [kg] */
        }
        attribute maxSpeed : Real {
            doc /* 最高速度 [km/h] */
        }
        
        part engine : Engine;
        part wheels : Wheel[4] {
            doc /* 4つの車輪 */
        }
        part battery : Battery;
        part body : Body;
    }
    
    /**
     * エンジン定義（電気モーター）
     */
    part def Engine {
        doc /* 電気モーター */
        
        attribute power : Real {
            doc /* 出力 [kW] */
        }
        attribute efficiency : Real {
            doc /* 効率 [0-1] */
        }
        attribute torque : Real {
            doc /* トルク [Nm] */
        }
    }
    
    /**
     * 車輪定義
     */
    part def Wheel {
        attribute diameter : Real {
            doc /* 直径 [cm] */
        }
        attribute width : Real {
            doc /* 幅 [cm] */
        }
    }
    
    /**
     * バッテリー定義
     */
    part def Battery {
        attribute capacity : Real {
            doc /* 容量 [kWh] */
        }
        attribute voltage : Real {
            doc /* 電圧 [V] */
        }
        attribute stateOfCharge : Real {
            doc /* 充電状態 [0-100%] */
        }
    }
    
    /**
     * 車体定義
     */
    part def Body {
        attribute length : Real {
            doc /* 全長 [m] */
        }
        attribute width : Real {
            doc /* 全幅 [m] */
        }
        attribute height : Real {
            doc /* 全高 [m] */
        }
    }
    
    // ========================================
    // Part Usages (部品使用例)
    // ========================================
    
    /**
     * 具体的な電気自動車の実装
     */
    part electricVehicle : Vehicle {
        doc /* 電気自動車の具体的なインスタンス */
        
        // 車両全体のプロパティ
        :>> mass = 1800.0;
        :>> maxSpeed = 180.0;
        
        // エンジン（電気モーター）の仕様
        part :>> engine {
            :>> power = 150.0;      // 150kW
            :>> efficiency = 0.92;   // 92%効率
            :>> torque = 310.0;      // 310Nm
        }
        
        // バッテリーの仕様
        part :>> battery {
            :>> capacity = 60.0;     // 60kWh
            :>> voltage = 400.0;     // 400V
            :>> stateOfCharge = 80.0; // 80%充電
        }
        
        // 車体の寸法
        part :>> body {
            :>> length = 4.5;        // 4.5m
            :>> width = 1.8;         // 1.8m
            :>> height = 1.6;        // 1.6m
        }
        
        // 各車輪の仕様
        part :>> wheels[0..3] {
            :>> diameter = 45.0;     // 45cm
            :>> width = 22.5;        // 22.5cm
        }
    }
    
    // ========================================
    // Requirements (要求定義)
    // ========================================
    
    requirement def PerformanceRequirement {
        doc /* 性能要求の定義 */
        subject vehicle : Vehicle;
    }
    
    requirement rangeRequirement : PerformanceRequirement {
        doc /* 
            航続距離要求:
            フル充電で少なくとも400km走行可能であること
        */
        subject vehicle : Vehicle;
        require vehicle.battery.capacity >= 60.0;
    }
    
    requirement speedRequirement : PerformanceRequirement {
        doc /* 
            速度要求:
            最高速度180km/h以上であること
        */
        subject vehicle : Vehicle;
        require vehicle.maxSpeed >= 180.0;
    }
    
    requirement efficiencyRequirement : PerformanceRequirement {
        doc /* 
            効率要求:
            モーター効率90%以上であること
        */
        subject vehicle : Vehicle;
        require vehicle.engine.efficiency >= 0.90;
    }
    
    // ========================================
    // Connections (接続定義)
    // ========================================
    
    connection def PowerConnection {
        doc /* 電力接続の定義 */
        end source;
        end target;
    }
    
    // ========================================
    // Use Cases (ユースケース)
    // ========================================
    
    use case def DriveVehicle {
        doc /* 車両を運転するユースケース */
        
        objective {
            doc /* 目的: A地点からB地点まで安全に移動する */
        }
        
        subject vehicle : Vehicle;
        actor driver;
    }
    
    use case normalDriving : DriveVehicle {
        doc /* 通常運転シナリオ */
        subject vehicle = electricVehicle;
    }
}
