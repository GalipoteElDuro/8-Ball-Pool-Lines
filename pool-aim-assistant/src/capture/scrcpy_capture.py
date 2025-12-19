import cv2
import numpy as np
import mss
import time
import subprocess
import platform
from typing import Optional

class ScrcpyCapture(BaseCapture):
    """Captura desde ventana de scrcpy"""
    
    def __init__(self, config: dict):
        super().__init__(config)
        self.sct = mss.mss()
        self.monitor: Optional[dict] = None
        self.scrcpy_process = None
        self.window_title = "scrcpy"
    
    def initialize(self) -> bool:
        """Inicializar scrcpy y captura"""
        try:
            # Verificar si scrcpy está instalado
            if not self._check_scrcpy():
                print("✗ scrcpy not found. Please install scrcpy first.")
                print("  Windows: scoop install scrcpy")
                print("  Linux: sudo apt install scrcpy")
                print("  Mac: brew install scrcpy")
                return False
            
            # Verificar dispositivo conectado
            if not self._check_device():
                print("✗ No Android device connected via ADB")
                print("  Connect your device and enable USB debugging")
                return False
            
            # Iniciar scrcpy si no está corriendo
            if not self._is_scrcpy_running():
                print("Starting scrcpy...")
                if not self._start_scrcpy():
                    print("✗ Failed to start scrcpy")
                    return False
                time.sleep(2)  # Esperar a que se abra
            
            # Encontrar ventana de scrcpy
            self.monitor = self._find_scrcpy_window()
            
            if self.monitor:
                print(f"✓ scrcpy window found")
                print(f"  Position: {self.monitor}")
                return True
            else:
                print(f"✗ scrcpy window not found")
                print("  Make sure scrcpy window is visible")
                return False
                
        except Exception as e:
            print(f"Error initializing scrcpy capture: {e}")
            return False
    
    def _check_scrcpy(self) -> bool:
        """Verificar si scrcpy está instalado"""
        try:
            result = subprocess.run(
                ['scrcpy', '--version'], 
                capture_output=True, 
                timeout=5
            )
            return result.returncode == 0
        except:
            return False
    
    def _check_device(self) -> bool:
        """Verificar si hay dispositivo conectado"""
        try:
            result = subprocess.run(
                ['adb', 'devices'], 
                capture_output=True, 
                text=True,
                timeout=5
            )
            # Buscar líneas con dispositivos (que no sean "List of devices")
            lines = result.stdout.strip().split('\n')[1:]
            devices = [line for line in lines if line.strip() and 'device' in line]
            return len(devices) > 0
        except:
            return False
    
    def _is_scrcpy_running(self) -> bool:
        """Verificar si scrcpy ya está corriendo"""
        try:
            system = platform.system()
            if system == "Windows":
                result = subprocess.run(
                    ['tasklist', '/FI', 'IMAGENAME eq scrcpy.exe'],
                    capture_output=True,
                    text=True
                )
                return 'scrcpy.exe' in result.stdout
            else:  # Linux/Mac
                result = subprocess.run(
                    ['pgrep', '-f', 'scrcpy'],
                    capture_output=True
                )
                return result.returncode == 0
        except:
            return False
    
    def _start_scrcpy(self) -> bool:
        """Iniciar scrcpy"""
        try:
            # Opciones de scrcpy para mejor performance
            cmd = [
                'scrcpy',
                '--max-size', '1080',      # Limitar resolución
                '--max-fps', '30',         # Limitar FPS
                '--window-borderless',     # Sin bordes
                '--stay-awake',            # Mantener pantalla encendida
                '--turn-screen-off',       # Apagar pantalla del dispositivo
            ]
            
            # Iniciar en background
            if platform.system() == "Windows":
                self.scrcpy_process = subprocess.Popen(
                    cmd,
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
            else:
                self.scrcpy_process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL
                )
            
            return True
        except Exception as e:
            print(f"Failed to start scrcpy: {e}")
            return False
    
    def _find_scrcpy_window(self) -> Optional[dict]:
        """Encontrar ventana de scrcpy"""
        system = platform.system()
        
        if system == "Windows":
            return self._find_window_windows()
        elif system == "Linux":
            return self._find_window_linux()
        elif system == "Darwin":  # Mac
            return self._find_window_mac()
        else:
            # Fallback: usar monitor principal
            return self.sct.monitors[1]
    
    def _find_window_windows(self) -> Optional[dict]:
        """Encontrar ventana en Windows usando win32gui"""
        try:
            import win32gui
            
            def callback(hwnd, windows):
                if win32gui.IsWindowVisible(hwnd):
                    title = win32gui.GetWindowText(hwnd)
                    if title and title.startswith(self.window_title):
                        windows.append(hwnd)
                return True
            
            windows = []
            win32gui.EnumWindows(callback, windows)
            
            if windows:
                hwnd = windows[0]
                rect = win32gui.GetWindowRect(hwnd)
                return {
                    "left": rect[0],
                    "top": rect[1],
                    "width": rect[2] - rect[0],
                    "height": rect[3] - rect[1]
                }
        except ImportError:
            print("Warning: win32gui not available. Install pywin32 for better window detection")
        except Exception as e:
            print(f"Error finding window: {e}")
        
        return None
    
    def _find_window_linux(self) -> Optional[dict]:
        """Encontrar ventana en Linux usando wmctrl"""
        try:
            result = subprocess.run(
                ['wmctrl', '-lG'],
                capture_output=True,
                text=True,
                timeout=2
            )
            
            for line in result.stdout.split('\n'):
                if self.window_title.lower() in line.lower():
                    parts = line.split()
                    if len(parts) >= 7:
                        return {
                            "left": int(parts[2]),
                            "top": int(parts[3]),
                            "width": int(parts[4]),
                            "height": int(parts[5])
                        }
        except FileNotFoundError:
            print("Warning: wmctrl not found. Install with: sudo apt install wmctrl")
        except Exception as e:
            print(f"Error finding window: {e}")
        
        return None
    
    def _find_window_mac(self) -> Optional[dict]:
        """Encontrar ventana en Mac"""
        # TODO: Implementar detección en Mac
        # Por ahora usar coordenadas por defecto
        return {
            "left": 100,
            "top": 100,
            "width": 400,
            "height": 700
        }
    
    def capture(self) -> np.ndarray:
        """Capturar frame de scrcpy"""
        screenshot = self.sct.grab(self.monitor)
        frame = np.array(screenshot)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        return frame
    
    def cleanup(self):
        """Cerrar recursos"""
        self.sct.close()
        
        # Cerrar scrcpy si lo iniciamos nosotros
        if self.scrcpy_process:
            try:
                self.scrcpy_process.terminate()
                self.scrcpy_process.wait(timeout=5)
            except:
                self.scrcpy_process.kill()
    
    @property
    def is_ready(self) -> bool:
        return self.monitor is not None