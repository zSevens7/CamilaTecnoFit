import pyautogui
import time
import os
import pyperclip  # <--- Essencial para o nome entrar certo

# ==============================================================================
# 🎯 MAPA DE PIXELS (CALIBRADO PARA ACER ASPIRE 5 - ESCALA 125%)
# ==============================================================================
# X=965, Y=965 -> Botão de Alunos (Menu Lateral ou Flutuante)
COORD_MENU_ALUNOS = (965, 965)

# X=1800, Y=270 -> Ícone da Lupa (Ao clicar aqui, o campo abre focado)
COORD_LUPA_PESQUISA = (1800, 290)

# X=1540, Y=700 -> Primeiro Resultado da Lista (Abaixo do campo de busca)
# Mantive o X=1540 que você citou antes para o resultado, pois a lista costuma alinhar à esquerda
COORD_PRIMEIRO_RESULTADO = (1540, 700)

# Configurações de segurança
pyautogui.PAUSE = 1.0  # Pausa padrão entre comandos
pyautogui.FAILSAFE = True

def _clicar_coordenada(x, y, descricao=""):
    """Função auxiliar para mover e clicar em um ponto fixo"""
    print(f"📍 Clicando em {descricao}: ({x}, {y})")
    pyautogui.moveTo(x, y, duration=0.8) # Movimento mais natural
    pyautogui.click()
    time.sleep(1.5) # Tempo para a animação do site acontecer

def buscar_aluno(nome_arquivo_csv):
    print("🔵 [MODO PIXEL] Iniciando busca do aluno por coordenadas...")
    
    # Limpa o nome do arquivo (remove .xlsx)
    nome_aluno = os.path.splitext(os.path.basename(nome_arquivo_csv))[0]

    # ====================================================================
    # 1. CLICAR NO ÍCONE DE ALUNOS (MENU)
    # ====================================================================
    _clicar_coordenada(COORD_MENU_ALUNOS[0], COORD_MENU_ALUNOS[1], "Menu Alunos")
    
    # Tempo generoso para a tela mudar no notebook
    print("⏳ Aguardando menu carregar (4s)...")
    time.sleep(4) 

    # ====================================================================
    # 2. CLICAR NA LUPA E DIGITAR
    # ====================================================================
    _clicar_coordenada(COORD_LUPA_PESQUISA[0], COORD_LUPA_PESQUISA[1], "Ícone Lupa")
    
    print(f"⌨️ Digitando: {nome_aluno}")
    
    # Não precisa clicar de novo se o foco já estiver lá, mas por segurança:
    # time.sleep(0.5)
    
    # Limpa o campo (caso tenha sujeira)
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('backspace')

    # Cola o nome (Infalível)
    pyperclip.copy(nome_aluno)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.5)
    
    # O TRUQUE DO FLUTTER: Espaço + Backspace
    # Isso força o site a perceber que alguém digitou
    pyautogui.press('space')
    time.sleep(0.2)
    pyautogui.press('backspace')
    
    pyautogui.press('enter')
    
    print("⏳ Aguardando pesquisa (5s)...")
    time.sleep(5) 

    # ====================================================================
    # 3. CLICAR NO PRIMEIRO RESULTADO
    # ====================================================================
    print(f"👇 Clicando no resultado fixo em: {COORD_PRIMEIRO_RESULTADO}")
    
    pyautogui.moveTo(COORD_PRIMEIRO_RESULTADO[0], COORD_PRIMEIRO_RESULTADO[1], duration=0.8)
    pyautogui.click()
    
    return True