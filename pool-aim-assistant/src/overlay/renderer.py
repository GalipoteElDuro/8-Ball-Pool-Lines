import cv2
import numpy as np
from typing import List, Tuple
from src.utils.constants import Trajectory

class TrajectoryRenderer:
    """Renderiza trayectorias sobre la imagen"""
    
    def __init__(self, config: dict):
        self.config = config
        
        self.line_width = config.get('overlay.line_width', 3)
        self.show_aim_point = config.get('overlay.show_aim_point', True)
        self.show_pocket_line = config.get('overlay.show_pocket_line', True)
        
        # Colores para las trayectorias
        self.colors = [
            tuple(config.get('overlay.colors.trajectory1', [255, 255, 0, 200])),
            tuple(config.get('overlay.colors.trajectory2', [0, 255, 0, 180])),
            tuple(config.get('overlay.colors.trajectory3', [255, 0, 0, 180]))
        ]
        
        self.pocket_color = tuple(config.get('overlay.colors.pocket_line', [255, 255, 255, 150]))
        self.aim_color = tuple(config.get('overlay.colors.aim_point', [0, 255, 255, 200]))
    
    def render(self, frame: np.ndarray, trajectories: List[Trajectory]) -> np.ndarray:
        """
        Dibujar trayectorias sobre el frame
        Retorna frame con overlay
        """
        # Crear capa transparente
        overlay = frame.copy()
        
        for i, traj in enumerate(trajectories):
            color = self.colors[i % len(self.colors)][:3]  # Solo BGR
            
            # 1. Línea de tiro (cue -> punto de contacto)
            cv2.line(
                overlay,
                tuple(map(int, traj.cue_ball.position)),
                tuple(map(int, traj.contact_point)),
                color,
                self.line_width,
                cv2.LINE_AA
            )
            
            # 2. Línea objetivo -> tronera (si configurado)
            if self.show_pocket_line:
                cv2.line(
                    overlay,
                    tuple(map(int, traj.target_ball.position)),
                    tuple(map(int, traj.pocket.position)),
                    self.pocket_color[:3],
                    max(1, self.line_width - 1),
                    cv2.LINE_AA
                )
            
            # 3. Punto de contacto (si configurado)
            if self.show_aim_point:
                cv2.circle(
                    overlay,
                    tuple(map(int, traj.contact_point)),
                    8,
                    color,
                    -1
                )
                cv2.circle(
                    overlay,
                    tuple(map(int, traj.contact_point)),
                    10,
                    color,
                    2
                )
            
            # 4. Indicador de dificultad
            self._draw_difficulty_indicator(
                overlay, traj, i, color
            )
        
        # Mezclar con opacidad
        alpha = self.config.get('overlay.opacity', 0.7)
        result = cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)
        
        return result
    
    def _draw_difficulty_indicator(self, 
                                   overlay: np.ndarray,
                                   traj: Trajectory,
                                   index: int,
                                   color: Tuple[int, int, int]):
        """Dibujar indicador de dificultad"""
        # Posición cerca de la bola blanca
        x = int(traj.cue_ball.position[0] + 30)
        y = int(traj.cue_ball.position[1] + index * 25)
        
        # Texto de dificultad
        difficulty_text = f"#{index+1}: {traj.difficulty:.0f}"
        if traj.is_blocked:
            difficulty_text += " (BLOCKED)"
        
        # Fondo semi-transparente
        text_size = cv2.getTextSize(
            difficulty_text, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1
        )[0]
        
        cv2.rectangle(
            overlay,
            (x - 5, y - text_size[1] - 5),
            (x + text_size[0] + 5, y + 5),
            (0, 0, 0),
            -1
        )
        
        # Texto
        cv2.putText(
            overlay,
            difficulty_text,
            (x, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            1,
            cv2.LINE_AA
        )