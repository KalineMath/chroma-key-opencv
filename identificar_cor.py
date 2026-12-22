"""Identifica a faixa de cor do fundo verde a partir de cliques.

Uso:
    python identificar_cor.py -i data/webcam.mp4

Clique em vários pontos do fundo verde (cantos, meio, partes claras e
escuras). A cada clique, o terminal mostra a faixa (lower/upper, em BGR)
que cobre os tons clicados. Aperte Q para fechar.
"""
import argparse

import cv2
import numpy as np

parser = argparse.ArgumentParser(description="Identifica a faixa de verde do fundo.")
parser.add_argument("-i", "--input", required=True, help="video com fundo verde")
args = parser.parse_args()

samples = []  # lista das cores clicadas
frame = None  # quadro atual do video


def ao_clicar(event, x, y, flags, param):
    # Só age no clique esquerdo do mouse
    if event == cv2.EVENT_LBUTTONDOWN:
        b = int(frame[y, x, 0])  # azul do pixel
        g = int(frame[y, x, 1])  # verde do pixel
        r = int(frame[y, x, 2])  # vermelho do pixel
        samples.append([b, g, r])
        lower = np.amin(samples, axis=0)  # menores valores de cada canal
        upper = np.amax(samples, axis=0)  # maiores valores de cada canal
        print("Lower bound:", lower)
        print("Upper bound:", upper)
        cv2.putText(frame, f"B={b} G={g} R={r}", (x, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)


cap = cv2.VideoCapture(args.input)
cv2.namedWindow("Clique no fundo verde")
cv2.setMouseCallback("Clique no fundo verde", ao_clicar)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow("Clique no fundo verde", frame)
    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
