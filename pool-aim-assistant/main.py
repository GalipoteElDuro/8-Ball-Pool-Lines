# Punto de entrada principal
from src.core.assistant import PoolAssistant

def main():
    """Punto de entrada principal"""
    
    print("=" * 60)
    print("  🎱 POOL AIM ASSISTANT")
    print("=" * 60)
    print()
    
    # Crear asistente
    assistant = PoolAssistant("config.yaml")
    
    # Inicializar
    print("Initializing systems...")
    if not assistant.initialize():
        print("❌ Failed to initialize")
        return
    
    print()
    print("✓ Systems ready")
    print()
    
    # Calibrar
    print("Calibrating table detection...")
    if not assistant.calibrate():
        print("❌ Calibration failed")
        print("Make sure the game is visible on screen")
        return
    
    print()
    print("✓ Calibration complete")
    print()
    print("Starting assistant...")
    print("Press ESC to exit")
    print()
    
    # Ejecutar
    assistant.run()
    
    print()
    print("Goodbye! 👋")


if __name__ == "__main__":
    main()