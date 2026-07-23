import streamlit as st
import cv2
import numpy as np
import mediapipe as mp
from PIL import Image

st.set_page_config(page_title="Traductor de Lenguaje de Senas", page_icon="\U0001F91F", layout="wide")

st.title("Traductor de Lenguaje de Senas a Texto")
st.write("Detecta gestos de la mano usando visión por computadora e IA (MediaPipe) y los traduce a letras del alfabeto dactilologico basico.")

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils


@st.cache_resource
def cargar_detector():
    return mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=0.6)


detector = cargar_detector()


def clasificar_gesto(landmarks):
    puntos = [(lm.x, lm.y) for lm in landmarks.landmark]

    dedos_extendidos = []
    puntas = [4, 8, 12, 16, 20]
    nudillos = [2, 6, 10, 14, 18]

    for punta, nudillo in zip(puntas, nudillos):
        extendido = puntos[punta][1] < puntos[nudillo][1]
        dedos_extendidos.append(extendido)

    total_extendidos = sum(dedos_extendidos)

    if total_extendidos == 0:
        return "A (puno cerrado)"
    elif total_extendidos == 5:
        return "B (mano abierta)"
    elif dedos_extendidos == [False, True, False, False, False]:
        return "D (indice arriba)"
    elif dedos_extendidos == [False, True, True, False, False]:
        return "V / Paz"
    elif dedos_extendidos == [True, False, False, False, True]:
        return "Y (te quiero / rock)"
    elif dedos_extendidos == [True, True, False, False, False]:
        return "L"
    else:
        return f"Gesto no reconocido ({total_extendidos} dedos extendidos)"


with st.sidebar:
    st.header("Configuracion")
    modo = st.radio("Fuente de entrada", ["Imagen", "Camara (foto)"])
    st.info("Este prototipo reconoce un conjunto basico de gestos usando reglas geometricas sobre los puntos clave de la mano detectados por MediaPipe.")

imagen_entrada = None

if modo == "Imagen":
    archivo = st.file_uploader("Sube una imagen con una mano", type=["jpg", "jpeg", "png"])
    if archivo:
        imagen_entrada = Image.open(archivo).convert("RGB")
else:
    foto = st.camera_input("Toma una foto mostrando un gesto")
    if foto:
        imagen_entrada = Image.open(foto).convert("RGB")

if imagen_entrada is not None:
    imagen_np = np.array(imagen_entrada)
    resultado = detector.process(imagen_np)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Imagen original")
        st.image(imagen_entrada, use_container_width=True)

    if resultado.multi_hand_landmarks:
        imagen_anotada = imagen_np.copy()
        for mano in resultado.multi_hand_landmarks:
            mp_drawing.draw_landmarks(imagen_anotada, mano, mp_hands.HAND_CONNECTIONS)

        with col2:
            st.subheader("Deteccion de mano")
            st.image(imagen_anotada, use_container_width=True)

        gesto = clasificar_gesto(resultado.multi_hand_landmarks[0])
        st.subheader("Resultado de la traduccion")
        st.success(f"Gesto detectado: {gesto}")
    else:
        st.warning("No se detecto ninguna mano en la imagen. Intenta con mejor iluminacion o un encuadre mas claro.")
else:
    st.info("Sube una imagen o toma una foto mostrando un gesto de la mano para comenzar la traduccion.")
