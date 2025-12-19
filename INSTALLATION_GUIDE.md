# 📦 Guía de Instalación Detallada

## Windows

### 1. Instalar Python
- Descarga Python 3.8+ desde [python.org](https://python.org)
- Durante instalación, marca "Add Python to PATH"
- Verifica: `python --version`

### 2. Instalar Git (opcional)
- Descarga desde [git-scm.com](https://git-scm.com)

### 3. Clonar/Descargar proyecto
```bash
git clone https://github.com/tu-usuario/pool-aim-assistant.git
cd pool-aim-assistant
```

### 4. Crear entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
```

### 5. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 6. Instalar emulador
Opciones recomendadas:
- **LDPlayer**: https://www.ldplayer.net/
- **BlueStacks**: https://www.bluestacks.com/
- **NoxPlayer**: https://www.bignox.com/

### 7. Configurar
1. Abre `config.yaml`
2. Cambia `window_title` al nombre de tu emulador
3. Guarda los cambios

### 8. Ejecutar
```bash
python main.py
```

## Linux

### 1. Instalar Python y pip
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip python3-venv

# Fedora
sudo dnf install python3 python3-pip

# Arch
sudo pacman -S python python-pip
```

### 2. Instalar dependencias del sistema
```bash
# Ubuntu/Debian
sudo apt install python3-opencv libgl1-mesa-glx

# Fedora
sudo dnf install opencv python3-opencv

# Arch
sudo pacman -S opencv python-opencv
```

### 3. Clonar proyecto
```bash
git clone https://github.com/tu-usuario/pool-aim-assistant.git
cd pool-aim-assistant
```

### 4. Crear entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

### 5. Instalar dependencias Python
```bash
pip install -r requirements.txt
```

### 6. Instalar scrcpy (alternativa a emulador)
```bash
# Ubuntu/Debian
sudo apt install scrcpy

# Fedora
sudo dnf install scrcpy

# Arch
sudo pacman -S scrcpy
```

### 7. Ejecutar
```bash
python main.py
```

## macOS

### 1. Instalar Homebrew (si no lo tienes)
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Instalar Python
```bash
brew install python
```

### 3. Instalar dependencias
```bash
brew install opencv
```

### 4. Clonar proyecto
```bash
git clone https://github.com/tu-usuario/pool-aim-assistant.git
cd pool-aim-assistant
```

### 5. Crear entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

### 6. Instalar dependencias Python
```bash
pip install -r requirements.txt
```

### 7. Instalar scrcpy
```bash
brew install scrcpy
```

### 8. Ejecutar
```bash
python main.py
```

## Verificar Instalación

Ejecuta este script de prueba:

```python
# test_install.py
import sys
print(f"Python version: {sys.version}")

try:
    import cv2
    print(f"✓ OpenCV: {cv2.__version__}")
except ImportError:
    print("✗ OpenCV not found")

try:
    import numpy as np
    print(f"✓ NumPy: {np.__version__}")
except ImportError:
    print("✗ NumPy not found")

try:
    import mss
    print("✓ MSS installed")
except ImportError:
    print("✗ MSS not found")

try:
    import yaml
    print("✓ PyYAML installed")
except ImportError:
    print("✗ PyYAML not found")

print("\n✓ Installation complete!")
```

Ejecuta: `python test_install.py`

## Problemas Comunes

### "Module not found"
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### "Permission denied"
```bash
# Linux/Mac
sudo chown -R $USER:$USER .
```

### OpenCV no funciona
```bash
pip uninstall opencv-python
pip install opencv-python-headless
```

¡Listo! Ahora puedes ejecutar el asistente.