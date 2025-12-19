from typing import List, Optional
from src.utils.constants import Ball, Pocket, Trajectory, BallType
from src.physics.geometry import GeometryUtils
from src.physics.collision import CollisionDetector
import math

class TrajectoryCalculator:
    """Calcula trayectorias óptimas"""
    
    def __init__(self, config: dict, logger):
        self.config = config
        self.logger = logger
        
        self.ball_radius = config.get('physics.ball_radius', 20)
        self.max_distance = config.get('physics.max_trajectory_distance', 2000)
        self.min_distance = config.get('physics.min_shot_distance', 50)
        
        self.collision_detector = CollisionDetector(self.ball_radius)
    
    def calculate_all(self, 
                     cue_ball: Ball,
                     target_balls: List[Ball],
                     pockets: List[Tuple[int, int]]) -> List[Trajectory]:
        """
        Calcular todas las trayectorias posibles
        Retorna las mejores ordenadas por dificultad
        """
        trajectories = []
        
        # Convertir pockets a objetos Pocket
        pocket_objects = [
            Pocket(pos, f"pocket_{i}") 
            for i, pos in enumerate(pockets)
        ]
        
        for target in target_balls:
            for pocket in pocket_objects:
                traj = self._calculate_shot(
                    cue_ball, target, pocket, target_balls
                )
                
                if traj:
                    trajectories.append(traj)
        
        # Ordenar por dificultad (menor = más fácil)
        trajectories.sort(key=lambda t: t.difficulty)
        
        # Retornar top N configurado
        max_traj = self.config.get('overlay.max_trajectories', 3)
        return trajectories[:max_traj]
    
    def _calculate_shot(self,
                       cue: Ball,
                       target: Ball,
                       pocket: Pocket,
                       all_balls: List[Ball]) -> Optional[Trajectory]:
        """Calcular un tiro específico"""
        
        # Distancia target -> pocket
        dist_to_pocket = GeometryUtils.distance(
            target.position, pocket.position
        )
        
        # Muy cerca de la tronera (no válido)
        if dist_to_pocket < 60:
            return None
        
        # Calcular punto de contacto ideal
        contact_point = GeometryUtils.calculate_contact_point(
            target.position, pocket.position, self.ball_radius
        )
        
        # Distancia cue -> punto de contacto
        aim_distance = GeometryUtils.distance(
            cue.position, contact_point
        )
        
        # Validar distancias
        if aim_distance < self.min_distance or aim_distance > self.max_distance:
            return None
        
        # Ángulo de tiro
        aim_angle = GeometryUtils.angle_between_points(
            cue.position, contact_point
        )
        
        # Verificar si está bloqueado
        is_blocked = self.collision_detector.is_path_blocked(
            cue.position, contact_point, all_balls, target
        )
        
        # Calcular dificultad
        difficulty = self._calculate_difficulty(
            aim_distance, dist_to_pocket, aim_angle, is_blocked
        )
        
        return Trajectory(
            cue_ball=cue,
            target_ball=target,
            pocket=pocket,
            contact_point=contact_point,
            aim_angle=aim_angle,
            distance=aim_distance,
            difficulty=difficulty,
            is_blocked=is_blocked
        )
    
    def _calculate_difficulty(self,
                            aim_distance: float,
                            pocket_distance: float,
                            angle: float,
                            is_blocked: bool) -> float:
        """
        Calcular dificultad del tiro (0-100)
        Menor = más fácil
        """
        difficulty = 0
        
        # Distancia: más lejos = más difícil
        difficulty += min(aim_distance / 10, 30)
        
        # Distancia a tronera: más lejos = más difícil
        difficulty += min(pocket_distance / 20, 20)
        
        # Ángulo extremo: más difícil
        angle_deg = abs(math.degrees(angle))
        if angle_deg > 60:
            difficulty += 15
        elif angle_deg > 45:
            difficulty += 10
        
        # Bloqueado: muy difícil
        if is_blocked:
            difficulty += 50
        
        return min(difficulty, 100)