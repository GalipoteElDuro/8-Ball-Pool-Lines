from typing import List, Tuple
from src.utils.constants import Ball
from src.physics.geometry import GeometryUtils

class CollisionDetector:
    """Detecta colisiones entre bolas"""
    
    def __init__(self, ball_radius: float):
        self.ball_radius = ball_radius
        self.collision_tolerance = 5  # Píxeles de margen
    
    def is_path_blocked(self, 
                       start: Tuple[float, float],
                       end: Tuple[float, float],
                       obstacles: List[Ball],
                       ignore_ball: Ball = None) -> bool:
        """
        Verificar si hay bolas bloqueando el camino
        """
        for ball in obstacles:
            # Ignorar la bola objetivo
            if ignore_ball and ball == ignore_ball:
                continue
            
            # Calcular distancia del centro de la bola a la línea
            dist = GeometryUtils.point_to_line_distance(
                ball.position, start, end
            )
            
            # Si la distancia es menor a 2 radios + tolerancia, está bloqueado
            if dist < (2 * self.ball_radius + self.collision_tolerance):
                # Verificar que esté entre start y end
                if self._is_between(ball.position, start, end):
                    return True
        
        return False
    
    def _is_between(self, point: Tuple[float, float],
                    start: Tuple[float, float],
                    end: Tuple[float, float]) -> bool:
        """Verificar si un punto está entre start y end"""
        dist_start = GeometryUtils.distance(point, start)
        dist_end = GeometryUtils.distance(point, end)
        total_dist = GeometryUtils.distance(start, end)
        
        # Con un margen de error
        return (dist_start + dist_end) <= (total_dist + 10)