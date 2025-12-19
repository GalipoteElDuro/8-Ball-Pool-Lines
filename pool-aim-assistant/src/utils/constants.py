from enum import Enum
from dataclasses import dataclass
from typing import Tuple

class BallType(Enum):
    """Tipos de bolas"""
    CUE = "cue"           # Bola blanca
    SOLID = "solid"       # Lisa (1-7)
    STRIPED = "striped"   # Rayada (9-15)
    EIGHT = "eight"       # Bola 8

@dataclass
class Ball:
    """Representa una bola en la mesa"""
    position: Tuple[int, int]  # (x, y)
    radius: int
    ball_type: BallType
    color: Tuple[int, int, int] = (0, 0, 0)
    number: int = 0

@dataclass
class Pocket:
    """Representa una tronera"""
    position: Tuple[int, int]
    name: str  # "top_left", "top_center", etc.

@dataclass
class Trajectory:
    """Representa una trayectoria calculada"""
    cue_ball: Ball
    target_ball: Ball
    pocket: Pocket
    contact_point: Tuple[float, float]
    aim_angle: float
    distance: float
    difficulty: float
    is_blocked: bool = False

# Posiciones relativas de las troneras (porcentajes)
POCKET_POSITIONS = {
    "top_left": (0.02, 0.02),
    "top_center": (0.50, 0.02),
    "top_right": (0.98, 0.02),
    "bottom_left": (0.02, 0.98),
    "bottom_center": (0.50, 0.98),
    "bottom_right": (0.98, 0.98)
}