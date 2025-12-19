# 🎯 Guía de Calibración

Esta guía te ayudará a calibrar perfectamente el asistente para tu setup específico.

## ¿Por Qué Calibrar?

Cada emulador, resolución y configuración de juego puede tener:
- Colores ligeramente diferentes
- Tamaños de bolas variables
- Posiciones de elementos distintas

## Herramientas de Calibración

### 1. HSV Color Picker

Usa este script para obtener valores HSV exactos:

```python
# hsv_picker.py
import cv2
import numpy as np

def nothing(x):
    pass

# Captura una imagen de tu juego
img = cv2.imread('screenshot.png')
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Crear ventana con trackbars
cv2.namedWindow('HSV Picker')
cv2.createTrackbar('H Lower', 'HSV Picker', 0, 179, nothing)
cv2.createTrackbar('H Upper', 'HSV Picker', 179, 179, nothing)
cv2.createTrackbar('S Lower', 'HSV Picker', 0, 255, nothing)
cv2.createTrackbar('S Upper', 'HSV Picker', 255, 255, nothing)
cv2.createTrackbar('V Lower', 'HSV Picker', 0, 255, nothing)
cv2.createTrackbar('V Upper', 'HSV Picker', 255, 255, nothing)

while True:
    # Obtener valores de trackbars
    h_l = cv2.getTrackbarPos('H Lower', 'HSV Picker')
    h_u = cv2.getTrackbarPos('H Upper', 'HSV Picker')
    s_l = cv2.getTrackbarPos('S Lower', 'HSV Picker')
    s_u = cv2.getTrackbarPos('S Upper', 'HSV Picker')
    v_l = cv2.getTrackbarPos('V Lower', 'HSV Picker')
    v_u = cv2.getTrackbarPos('V Upper', 'HSV Picker')
    
    lower = np.array([h_l, s_l, v_l])
    upper = np.array([h_u, s_u, v_u])
    
    mask = cv2.inRange(hsv, lower, upper)
    result = cv2.bitwise_and(img, img, mask=mask)
    
    cv2.imshow('Original', img)
    cv2.imshow('Mask', mask)
    cv2.imshow('Result', result)
    
    key = cv2.waitKey(1)
    if key == 27:  # ESC
        print(f"hsv_lower: [{h_l}, {s_l}, {v_l}]")
        print(f"hsv_upper: [{h_u}, {s_u}, {v_u}]")
        break

cv2.destroyAllWindows()
```

**Uso:**
1. Captura un screenshot del juego
2. Ejecuta el script
3. Ajusta los sliders hasta que solo el tapete esté blanco
4. Copia los valores a `config.yaml`

### 2. Ball Size Calibrator

Para encontrar el tamaño correcto de las bolas:

```python
# ball_size_calibrator.py
import cv2
import numpy as np

img = cv2.imread('screenshot.png')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (9, 9), 2)

# Probar diferentes radios
for min_r in range(10, 25, 5):
    for max_r in range(25, 45, 5):
        test_img = img.copy()
        circles = cv2.HoughCircles(
            blurred, cv2.HOUGH_GRADIENT, 1, 40,
            param1=50, param2=30,
            minRadius=min_r, maxRadius=max_r
        )
        
        if circles is not None:
            circles = np.uint16(np.around(circles))
            for circle in circles[0, :]:
                cv2.circle(test_img, (circle[0], circle[1]), circle[2], (0, 255, 0), 2)
            
            cv2.putText(test_img, f"Min:{min_r} Max:{max_r}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
            cv2.imshow('Test', test_img)
            
            key = cv2.waitKey(0)
            if key == ord('s'):  # Guardar estos valores
                print(f"min_radius: {min_r}")
                print(f"max_radius: {max_r}")
                cv2.destroyAllWindows()
                exit()
            elif key == 27:  # ESC - salir
                cv2.destroyAllWindows()
                exit()
```

## Proceso de Calibración Paso a Paso

### Paso 1: Calibrar Detección de Mesa

1. Captura screenshot del juego
2. Ejecuta `hsv_picker.py`
3. Ajusta hasta que SOLO el tapete azul esté visible
4. Actualiza `config.yaml`:

```yaml
detection:
  table:
    hsv_lower: [TUS_VALORES]
    hsv_upper: [TUS_VALORES]
```

### Paso 2: Calibrar Detección de Bolas

1. Ejecuta `ball_size_calibrator.py`
2. Encuentra valores que detecten TODAS las bolas
3. Verifica que no detecte falsos positivos
4. Actualiza `config.yaml`:

```yaml
detection:
  balls:
    min_radius: TU_VALOR
    max_radius: TU_VALOR
```

### Paso 3: Ajustar Sensibilidad

Ajusta estos parámetros según necesites:

```yaml
detection:
  balls:
    hough_param1: 50   # Mayor = más estricto
    hough_param2: 30   # Mayor = menos círculos
    min_dist: 40       # Distancia mínima entre bolas
```

**Reglas:**
- Si detecta muchos falsos positivos → Aumentar param2
- Si no detecta bolas → Reducir param2
- Si detecta la misma bola varias veces → Aumentar min_dist

### Paso 4: Calibrar Clasificación

```yaml
detection:
  classification:
    white_threshold: 200    # RGB mínimo para bola blanca
    striped_ratio: 0.20     # % de blanco para rayada
```

**Prueba:**
- Si detecta rayadas como lisas → Reducir striped_ratio
- Si detecta lisas como rayadas → Aumentar striped_ratio

### Paso 5: Ajustar Física

```yaml
physics:
  ball_radius: 20  # Debe coincidir con el tamaño visual
```

Para encontrar el radio correcto:
1. Mide visualmente el diámetro de una bola en píxeles
2. Divide por 2
3. Usa ese valor

## Perfiles de Calibración

Guarda diferentes perfiles para diferentes setups:

```yaml
# config.yaml
_profiles:
  ldplayer_1080p:
    detection:
      balls:
        min_radius: 18
        max_radius: 32
  
  bluestacks_720p:
    detection:
      balls:
        min_radius: 12
        max_radius: 24
```

## Modo Debug

Activa debug para ver qué está detectando:

```yaml
debug:
  show_detection_windows: true
  save_screenshots: true
  log_level: "DEBUG"
```

Esto mostrará:
- Ventanas con máscaras de detección
- Círculos detectados
- Logs detallados

## Problemas Comunes

### "Detecta el borde como bola"
- Aumentar `min_radius`
- Aumentar `param2`

### "No detecta bolas pequeñas/lejanas"
- Reducir `min_radius`
- Reducir `param2`

### "Detección inconsistente"
- Mejorar iluminación del juego
- Usar pantalla completa
- Reducir FPS para más tiempo de procesamiento

## Script de Test Completo

```python
# test_calibration.py
from src.core.assistant import PoolAssistant
import cv2

assistant = PoolAssistant()
assistant.initialize()

# Capturar y probar
frame = assistant.capture.capture()

# Mostrar con anotaciones
cv2.imshow("Calibration Test", frame)
cv2.waitKey(0)

# Probar detección de mesa
if assistant.table_detector.calibrate(frame):
    print("✓ Mesa detectada")
    x, y, w, h = assistant.table_detector.table_bounds
    print(f"  Área: {w}x{h} en ({x}, {y})")
else:
    print("✗ No se detectó mesa")

# Probar detección de bolas
target_balls, cue_ball = assistant.ball_detector.detect(
    frame, assistant.table_detector.table_bounds
)
print(f"✓ Bolas detectadas: {len(target_balls)}")
print(f"✓ Bola blanca: {'Sí' if cue_ball else 'No'}")
```

¡Con estos pasos deberías tener una calibración perfecta!