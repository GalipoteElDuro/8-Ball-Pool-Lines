from abc import ABC, abstractmethod
import numpy as np

class BaseCapture(ABC):
    """Clase base abstracta para captura de pantalla"""
    
    def __init__(self, config: dict):
        self.config = config
        self.fps = config.get('capture.fps', 30)
        self.frame_time = 1.0 / self.fps
    
    @abstractmethod
    def initialize(self) -> bool:
        """Inicializar el sistema de captura"""
        pass
    
    @abstractmethod
    def capture(self) -> np.ndarray:
        """Capturar un frame. Retorna imagen BGR"""
        pass
    
    @abstractmethod
    def cleanup(self):
        """Limpiar recursos"""
        pass
    
    @property
    @abstractmethod
    def is_ready(self) -> bool:
        """Verificar si está listo para capturar"""
        pass