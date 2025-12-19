import cv2
import numpy as np
from typing import Optional, Tuple, List

class TableDetector:
    """Detecta el área de juego y calibra el sistema"""
    
    def __init__(self, config: dict, logger):
        self.config = config
        self.logger = logger
        
        # Parámetros HSV para el tapete
        self.hsv_lower = np.array(config.get('detection.table.hsv_lower'))
        self.hsv_upper = np.array(config.get('detection.table.hsv_upper'))
        self.min_area = config.get('detection.table.min_area', 100000)
        
        # Estado
        self.table_bounds: Optional[Tuple[int, int, int, int]] = None
        self.pockets: List[Tuple[int, int]] = []
        self.is_calibrated = False
    
    def calibrate(self, frame: np.ndarray) -> bool:
        """
        Calibrar detectando la mesa una vez
        Retorna True si tuvo éxito
        """
        try:
            self.logger.info("Starting table calibration...")
            
            # Detectar área de la mesa
            self.table_bounds = self._detect_table_area(frame)
            
            if self.table_bounds is None:
                self.logger.error("Failed to detect table area")
                return False
            
            # Calcular posiciones de troneras
            self._calculate_pockets()
            
            self.is_calibrated = True
            self.logger.info(f"✓ Table calibrated: bounds={self.table_bounds}")
            self.logger.info(f"✓ Pockets detected: {len(self.pockets)}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Calibration failed: {e}")
            return False
    
    def _detect_table_area(self, frame: np.ndarray) -> Optional[Tuple[int, int, int, int]]:
        """Detectar el rectángulo del tapete azul"""
        # Convertir a HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Crear máscara para el tapete
        mask = cv2.inRange(hsv, self.hsv_lower, self.hsv_upper)
        
        # Operaciones morfológicas para limpiar
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        
        # Encontrar contornos
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if not contours:
            return None
        
        # Tomar el contorno más grande
        largest_contour = max(contours, key=cv2.contourArea)
        
        # Verificar que sea suficientemente grande
        area = cv2.contourArea(largest_contour)
        if area < self.min_area:
            self.logger.warning(f"Table area too small: {area} < {self.min_area}")
            return None
        
        # Obtener bounding box
        x, y, w, h = cv2.boundingRect(largest_contour)
        
        # Agregar margen de seguridad (5%)
        margin_x = int(w * 0.05)
        margin_y = int(h * 0.05)
        
        x = max(0, x + margin_x)
        y = max(0, y + margin_y)
        w = w - 2 * margin_x
        h = h - 2 * margin_y
        
        return (x, y, w, h)
    
    def _calculate_pockets(self):
        """Calcular posiciones de las 6 troneras"""
        if self.table_bounds is None:
            return
        
        x, y, w, h = self.table_bounds
        
        from src.utils.constants import POCKET_POSITIONS
        
        self.pockets = []
        for name, (rel_x, rel_y) in POCKET_POSITIONS.items():
            pocket_x = int(x + w * rel_x)
            pocket_y = int(y + h * rel_y)
            self.pockets.append((pocket_x, pocket_y))
    
    def get_roi(self, frame: np.ndarray) -> np.ndarray:
        """Extraer región de interés (mesa)"""
        if not self.is_calibrated:
            return frame
        
        x, y, w, h = self.table_bounds
        return frame[y:y+h, x:x+w]
    
    def to_absolute_coords(self, x: int, y: int) -> Tuple[int, int]:
        """Convertir coordenadas relativas a absolutas"""
        if not self.is_calibrated:
            return (x, y)
        
        table_x, table_y, _, _ = self.table_bounds
        return (table_x + x, table_y + y)