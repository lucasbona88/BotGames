import pyautogui
import mouse
import time
import random
import sys
from datetime import datetime

arquivo = "coordenadas.txt"


try:
    while True:
        if mouse.is_pressed("left"):  # Detecta clique com o botão esquerdo
            x, y = pyautogui.position()
            momento = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            linha = f"[{momento}] X: {x} | Y: {y}\n"

            with open(arquivo, "a") as f:
                f.write(linha)

            print(f"📍 Coordenada salva: {linha.strip()}")
            time.sleep(0.3)  # Evita duplicar o clique
except KeyboardInterrupt:
    print("\nEncerrado pelo usuário.")