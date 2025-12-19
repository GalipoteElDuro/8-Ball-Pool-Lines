# 🎱 Pool Aim Assistant

Asistente de puntería para 8 Ball Pool usando Computer Vision y Python.

## 🌟 Características

- ✅ Detección automática de la mesa y bolas
- ✅ Cálculo de trayectorias óptimas con física realista
- ✅ Overlay en tiempo real mostrando líneas de guía
- ✅ Clasificación de bolas (lisas/rayadas)
- ✅ Detección de colisiones y obstrucciones
- ✅ Soporte para emuladores Android y scrcpy
- ✅ Sistema de configuración flexible

## 📋 Requisitos

- Python 3.8 o superior
- Emulador Android (LDPlayer, BlueStacks, NoxPlayer) o scrcpy
- Windows/Linux/Mac

## 🚀 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/pool-aim-assistant.git
cd pool-aim-assistant
```

### 2. Crear entorno virtual (recomendado)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar
Edita `config.yaml` según tu setup:
- Cambia `window_title` al nombre de tu emulador
- Ajusta los valores HSV si el tapete no se detecta bien
- Modifica los parámetros de física según prefieras

## 🎮 Uso

### Opción 1: Con Emulador

1. Inicia tu emulador Android (LDPlayer, BlueStacks, etc)
2. Abre 8 Ball Pool en el emulador
3. Ejecuta el asistente:
```bash
python main.py
```

### Opción 2: Con scrcpy

1. Conecta tu dispositivo Android
2. Inicia scrcpy:
```bash
scrcpy
```
3. Ejecuta el asistente con configuración scrcpy
4. Ajusta `config.yaml` para usar scrcpy

### Opción 3: Con ADB directo

1. Conecta tu dispositivo
2. Habilita depuración USB
3. Configura en `config.yaml`:
```yaml
capture:
  method: "adb"
```

## 🎯 Controles

- **ESC**: Salir del programa
- La ventana mostrará las líneas de guía en tiempo real

## ⚙️ Configuración Avanzada

### Ajustar Detección de Mesa
Si el tapete no se detecta bien:

```yaml
detection:
  table:
    hsv_lower: [190, 100, 100]  # Ajustar estos valores
    hsv_upper: [210, 255, 220]
```

Usa una herramienta de picking HSV para obtener los valores exactos.

### Ajustar Detección de Bolas
Si las bolas no se detectan:

```yaml
detection:
  balls:
    hough_param1: 50  # Aumentar = más restrictivo
    hough_param2: 30  # Aumentar = menos círculos
    min_radius: 15    # Ajustar al tamaño de las bolas
    max_radius: 35
```

### Cambiar Colores del Overlay
```yaml
overlay:
  colors:
    trajectory1: [255, 255, 0, 200]  # [B, G, R, Alpha]
```

## 🛠️ Desarrollo

### Estructura del Proyecto
```
pool-aim-assistant/
├── src/
│   ├── capture/      # Captura de pantalla
│   ├── detection/    # Detección visual
│   ├── physics/      # Motor de física
│   ├── overlay/      # Renderizado
│   ├── utils/        # Utilidades
│   └── core/         # Lógica principal
├── tests/            # Tests unitarios
├── config.yaml       # Configuración
└── main.py          # Punto de entrada
```

### Ejecutar Tests
```bash
python -m pytest tests/
```

### Modo Debug
Activa el modo debug en `config.yaml`:
```yaml
debug:
  save_screenshots: true
  show_detection_windows: true
  log_level: "DEBUG"
```

## 📊 Cómo Funciona

1. **Captura**: Obtiene frames del emulador/scrcpy
2. **Calibración**: Detecta la mesa una vez (área azul)
3. **Detección de Bolas**: Usa Hough Circles para encontrar bolas
4. **Clasificación**: Determina tipo (blanca/lisa/rayada) por color
5. **Física**: Calcula trayectorias usando geometría de colisión
6. **Overlay**: Dibuja las líneas de guía sobre la pantalla

## 🎓 Próximas Mejoras

- [ ] YOLO para detección más precisa
- [ ] OCR para leer números en las bolas
- [ ] Cálculo de bank shots (rebotes)
- [ ] Predicción de spin/efecto
- [ ] Interfaz gráfica mejorada
- [ ] Grabación de partidas
- [ ] Estadísticas de precisión

## ⚠️ Limitaciones

- Requiere que el juego esté visible en pantalla
- Funciona mejor con fondos de tapete azul claros
- No detecta bolas parcialmente ocultas
- No considera efectos complejos (spin avanzado)

## 📝 Troubleshooting

### "Table not detected"
- Verifica que el juego esté completamente visible
- Ajusta los valores HSV en config.yaml
- Prueba capturar un screenshot y verificar los colores

### "No balls detected"
- Asegúrate que las bolas sean visibles
- Ajusta parámetros de Hough Circles
- Verifica que min_radius y max_radius sean correctos

### Performance lento
- Reduce FPS en config: `fps: 15`
- Usa un emulador más ligero
- Cierra otras aplicaciones

## 📜 Licencia

MIT License - Ver LICENSE para más detalles

## 🤝 Contribuciones

Pull requests son bienvenidos. Para cambios grandes, abre un issue primero.

## 👨‍💻 Autor

Tu nombre - [@tu_usuario](https://twitter.com/tu_usuario)

## 🙏 Agradecimientos

- OpenCV por las herramientas de CV
- Comunidad de 8 Ball Pool
- Todos los contribuidores

---

**Nota**: Este proyecto es solo para fines educativos. Úsalo responsablemente.