import cv2
import numpy as np
from typing import List, Optional, Tuple
from src.utils.constants import Ball, BallType

class BallDetector:
    """Detecta bolas usando Hough Circles"""
    
    def __init__(self, config: dict, logger):
        self.config = config
        self.logger = logger
        
        # Parámetros de Hough
        self.param1 = config.get('detection.balls.hough_param1', 50)
        self.param2 = config.get('detection.balls.hough_param2', 30)
        self.min_radius = config.get('detection.balls.min_radius', 15)
        self.max_radius = config.get('detection.balls.max_radius', 35)
        self.min_dist = config.get('detection.balls.min_dist', 40)
        
        # Clasificación
        self.white_threshold = config.get('detection.classification.white_threshold', 200)
        self.striped_ratio = config.get('detection.classification.striped_ratio', 0.20)
    
    def detect(self, frame: np.ndarray, table_bounds: Tuple[int, int, int, int]) -> Tuple[List[Ball], Optional[Ball]]:
        """
        Detectar todas las bolas en el frame
        Retorna: (bolas objetivo, bola blanca)
        """
        x, y, w, h = table_bounds
        roi = frame[y:y+h, x:x+w]
        
        # Preprocesar
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (9, 9), 2)
        
        # Detectar círculos
        circles = cv2.HoughCircles(
            blurred,
            cv2.HOUGH_GRADIENT,
            dp=1,
            minDist=self.min_dist,
            param1=self.param1,
            param2=self.param2,
            minRadius=self.min_radius,
            maxRadius=self.max_radius
        )
        
        if circles is None:
            return [], None
        
        circles = np.uint16(np.around(circles[0, :]))
        
        # Clasificar cada círculo
        target_balls = []
        cue_ball = None
        
        for circle in circles:
            cx, cy, r = circle
            
            # Coordenadas absolutas
            abs_x = x + cx
            abs_y = y + cy
            
            # Extraer región de la bola
            ball_roi = self._extract_ball_roi(roi, cx, cy, r)
            
            if ball_roi is None:
                continue
            
            # Clasificar tipo
            ball_type, color = self._classify_ball(ball_roi)
            
            ball = Ball(
                position=(abs_x, abs_y),
                radius=r,
                ball_type=ball_type,
                color=color
            )
            
            if ball_type == BallType.CUE:
                cue_ball = ball
            else:
                target_balls.append(ball)
        
        self.logger.debug(f"Detected: {len(target_balls)} target balls, cue_ball={'Yes' if cue_ball else 'No'}")
        
        return target_balls, cue_ball
    
    def _extract_ball_roi(self, roi: np.ndarray, cx: int, cy: int, r: int) -> Optional[np.ndarray]:
        """Extraer región cuadrada de la bola"""
        try:
            y1 = max(0, cy - r)
            y2 = min(roi.shape[0], cy + r)
            x1 = max(0, cx - r)
            x2 = min(roi.shape[1], cx + r)
            
            return roi[y1:y2, x1:x2]
        except:
            return None
    
    def _classify_ball(self, ball_roi: np.ndarray) -> Tuple[BallType, Tuple[int, int, int]]:
        """
        Clasificar tipo de bola: CUE, SOLID, STRIPED
        Retorna: (tipo, color_promedio)
        """
        # Color promedio
        avg_color = cv2.mean(ball_roi)[:3]
        b, g, r = [int(c) for c in avg_color]
        
        # ¿Es la bola blanca?
        if r > self.white_threshold and g > self.white_threshold and b > self.white_threshold:
            return BallType.CUE, (r, g, b)
        
        # ¿Es negra (bola 8)?
        if r < 50 and g < 50 and b < 50:
            return BallType.EIGHT, (r, g, b)
        
        # Contar píxeles blancos para detectar rayadas
        white_mask = (ball_roi[:, :, 0] > self.white_threshold) & \
                     (ball_roi[:, :, 1] > self.white_threshold) & \
                     (ball_roi[:, :, 2] > self.white_threshold)
        
        white_pixels = np.sum(white_mask)
        total_pixels = ball_roi.shape[0] * ball_roi.shape[1]
        white_ratio = white_pixels / total_pixels if total_pixels > 0 else 0
        
        # Si >20% es blanco -> rayada
        ball_type = BallType.STRIPED if white_ratio > self.striped_ratio else BallType.SOLID
        
        return ball_type, (r, g, b)