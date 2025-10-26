import pyautogui
import time
import random
import os
from datetime import datetime

# --- Configurações gerais ---
AREA_TOP_LEFT = (174, 108)   # canto superior esquerdo
AREA_BOTTOM_RIGHT = (445, 699)  # canto inferior direito
CONFIDENCE = 0.8  # ajuste se necessário (0.7–0.9)

# Tempo entre ações
MIN_DELAY = 0.8
MAX_DELAY = 2

# --- Prioridades iniciais (maior número = maior prioridade) ---
prioridades_base = {
    "./botgames/galaxy_defender/img/guardiao.png": 10,
    "./botgames/galaxy_defender/img/gravidade.png": 9,
    "./botgames/galaxy_defender/img/canhao_perfurante.png": 8,
    "./botgames/galaxy_defender/img/aeroexplosao.png": 7,
    "./botgames/galaxy_defender/img/colmeia.png": 7,
    "./botgames/galaxy_defender/img/roda_fogo.png": 7,
    "./botgames/galaxy_defender/img/bobina_tesla.png": 6,
    "./botgames/galaxy_defender/img/drone_disrupcao.png": 6,
    "./botgames/galaxy_defender/img/defesa_aerea.png": 5,
    "./botgames/galaxy_defender/img/raio.png": 4,
    "./botgames/galaxy_defender/img/laser.png": 3,
    "./botgames/galaxy_defender/img/feixe.png": 2
}

# Cópia mutável das prioridades
prioridades = prioridades_base.copy()

# --- Coordenadas extras para o botão "resgatar" ---
coordenadas_resgatar = [
    (235, 362),
    (213, 671),
    (418, 377),
    (284, 519),
    (379, 511)
]

def carregar_coordenadas():
    """Carrega as coordenadas do arquivo config_area.json"""
    global AREA_TOP_LEFT, AREA_BOTTOM_RIGHT
    
    try:
        if os.path.exists("config_area.json"):
            with open("config_area.json", "r", encoding="utf-8") as f:
                config = json.load(f)
            
            AREA_TOP_LEFT = tuple(config["area_top_left"])
            AREA_BOTTOM_RIGHT = tuple(config["area_bottom_right"])
            
            print("✓ Coordenadas carregadas de 'config_area.json'")
            print(f"  Superior esquerdo: {AREA_TOP_LEFT}")
            print(f"  Inferior direito:  {AREA_BOTTOM_RIGHT}")
            print(f"  Área: {config['largura']}x{config['altura']}px")
            print(f"  Configurado em: {config['data_configuracao']}")
            return True
        else:
            print("⚠️  Arquivo 'config_area.json' não encontrado!")
            print("   Execute 'descobrir_coordenadas.py' primeiro")
            print("   Usando coordenadas padrão...\n")
            return False
    except Exception as e:
        print(f"⚠️  Erro ao carregar coordenadas: {e}")
        print("   Usando coordenadas padrão...\n")
        return False
    
# --- Verificação de imagens ao iniciar ---
def verificar_imagens():
    """Verifica se todas as imagens existem e exibe avisos"""
    imagens_faltando = []
    
    # Verificar botões de ação
    botoes = [
        "./botgames/galaxy_defender/img/bt_batalha.png",
        "./botgames/galaxy_defender/img/bt_toque_para_fechar.png",
        "./botgames/galaxy_defender/img/bt_resgatar.png"
    ]
    
    for img in botoes + list(prioridades.keys()):
        if not os.path.exists(img):
            imagens_faltando.append(img)
    
    if imagens_faltando:
        print("⚠️  AVISO: As seguintes imagens não foram encontradas:")
        for img in imagens_faltando:
            print(f"  - {img}")
        print("\nO bot continuará funcionando, mas não conseguirá detectar essas imagens.\n")
    
    return imagens_faltando

def randomizar_prioridades():
    """Randomiza as prioridades dos upgrades mantendo a base"""
    global prioridades
    
    # Pegar todas as chaves (imagens)
    imagens = list(prioridades_base.keys())
    
    # Criar novos valores de prioridade randomizados (1 a 10)
    novos_valores = list(range(1, len(imagens) + 1))
    random.shuffle(novos_valores)
    
    # Atribuir novos valores
    prioridades = dict(zip(imagens, novos_valores))
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔄 Prioridades randomizadas!")
    
    # Mostrar top 3 prioridades
    top_3 = sorted(prioridades.items(), key=lambda x: x[1], reverse=True)[:3]
    print("   Top 3 prioridades:")
    for img, valor in top_3:
        print(f"   {valor}. {os.path.basename(img)}")

def click_randomized(region):
    """Clica em uma posição aleatória dentro da região encontrada"""
    try:
        x, y, w, h = region
        rx = random.randint(x, x + w)
        ry = random.randint(y, y + h)
        pyautogui.click(rx, ry)
        time.sleep(random.uniform(MIN_DELAY, MAX_DELAY))
    except Exception as e:
        print(f"[ERRO] Falha ao clicar: {e}")

def procurar_e_clicar(imagem):
    """Procura uma imagem na área e clica se encontrar"""
    try:
        # Verifica se o arquivo existe antes de tentar localizar
        if not os.path.exists(imagem):
            return False
        
        local = pyautogui.locateOnScreen(
            imagem, 
            region=(
                AREA_TOP_LEFT[0],
                AREA_TOP_LEFT[1],
                AREA_BOTTOM_RIGHT[0] - AREA_TOP_LEFT[0],
                AREA_BOTTOM_RIGHT[1] - AREA_TOP_LEFT[1]
            ),
            confidence=CONFIDENCE
        )
        
        if local:
            click_randomized(local)
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Clique em {os.path.basename(imagem)}")
            return True
        return False
    
    except pyautogui.ImageNotFoundException:
        # Imagem não encontrada na tela (comportamento normal)
        return False
    except FileNotFoundError:
        # Arquivo de imagem não existe
        print(f"[ERRO] Arquivo não encontrado: {imagem}")
        return False
    except Exception as e:
        # Qualquer outro erro
        print(f"[ERRO] Erro ao procurar {os.path.basename(imagem)}: {e}")
        return False

def loop_bot():
    print("=" * 50)
    print("BOT GALAXY DEFENDER INICIADO")
    print("=" * 50)
    
    # carregar_coordenadas()

    # Verificar imagens antes de iniciar
    imagens_faltando = verificar_imagens()
    
    print(f"[{datetime.now().strftime('%H:%M:%S')}] Bot em execução...")
    print("Pressione Ctrl+C para parar.\n")
    
    try:
        iteracao = 0
        batalhas_iniciadas = 0
        while True:
            iteracao += 1
            
            # --- Botões de ação imediata ---
            if procurar_e_clicar("./botgames/galaxy_defender/img/bt_batalha.png"):
                batalhas_iniciadas += 1
                print(f'Batalhas iniciadas = {batalhas_iniciadas}')
                randomizar_prioridades()
                continue
            
            if procurar_e_clicar("./botgames/galaxy_defender/img/bt_toque_para_fechar.png"):
                continue

            if procurar_e_clicar("./botgames/galaxy_defender/img/bt_voltar.png"):
                continue
            
            if procurar_e_clicar("./botgames/galaxy_defender/img/bt_toque_para_visualizar.png"):
                # clicar antes em uma das coordenadas extras
                try:
                    x, y = random.choice(coordenadas_resgatar)
                    pyautogui.click(x, y)
                    time.sleep(random.uniform(MIN_DELAY, MAX_DELAY))
                    procurar_e_clicar("./botgames/galaxy_defender/img/bt_resgatar.png")
                except Exception as e:
                    print(f"[ERRO] Falha ao resgatar: {e}")
                continue
            
            # --- Upgrades: clica conforme prioridade ---
            for imagem in sorted(prioridades, key=prioridades.get, reverse=True):
                if procurar_e_clicar(imagem):
                    break  # clica em um por vez

            # Log periódico para mostrar que o bot está ativo
            if iteracao % 100 == 0:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Bot ativo - {iteracao} iterações")

            time.sleep(random.uniform(MIN_DELAY, MAX_DELAY))

    except KeyboardInterrupt:
        print("\n" + "=" * 50)
        print("BOT FINALIZADO PELO USUÁRIO")
        print("=" * 50)
    except Exception as e:
        print(f"\n[ERRO CRÍTICO] O bot encontrou um erro inesperado: {e}")
        print("Encerrando...")

if __name__ == "__main__":
    loop_bot()