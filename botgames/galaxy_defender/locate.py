import pyautogui
import time
import json
import os

def descobrir_coordenadas():
    """
    Script para descobrir as coordenadas da janela do jogo.
    Salva automaticamente em 'config_area.json'
    """
    print("=" * 60)
    print("DESCOBERTA DE COORDENADAS - GALAXY DEFENDER BOT")
    print("=" * 60)
    print("\nVocê tem 5 segundos para preparar a janela do jogo!\n")
    
    # Countdown
    for i in range(5, 0, -1):
        print(f"Iniciando em {i}...")
        time.sleep(1)
    
    print("\n" + "=" * 60)
    print("PASSO 1: Mova o mouse para o CANTO SUPERIOR ESQUERDO")
    print("         da janela do jogo (borda superior esquerda)")
    print("=" * 60)
    time.sleep(3)
    top_left = pyautogui.position()
    print(f"✓ Canto superior esquerdo capturado: {top_left}")
    
    print("\n" + "=" * 60)
    print("PASSO 2: Mova o mouse para o CANTO INFERIOR DIREITO")
    print("         da janela do jogo (borda inferior direita)")
    print("=" * 60)
    time.sleep(3)
    bottom_right = pyautogui.position()
    print(f"✓ Canto inferior direito capturado: {bottom_right}")
    
    # Calcular dimensões
    largura = bottom_right[0] - top_left[0]
    altura = bottom_right[1] - top_left[1]
    
    print("\n" + "=" * 60)
    print("COORDENADAS CAPTURADAS:")
    print("=" * 60)
    print(f"Canto Superior Esquerdo: {top_left}")
    print(f"Canto Inferior Direito:  {bottom_right}")
    print(f"Largura da área:         {largura}px")
    print(f"Altura da área:          {altura}px")
    print("=" * 60)
    
    # Validação
    if largura <= 0 or altura <= 0:
        print("\n❌ ERRO: Coordenadas inválidas!")
        print("   O canto inferior direito deve estar abaixo e à direita")
        print("   do canto superior esquerdo.")
        return
    
    # Salvar em arquivo JSON
    config = {
        "area_top_left": list(top_left),
        "area_bottom_right": list(bottom_right),
        "largura": largura,
        "altura": altura,
        "data_configuracao": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    
    try:
        with open("config_area.json", "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        print("\n✓ Coordenadas salvas em 'config_area.json'")
        print("  Você pode usar estas coordenadas no bot principal!")
    except Exception as e:
        print(f"\n❌ Erro ao salvar arquivo: {e}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    descobrir_coordenadas()