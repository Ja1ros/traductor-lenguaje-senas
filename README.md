# Traductor de Lenguaje de Senas a Texto

Aplicacion de traduccion de gestos de la mano (lenguaje de senas basico) a texto, usando visión por computadora e Inteligencia Artificial mediante MediaPipe.

## Descripcion

Esta aplicacion permite subir una imagen o tomar una foto de una mano realizando un gesto, detecta los puntos clave (landmarks) de la mano usando el modelo de IA de MediaPipe, y clasifica el gesto en un conjunto basico de senas mediante reglas geometricas sobre la posicion de los dedos.

## Caracteristicas

- Deteccion de manos y puntos clave mediante MediaPipe.
- Clasificacion de gestos basicos (puno cerrado, mano abierta, señal de paz, entre otros).
- Soporte para carga de imagenes o captura por camara.
- Visualizacion de landmarks detectados sobre la imagen.
- Interfaz simple e intuitiva construida con Streamlit.

## Tecnologias utilizadas

- Python
- Streamlit
- MediaPipe
- OpenCV
- NumPy

## Instalacion

1. Clonar el repositorio:
```
git clone https://github.com/Ja1ros/traductor-lenguaje-senas.git
cd traductor-lenguaje-senas
```

2. Instalar dependencias:
```
pip install -r requirements.txt
```

## Uso

Ejecuta la aplicacion con:
```
streamlit run app.py
```

Luego abre tu navegador en `http://localhost:8501`, sube una imagen o toma una foto mostrando un gesto de la mano y observa el resultado de la traduccion.

## Limitaciones

Este prototipo reconoce un conjunto reducido de gestos estaticos mediante reglas geometricas simples y no cubre el alfabeto completo de ningun lenguaje de senas oficial. Puede extenderse entrenando un clasificador con mas datos y gestos.

## Licencia

Este proyecto es de uso libre para fines educativos y de portafolio.
