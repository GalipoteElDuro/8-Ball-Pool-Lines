# 🚀 Quick Start Guide

## Inicio Rápido con scrcpy (5 Minutos)

### 1. Instalar scrcpy

**Windows:**
```bash
scoop install scrcpy
# O desde: https://github.com/Genymobile/scrcpy/releases
```

**Linux:**
```bash
sudo apt install scrcpy
```

**Mac:**
```bash
brew install scrcpy
```

### 2. Preparar Celular

1. Ve a **Ajustes** → **Acerca del teléfono**
2. Toca **Número de compilación** 7 veces
3. Ve a **Opciones de desarrollador**
4. Activa **Depuración USB**
5. Conecta tu celular por USB
6. Acepta "Permitir depuración USB"

### 3. Verificar Conexión

```bash
adb devices
```

Deberías ver tu dispositivo listado.

### 4. Instalar Pool Assistant

```bash
# Clonar repositorio
git clone https://github.com/tu-usuario/pool-aim-assistant.git
cd pool-aim-assistant

# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate
# O activar (Linux/Mac)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 5. Configurar

El archivo `config.yaml` ya viene configurado para scrcpy:

```yaml
capture:
  method: "scrcpy"  # ✓ Ya configurado
  window_title: "scrcpy"
```

### 6. Ejecutar

```bash
python main.py
```

El programa:
1. ✓ Detectará tu dispositivo
2. ✓ Iniciará scrcpy automáticamente
3. ✓ Abrirá ventana con tu celular
4. ✓ Calibrará la mesa automáticamente

### 7. Usar

1. Abre **8 Ball Pool** en tu celular (visible en scrcpy)
2. Las líneas de guía aparecerán automáticamente
3. Presiona **ESC** para salir

---

## Alternativas Rápidas

### Con Emulador

Si prefieres usar emulador (LDPlayer, BlueStacks):

1. Instala el emulador
2. Cambia en `config.yaml`:
```yaml
capture:
  method: "emulator"
  window_title: "LDPlayer"  # O "BlueStacks"
```
3. Ejecuta: `python main.py`

### Con ADB Directo

Para captura directa sin ventana:

```yaml
capture:
  method: "adb"
```

**Nota:** ADB directo es más lento (~10 FPS vs 30 FPS con scrcpy)

---

## Solución Rápida de Problemas

### ❌ "scrcpy not found"
```bash
# Windows
scoop install scrcpy

# Linux
sudo apt install scrcpy

# Mac
brew install scrcpy
```

### ❌ "adb: command not found"
```bash
# Windows
scoop install adb

# Linux
sudo apt install android-tools-adb

# Mac
brew install android-platform-tools
```

### ❌ "No devices connected"
1. Verifica que USB esté conectado
2. Habilita "Depuración USB" en el celular
3. Ejecuta: `adb devices`

### ❌ "Table not detected"

Ajusta HSV en `config.yaml`:
```yaml
detection:
  table:
    hsv_lower: [180, 80, 80]
    hsv_upper: [220, 255, 255]
```

### ❌ Performance lento
```bash
# Inicia scrcpy manualmente con menos calidad
scrcpy --max-size 720 --max-fps 15
# Luego ejecuta: python main.py
```

---

## Script de Inicio Automático

Crea `start.bat` (Windows) o `start.sh` (Linux/Mac):

**Windows:**
```batch
@echo off
echo 🎱 Starting Pool Assistant...
echo.
scrcpy --max-size 1080 --max-fps 30 --window-borderless --turn-screen-off &
timeout /t 3
python main.py
taskkill /IM scrcpy.exe /F
```

**Linux/Mac:**
```bash
#!/bin/bash
echo "🎱 Starting Pool Assistant..."
scrcpy --max-size 1080 --max-fps 30 --window-borderless --turn-screen-off &
sleep 3
python main.py
pkill scrcpy
```

Ejecuta: `./start.sh` (Linux/Mac) o `start.bat` (Windows)

---

## Consejos Rápidos

💡 **Mejor detección**: Usa el juego en pantalla completa  
💡 **Ahorra batería**: scrcpy apaga automáticamente la pantalla del celular  
💡 **WiFi**: Puedes usar scrcpy inalámbrico (ver SCRCPY_GUIDE.md)  
💡 **Múltiples dispositivos**: Especifica device_id en config.yaml  

---

## Siguientes Pasos

- 📖 Lee [SCRCPY_GUIDE.md](SCRCPY_GUIDE.md) para opciones avanzadas
- ⚙️ Lee [CALIBRATION_GUIDE.md](CALIBRATION_GUIDE.md) para ajustes finos
- 📚 Lee [README.md](README.md) para documentación completa

¡Disfruta! 🎱