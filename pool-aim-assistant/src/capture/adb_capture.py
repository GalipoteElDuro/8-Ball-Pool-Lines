import cv2
import numpy as np
import subprocess
import time
from typing import Optional

class ADBCapture(BaseCapture):
    """Captura directa vía ADB (más lento pero no requiere ventana)"""
    
    def __init__(self, config: dict):
        super().__init__(config)
        self.device_id = config.get('capture.device_id')
        self.adb_available = False
    
    def initialize(self) -> bool:
        """Verificar ADB y dispositivo"""
        try:
            # Verificar ADB
            result = subprocess.run(
                ['adb', 'version'],
                capture_output=True,
                timeout=5
            )
            
            if result.returncode != 0:
                print("✗ ADB not found. Please install Android SDK Platform Tools")
                return False
            
            self.adb_available = True
            print("✓ ADB found")
            
            # Verificar dispositivo
            devices = self._get_devices()
            
            if not devices:
                print("✗ No devices connected")
                print("  Connect your device and enable USB debugging")
                return False
            
            # Seleccionar dispositivo
            if self.device_id:
                if self.device_id not in devices:
                    print(f"✗ Device {self.device_id} not found")
                    return False
            else:
                self.device_id = devices[0]
            
            print(f"✓ Using device: {self.device_id}")
            return True
            
        except Exception as e:
            print(f"Error initializing ADB capture: {e}")
            return False
    
    def _get_devices(self) -> list:
        """Obtener lista de dispositivos conectados"""
        try:
            result = subprocess.run(
                ['adb', 'devices'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            devices = []
            lines = result.stdout.strip().split('\n')[1:]
            
            for line in lines:
                if line.strip() and '\tdevice' in line:
                    device_id = line.split('\t')[0]
                    devices.append(device_id)
            
            return devices
        except:
            return []
    
    def capture(self) -> np.ndarray:
        """
        Capturar screenshot vía ADB
        Nota: Este método es más lento (~100-200ms por frame)
        """
        try:
            # Construir comando ADB
            cmd = ['adb']
            if self.device_id:
                cmd.extend(['-s', self.device_id])
            cmd.extend(['exec-out', 'screencap', '-p'])
            
            # Ejecutar y capturar
            result = subprocess.run(
                cmd,
                capture_output=True,
                timeout=1
            )
            
            if result.returncode != 0:
                print("Error capturing screenshot")
                return np.zeros((100, 100, 3), dtype=np.uint8)
            
            # Decodificar imagen
            img_array = np.frombuffer(result.stdout, dtype=np.uint8)
            frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
            
            if frame is None:
                print("Error decoding screenshot")
                return np.zeros((100, 100, 3), dtype=np.uint8)
            
            return frame
            
        except subprocess.TimeoutExpired:
            print("Screenshot timeout")
            return np.zeros((100, 100, 3), dtype=np.uint8)
        except Exception as e:
            print(f"Capture error: {e}")
            return np.zeros((100, 100, 3), dtype=np.uint8)
    
    def cleanup(self):
        """No hay recursos que limpiar"""
        pass
    
    @property
    def is_ready(self) -> bool:
        return self.adb_available