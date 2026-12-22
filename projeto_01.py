"""Projeto #01 - Chroma Key com OpenCV (reconstrucao dos trechos 1 e 2).

Uso:
    python chroma_key.py -i webcam.mp4 -b praia.mp4

Juncao confirmada no trecho 3: cv2.addWeighted com pesos 1 e 1.
"""
import argparse

import cv2
import numpy as np

parser = argparse.ArgumentParser(description="Chroma key: troca o fundo verde pelo cenario.")
parser.add_argument("-i", "--input", required=True, help="video com fundo verde")
parser.add_argument("-b", "--background", required=True, help="video do cenario de fundo")
args = parser.parse_args()

cap_webcam = cv2.VideoCapture(args.input)       # simula a webcam (arquivo)
cap_praia = cv2.VideoCapture(args.background)   # cenario

# Faixa do verde (BGR), ajustada por tentativa e erro a partir dos cliques
lower_green = np.array([0, 100, 0])
upper_green = np.array([100, 255, 100])

while True:
    ret_webcam, frame = cap_webcam.read()
    ret_praia, praia = cap_praia.read()
    if not ret_webcam or not ret_praia:
        break  # um dos videos acabou

    praia = cv2.resize(praia, (frame.shape[1], frame.shape[0]))

    # Mascara: branco = fundo verde, preto = pessoa
    mask = cv2.inRange(frame, lower_green, upper_green)
    mask_inv = cv2.bitwise_not(mask)  # branco = pessoa

    # Recortes: praia onde era verde + pessoa onde nao era
    parte_praia = cv2.bitwise_and(praia, praia, mask=mask)
    parte_pessoa = cv2.bitwise_and(frame, frame, mask=mask_inv)
    resultado = cv2.addWeighted(parte_praia, 1, parte_pessoa, 1, 0)

    cv2.imshow("Chroma Key", resultado)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap_webcam.release()
cap_praia.release()
cv2.destroyAllWindows()
