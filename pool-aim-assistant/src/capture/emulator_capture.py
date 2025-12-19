import cv2
import numpy as np
import mss
import time
import platform
import subprocess
from typing import Optional

class EmulatorCapture(BaseCapture):
    """Captura desde ventana de emulador"""
    
    def __init__(self, config: dict):
        super().__init__(config)
        self.sct = mss.mss()
        self.monitor: Optional[dict] = None
        self.window_title = config.get('capture.window_title', 'LDPlayer')
    
    def initialize(self) -> bool:
        """Encontrar y configurar la ventana del emulador"""
        try:
            # Intentar encontrar la ventana
            self.monitor = self._find_window()
            
            if self.monitor:
                print(f"✓ Emulator window found: {self.window_title}")
                print(f"  Position: {self.monitor}")
                return True
            else:
                print(f"✗ Emulator window not found: {self.window_title}")
                print("  Available options:")
                print("  1. Make sure the emulator is running")
                print("  2. Update window_title in config.yaml")
                print("  3. Use manual coordinates (see below)")
                
                # Mostrar monitores disponibles
                print(f"\n  Available monitors:")
                for i, mon in enumerate(self.sct.monitors):
                    if i == 0:
                        continue
                    print(f"  Monitor {i}: {mon}")
                
                # Usar pantalla completa como fallback
                self.monitor = self.sct.monitors[1]
                print(f"\n  Using full screen as fallback")
                return True
                
        except Exception as e:
            print(f"Error initializing emulator capture: {e}")
            return False
    
    def _find_window(self) -> Optional[dict]:
        """Encontrar ventana del emulador según el sistema operativo"""
        system = platform.system()
        
        if system == "Windows":
            return self._find_window_windows()
        elif system == "Linux":
            return self._find_window_linux()
        elif system == "Darwin":  # Mac
            return self._find_window_mac()
        else:
            return None
    
    def _find_window_windows(self) -> Optional[dict]:
        """Encontrar ventana en Windows"""
        try:
            import win32gui
            
            def callback(hwnd, windows):
                if win32gui.IsWindowVisible(hwnd):
                    title = win32gui.GetWindowText(hwnd)
                    if title and self.window_title.lower() in title.lower():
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
            print("Warning: win32gui not available")
            print("Install with: pip install pywin32")
        except Exception as e:
            print(f"Error: {e}")
        
        return None
    
    def _find_window_linux(self) -> Optional[dict]:
        """Encontrar ventana en Linux"""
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
            print("Warning: wmctrl not found")
            print("Install with: sudo apt install wmctrl")
        except Exception as e:
            print(f"Error: {e}")
        
        return None
    
    def _find_window_mac(self) -> Optional[dict]:
        """Encontrar ventana en Mac"""
        # TODO: Implementar con AppleScript o similar
        print("Mac window detection not implemented yet")
        print("Please set manual coordinates in config.yaml")
        return None
    
    def capture(self) -> np.ndarray:
        """Capturar frame de la ventana"""
        screenshot = self.sct.grab(self.monitor)
        frame = np.array(screenshot)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        return frame
    
    def cleanup(self):
        """Cerrar recursos"""
        self.sct.close()
    
    @property
    def is_ready(self) -> bool:
        return self.monitor is not None