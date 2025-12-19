import numpy as np
from typing import Tuple
import math

class GeometryUtils:
    """Utilidades geométricas para cálculos de billar"""
    
    @staticmethod
    def distance(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
        """Distancia euclidiana entre dos puntos"""
        return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    
    @staticmethod
    def normalize_vector(vec: Tuple[float, float]) -> Tuple[float, float]:
        """Normalizar un vector a longitud 1"""
        length = math.sqrt(vec[0]**2 + vec[1]**2)
        if length == 0:
            return (0, 0)
        return (vec[0] / length, vec[1] / length)
    
    @staticmethod
    def point_to_line_distance(point: Tuple[float, float], 
                               line_start: Tuple[float, float], 
                               line_end: Tuple[float, float]) -> float:
        """
        Distancia de un punto a una línea definida por dos puntos
        """
        x0, y0 = point
        x1, y1 = line_start
        x2, y2 = line_end
        
        numerator = abs((y2-y1)*x0 - (x2-x1)*y0 + x2*y1 - y2*x1)
        denominator = math.sqrt((y2-y1)**2 + (x2-x1)**2)
        
        return numerator / denominator if denominator > 0 else float('inf')
    
    @staticmethod
    def angle_between_points(p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
        """Ángulo en radianes desde p1 hacia p2"""
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
        return math.atan2(dy, dx)
    
    @staticmethod
    def calculate_contact_point(target_pos: Tuple[float, float],
                                pocket_pos: Tuple[float, float],
                                ball_radius: float) -> Tuple[float, float]:
        """
        Calcular el punto de contacto ideal para embocar una bola
        """
        # Vector de bola a tronera
        dx = pocket_pos[0] - target_pos[0]
        dy = pocket_pos[1] - target_pos[1]
        dist = math.sqrt(dx*dx + dy*dy)
        
        if dist == 0:
            return target_pos
        
        # Vector unitario
        ux = dx / dist
        uy = dy / dist
        
        # Punto de contacto: retroceder 2 radios desde el centro
        contact_x = target_pos[0] - ux * (2 * ball_radius)
        contact_y = target_pos[1] - uy * (2 * ball_radius)
        
        return (contact_x, contact_y)