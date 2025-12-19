import cv2
import time
from typing import Optional
from src.capture.base_capture import BaseCapture
from src.capture.scrcpy_capture import ScrcpyCapture
from src.capture.adb_capture import ADBCapture
from src.capture.emulator_capture import EmulatorCapture
from src.detection.table_detector import TableDetector
from src.detection.ball_detector import BallDetector
from src.physics.trajectory import TrajectoryCalculator
from src.overlay.renderer import TrajectoryRenderer
from src.utils.config_loader import ConfigLoader
from src.utils.logger import Logger

class PoolAssistant:
    """Coordinador principal del asistente"""
    
    def __init__(self, config_path: str = "config.yaml"):
        # Cargar configuración
        self.config = ConfigLoader(config_path)
        self.logger = Logger("PoolAssistant", self.config.config)
        
        # Inicializar componentes
        self.capture: Optional[BaseCapture] = None
        self.table_detector: Optional[TableDetector] = None
        self.ball_detector: Optional[BallDetector] = None
        self.trajectory_calc: Optional[TrajectoryCalculator] = None
        self.renderer: Optional[TrajectoryRenderer] = None
        
        # Estado
        self.is_calibrated = False
        self.is_running = False
        
        self.logger.info("Pool Assistant initialized")
    
    def initialize(self) -> bool:
        """Inicializar todos los sistemas"""
        try:
            # 1. Sistema de captura según configuración
            self.logger.info("Initializing capture system...")
            capture_method = self.config.get('capture.method', 'scrcpy').lower()
            
            if capture_method == 'scrcpy':
                self.logger.info("Using scrcpy capture")
                self.capture = ScrcpyCapture(self.config.config)
            elif capture_method == 'adb':
                self.logger.info("Using ADB capture")
                self.capture = ADBCapture(self.config.config)
            elif capture_method == 'emulator':
                self.logger.info("Using emulator capture")
                self.capture = EmulatorCapture(self.config.config)
            else:
                self.logger.error(f"Unknown capture method: {capture_method}")
                self.logger.error("Valid options: scrcpy, adb, emulator")
                return False
            
            if not self.capture.initialize():
                self.logger.error("Failed to initialize capture")
                return False
            
            # 2. Detectores
            self.logger.info("Initializing detectors...")
            self.table_detector = TableDetector(self.config.config, self.logger)
            self.ball_detector = BallDetector(self.config.config, self.logger)
            
            # 3. Motor de física
            self.logger.info("Initializing physics engine...")
            self.trajectory_calc = TrajectoryCalculator(self.config.config, self.logger)
            
            # 4. Renderer
            self.logger.info("Initializing renderer...")
            self.renderer = TrajectoryRenderer(self.config.config)
            
            self.logger.info("✓ All systems initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Initialization failed: {e}")
            return False
    
    def calibrate(self) -> bool:
        """Calibrar el sistema"""
        if not self.capture or not self.table_detector:
            self.logger.error("Systems not initialized")
            return False
        
        try:
            self.logger.info("Starting calibration...")
            
            # Capturar un frame
            frame = self.capture.capture()
            
            # Calibrar mesa
            if self.table_detector.calibrate(frame):
                self.is_calibrated = True
                self.logger.info("✓ Calibration successful")
                return True
            else:
                self.logger.error("Calibration failed")
                return False
                
        except Exception as e:
            self.logger.error(f"Calibration error: {e}")
            return False
    
    def run(self):
        """Loop principal"""
        if not self.is_calibrated:
            self.logger.error("System not calibrated. Run calibrate() first.")
            return
        
        self.is_running = True
        self.logger.info("Starting main loop...")
        
        fps = self.config.get('capture.fps', 30)
        frame_time = 1.0 / fps
        
        try:
            while self.is_running:
                loop_start = time.time()
                
                # 1. Capturar frame
                frame = self.capture.capture()
                
                # 2. Detectar bolas
                target_balls, cue_ball = self.ball_detector.detect(
                    frame, self.table_detector.table_bounds
                )
                
                # 3. Si hay bola blanca, calcular trayectorias
                if cue_ball and target_balls:
                    trajectories = self.trajectory_calc.calculate_all(
                        cue_ball, target_balls, self.table_detector.pockets
                    )
                    
                    # 4. Renderizar overlay
                    if trajectories:
                        frame = self.renderer.render(frame, trajectories)
                
                # 5. Mostrar resultado
                cv2.imshow("Pool Aim Assistant", frame)
                
                # Control de FPS
                elapsed = time.time() - loop_start
                wait_time = max(1, int((frame_time - elapsed) * 1000))
                
                # Tecla ESC para salir
                if cv2.waitKey(wait_time) & 0xFF == 27:
                    self.logger.info("Exit requested")
                    break
                    
        except KeyboardInterrupt:
            self.logger.info("Interrupted by user")
        except Exception as e:
            self.logger.error(f"Runtime error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Detener y limpiar"""
        self.is_running = False
        
        if self.capture:
            self.capture.cleanup()
        
        cv2.destroyAllWindows()
        self.logger.info("Pool Assistant stopped")