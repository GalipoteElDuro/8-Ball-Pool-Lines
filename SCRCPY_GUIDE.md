# 📱 Guía Completa de scrcpy

## ¿Qué es scrcpy?

**scrcpy** (screen copy) es una herramienta que permite mostrar y controlar dispositivos Android desde tu PC vía USB o WiFi. Es PERFECTO para este proyecto porque:

✅ **Rápido**: 30-60 FPS sin lag  
✅ **Sin root**: No requiere root  
✅ **Gratis**: 100% open source  
✅ **Multiplataforma**: Windows, Linux, Mac  
✅ **Bajo consumo**: Apaga la pantalla del celular  

---

## 🚀 Instalación de scrcpy

### Windows

**Opción 1: Scoop (Recomendado)**
```powershell
# Instalar Scoop si no lo tienes
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
irm get.scoop.sh | iex

# Instalar scrcpy
scoop install scrcpy
```

**Opción 2: Manual**
1. Descarga desde: https://github.com/Genymobile/scrcpy/releases
2. Extrae el ZIP
3. Agrega la carpeta al PATH

**Opción 3: Chocolatey**
```powershell
choco install scrcpy
```

### Linux

**Ubuntu/Debian:**
```bash
sudo apt install scrcpy
```

**Fedora:**
```bash
sudo dnf install scrcpy
```

**Arch:**
```bash
sudo pacman -S scrcpy
```

### Mac

**Con Homebrew:**
```bash
brew install scrcpy
```

---

## 📱 Configurar tu Dispositivo Android

### 1. Habilitar Depuración USB

1. Ve a **Configuración** → **Acerca del teléfono**
2. Toca **Número de compilación** 7 veces
3. Regresa y ve a **Opciones de desarrollador**
4. Activa **Depuración USB**

### 2. Conectar vía USB

1. Conecta tu celular a la PC con cable USB
2. En el celular, acepta "Permitir depuración USB"
3. Marca "Permitir siempre desde este equipo"

### 3. Verificar conexión

```bash
adb devices
```

Deberías ver algo como:
```
List of devices attached
ABC123456789    device
```

---

## 🎮 Usar scrcpy con Pool Assistant

### Método 1: scrcpy Automático (Recomendado)

El asistente iniciará scrcpy automáticamente:

1. **Configurar** `config.yaml`:
```yaml
capture:
  method: "scrcpy"
  window_title: "scrcpy"
```

2. **Conectar celular** por USB

3. **Ejecutar**:
```bash
python main.py
```

El programa:
- Detectará tu dispositivo
- Iniciará scrcpy automáticamente
- Encontrará la ventana
- Comenzará a capturar

### Método 2: scrcpy Manual

Si prefieres control total:

1. **Iniciar scrcpy manualmente**:
```bash
scrcpy --max-size 1080 --max-fps 30 --window-borderless
```

2. **Configurar** para NO iniciar automáticamente (opcional)

3. **Ejecutar el asistente**:
```bash
python main.py
```

---

## ⚙️ Opciones de scrcpy Recomendadas

### Para Mejor Performance

```bash
scrcpy \
  --max-size 1080 \          # Limitar resolución
  --max-fps 30 \             # Limitar FPS
  --bit-rate 8M \            # Calidad de video
  --window-borderless \      # Sin bordes
  --stay-awake \             # Mantener pantalla activa
  --turn-screen-off          # Apagar pantalla del celular
```

### Para Ahorrar Batería

```bash
scrcpy \
  --max-size 720 \
  --max-fps 15 \
  --bit-rate 2M \
  --turn-screen-off \
  --no-control              # Deshabilitar control táctil
```

### Para Máxima Calidad

```bash
scrcpy \
  --max-size 1920 \
  --max-fps 60 \
  --bit-rate 16M
```

---

## 🔧 Configuración Avanzada

### scrcpy Inalámbrico (WiFi)

**Paso 1: Conectar por USB primero**
```bash
adb tcpip 5555
```

**Paso 2: Obtener IP del celular**
En el celular: **Configuración** → **WiFi** → Ver IP (ej: 192.168.1.100)

**Paso 3: Conectar por WiFi**
```bash
adb connect 192.168.1.100:5555
```

**Paso 4: Desconectar USB y usar scrcpy**
```bash
scrcpy
```

### Múltiples Dispositivos

```bash
# Listar dispositivos
adb devices

# Usar dispositivo específico
scrcpy -s ABC123456789

# En config.yaml
capture:
  device_id: "ABC123456789"
```

### Ventana Personalizada

```bash
# Posición y tamaño fijo
scrcpy --window-x 100 --window-y 100 --window-width 400 --window-height 700

# Siempre encima
scrcpy --always-on-top

# Pantalla completa
scrcpy --fullscreen
```

---

## 🎯 Configuración Óptima para Pool Assistant

Crea un script de inicio:

### Windows: `start_pool_assistant.bat`
```batch
@echo off
echo Starting scrcpy...
start scrcpy --max-size 1080 --max-fps 30 --window-borderless --stay-awake --turn-screen-off

echo Waiting for scrcpy to initialize...
timeout /t 3

echo Starting Pool Assistant...
python main.py

echo Cleaning up...
taskkill /IM scrcpy.exe /F
```

### Linux/Mac: `start_pool_assistant.sh`
```bash
#!/bin/bash
echo "Starting scrcpy..."
scrcpy --max-size 1080 --max-fps 30 --window-borderless --stay-awake --turn-screen-off &

echo "Waiting for scrcpy to initialize..."
sleep 3

echo "Starting Pool Assistant..."
python main.py

echo "Cleaning up..."
pkill scrcpy
```

Hacer ejecutable:
```bash
chmod +x start_pool_assistant.sh
```

---

## 🐛 Troubleshooting

### "adb: command not found"

**Instalar Android SDK Platform Tools:**

- **Windows**: `scoop install adb` o descargar desde [developer.android.com](https://developer.android.com/studio/releases/platform-tools)
- **Linux**: `sudo apt install android-tools-adb`
- **Mac**: `brew install android-platform-tools`

### "No devices connected"

```bash
# Verificar conexión
adb devices

# Reiniciar servidor ADB
adb kill-server
adb start-server

# Verificar drivers (Windows)
# Instalar drivers del fabricante del celular
```

### "Unauthorized device"

1. Revoca autorizaciones en el celular
2. Desconecta y reconecta USB
3. Acepta el diálogo de depuración USB de nuevo

### "scrcpy window not found"

**Solución 1:** Instalar win32gui (Windows)
```bash
pip install pywin32
```

**Solución 2:** Usar coordenadas manuales
```yaml
# En config.yaml (temporal para testing)
# Comenta la detección automática y usa:
capture:
  manual_coordinates:
    left: 100
    top: 100
    width: 400
    height: 700
```

### Performance lento

```bash
# Reducir resolución
scrcpy --max-size 720

# Reducir FPS
scrcpy --max-fps 15

# Reducir bitrate
scrcpy --bit-rate 2M
```

---

## 📊 Comparación: scrcpy vs Emulador vs ADB

| Característica | scrcpy | Emulador | ADB Directo |
|---|---|---|---|
| **Velocidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| **Calidad** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Consume RAM** | Bajo | Alto | Bajo |
| **Requiere** | Celular | Nada | Celular |
| **Latencia** | ~30ms | 0ms | ~200ms |
| **Mejor para** | Uso real | Testing | Debugging |

**Recomendación**: 
- **scrcpy** para jugar en tu celular real
- **Emulador** para testing y desarrollo
- **ADB** solo si los otros fallan

---

## 🎮 Workflow Recomendado

```
1. Conectar celular por USB
   ↓
2. Ejecutar: python main.py
   (scrcpy se inicia automáticamente)
   ↓
3. Abrir 8 Ball Pool en el celular
   ↓
4. Esperar calibración automática
   ↓
5. ¡Jugar con asistencia de puntería!
   ↓
6. Presionar ESC para salir
   (scrcpy se cierra automáticamente)
```

---

## 💡 Tips Pro

1. **Apagar pantalla del celular**: Usa `--turn-screen-off` para ahorrar batería
2. **Sin control**: Usa `--no-control` si solo quieres ver, no tocar
3. **Grabación**: Usa `--record file.mp4` para grabar partidas
4. **Modo espejo**: Conecta a TV/monitor mientras usas el asistente
5. **Hotkeys**: `Ctrl+O` apaga pantalla, `Ctrl+Shift+O` la enciende

---

## 🔗 Enlaces Útiles

- **scrcpy GitHub**: https://github.com/Genymobile/scrcpy
- **Documentación**: https://github.com/Genymobile/scrcpy/blob/master/doc/
- **FAQ**: https://github.com/Genymobile/scrcpy/blob/master/FAQ.md
- **Platform Tools**: https://developer.android.com/studio/releases/platform-tools

---

¡Disfruta jugando con scrcpy! 📱🎱