import pyautogui
import time
import os
import pandas as pd
import pyperclip # <--- Importante para a digitação segura

# IMPORTA O NOVO ARQUIVO DE LOOP
from src.actions.LOOPtreino import executar_loop_treino 

# Configurações FASE 1
pyautogui.PAUSE = 1.0 
pyautogui.FAILSAFE = True

# ==============================================================================
# 🎯 MAPA DE PIXELS (CALIBRADO PARA ACER ASPIRE 5 - ESCALA 125%)
# ==============================================================================
COORD_ADICIONAR = (1820, 840)
COORD_PLANILHA_BRANCO = (940, 750)

# Assumindo X=960 (meio exato da tela de 1920) e Y=400 que você mediu.
COORD_CAMPO_TEXTO = (95, 385) 

# Botão Próximo/Salvar
COORD_BOTAO_PROXIMO = (960, 960)

def _clicar_coordenada(x, y, descricao=""):
    """Função auxiliar para mover e clicar no ponto exato (Modo Cego/Pixel)"""
    print(f"📍 Clicando em {descricao}: ({x}, {y})")
    pyautogui.moveTo(x, y, duration=0.8)
    pyautogui.click()
    time.sleep(1.5) # Pausa para a animação do site

# ==============================================================================
# 🏁 FASE 1: CONFIGURAÇÃO INICIAL (TOTALMENTE POR PIXEL)
# ==============================================================================
def iniciar_criacao_planilha(driver, nome_aluno):
    print(f"🔵 [ROBÔ] Iniciando FASE 1 para: {nome_aluno}")

    caminho_excel = os.path.join("data", f"{nome_aluno}.xlsx")
    if not os.path.exists(caminho_excel):
        print("❌ Arquivo Excel não encontrado.")
        return False

    # Leitura da Configuração
    try:
        df = pd.read_excel(caminho_excel, sheet_name='CONFIG')
        dados = df.iloc[0]
        nome_planilha = str(dados['Nome Planilha'])
        qtd_treinos = str(dados['Quantidade de Treino'])
    except:
        print("❌ Erro ao ler aba CONFIG.")
        return False

    # --- NAVEGAÇÃO INICIAL ---
    _clicar_coordenada(COORD_ADICIONAR[0], COORD_ADICIONAR[1], "Botão Adicionar")
    time.sleep(1)
    
    _clicar_coordenada(COORD_PLANILHA_BRANCO[0], COORD_PLANILHA_BRANCO[1], "Planilha em Branco")
    time.sleep(3) # Espera o formulário abrir

    # --- PREENCHIMENTO DO NOME (Com Ctrl+V) ---
    _clicar_coordenada(COORD_CAMPO_TEXTO[0], COORD_CAMPO_TEXTO[1], "Campo: Nome da Planilha")
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('backspace')
    
    # Vacina de Digitação
    pyperclip.copy(nome_planilha)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)
    
    _clicar_coordenada(COORD_BOTAO_PROXIMO[0], COORD_BOTAO_PROXIMO[1], "Botão Próximo (Nome)")
    time.sleep(2)

    # --- PREENCHIMENTO DA QUANTIDADE (Com Ctrl+V) ---
    _clicar_coordenada(COORD_CAMPO_TEXTO[0], COORD_CAMPO_TEXTO[1], "Campo: Quantidade de Treinos")
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('backspace')
    
    # Vacina de Digitação
    pyperclip.copy(qtd_treinos)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)
    
    _clicar_coordenada(COORD_BOTAO_PROXIMO[0], COORD_BOTAO_PROXIMO[1], "Botão Próximo (Quantidade)")
    
    print("✅ FASE 1 OK. Carregando tela de edição (5s)...")
    time.sleep(5)

    # ---> CHAMA O ARQUIVO DE LOOP (QUE VAMOS AJUSTAR DEPOIS) <---
    return executar_loop_treino(caminho_excel, qtd_treinos)