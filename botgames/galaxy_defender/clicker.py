# test_clicker.py
import pyautogui
import time
import random
import re
from datetime import datetime

# Configurações -------------------------------------------------------------
COORD_FILE = "coordenadas.txt"   # arquivo de entrada (seu)
LOG_FILE = "click_log.txt"       # onde salvamos o que foi clicado
MIN_DELAY = 0.8                  # menor espera entre cliques (s)
MAX_DELAY = 2.5                  # maior espera entre cliques (s)
JITTER_PIXELS = 5                # deslocamento aleatório +/- px para cada clique
INFINITE = True                  # True -> roda até Ctrl+C ou fail-safe; False -> roda 'CLICK_COUNT' vezes
CLICK_COUNT = 100                # usado se INFINITE == False
RANDOM_ORDER = True              # True -> picks randomly from the list; False -> sequencial
BUTTON = "left"                  # 'left', 'right' ou 'middle'
CLICKS_PER_POS = 1               # número de cliques por posição (single/double)
MOVE_DURATION = 0.12             # tempo de movimento do mouse para a posição (segundos)
DRY_RUN = False                  # True -> não executa cliques, só simula e registra
# --------------------------------------------------------------------------

pyautogui.FAILSAFE = True  # move o mouse para canto superior esquerdo para abortar

pos_list = []

def parse_coords_line(line):
    """
    Aceita formatos como:
      X: 241 | Y: 404
      [2025-10-26 13:51:37] X: 241 | Y: 404
    Retorna (x:int, y:int) ou None se não houver.
    """
    m_x = re.search(r"X:\s*([+-]?\d+)", line)
    m_y = re.search(r"Y:\s*([+-]?\d+)", line)
    if m_x and m_y:
        try:
            x = int(m_x.group(1))
            y = int(m_y.group(1))
            return x, y
        except ValueError:
            return None
    return None

def load_coords(path):
    coords = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for ln in f:
                parsed = parse_coords_line(ln)
                if parsed:
                    coords.append(parsed)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {path}")
    return coords

def in_screen(x, y):
    w, h = pyautogui.size()
    return 0 <= x < w and 0 <= y < h

def random_jitter(x, y, jitter=JITTER_PIXELS):
    dx = random.randint(-jitter, jitter)
    dy = random.randint(-jitter, jitter)
    return x + dx, y + dy

def log_click(x, y, info=""):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as lf:
        lf.write(f"[{ts}] X: {x} | Y: {y} | {info}\n")

def perform_click(x, y):
    # Move com duração curta (parece mais natural), depois clica
    if DRY_RUN:
        print(f"[DRY] mover -> ({x}, {y}) | botão={BUTTON}")
        log_click(x, y, info="DRY_RUN")
        return

    pyautogui.moveTo(x, y, duration=MOVE_DURATION + random.uniform(0, 0.08))
    for _ in range(CLICKS_PER_POS):
        pyautogui.click(x, y, button=BUTTON)
        # se clicar várias vezes, pequena pausa
        time.sleep(0.05)

def main():
    global pos_list
    pos_list = load_coords(COORD_FILE)
    if not pos_list:
        print("Nenhuma coordenada válida encontrada. Verifique o arquivo.")
        return

    # filtra posições que estejam dentro da tela atual
    screen_w, screen_h = pyautogui.size()
    pos_list = [(x, y) for (x, y) in pos_list if in_screen(x, y)]
    if not pos_list:
        print("Nenhuma coordenada dentro da área da tela atual.")
        return

    print("Iniciando teste de clique de interface.")
    print("Posições carregadas:", len(pos_list))
    print("Mover mouse para o canto superior esquerdo para abortar instantaneamente.")
    print("Pressione Ctrl+C no terminal para parar também.")
    print("Contagem regressiva de 5 segundos para você focar a janela alvo...")
    for i in range(5, 0, -1):
        print(i, end=" ", flush=True)
        time.sleep(1)
    print("\nGO!\n")

    try:
        clicks_done = 0
        index = 0
        while True:
            # condição de parada quando não infinito
            if not INFINITE and clicks_done >= CLICK_COUNT:
                print("Número de cliques atingido:", clicks_done)
                break

            if RANDOM_ORDER:
                x0, y0 = random.choice(pos_list)
            else:
                x0, y0 = pos_list[index % len(pos_list)]
                index += 1

            x, y = random_jitter(x0, y0)

            # se alguma coordenada estiver fora por causa do jitter, ajusta
            x = max(0, min(x, screen_w - 1))
            y = max(0, min(y, screen_h - 1))

            info = f"orig=({x0},{y0}) jitter=({x-x0},{y-y0})"
            print(f"Clicando em ({x}, {y}) -> {info}")
            perform_click(x, y)
            log_click(x, y, info=info)

            clicks_done += 1
            delay = random.uniform(MIN_DELAY, MAX_DELAY)
            time.sleep(delay)

    except KeyboardInterrupt:
        print("\nEncerrado pelo usuário (Ctrl+C).")
    except pyautogui.FailSafeException:
        print("\nAbortado via FailSafe (mova o mouse para o canto superior esquerdo).")
    finally:
        print("Finalizando. Total de cliques:", clicks_done)

if __name__ == "__main__":
    main()
