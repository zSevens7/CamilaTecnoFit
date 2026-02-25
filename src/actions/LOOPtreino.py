import pyautogui
import time
import pandas as pd
import os
import pyperclip 

pyautogui.PAUSE = 0.8
pyautogui.FAILSAFE = True

# ==========================================
# 🔧 CONFIGURAÇÃO
# ==========================================
MAX_SERIES_EXTRA = 6  # agora suporta até 6 séries

POSICOES_ABAS = [
    (560, 450),
    (560, 600),
    (560, 750),
    (560, 900)
]

COORDENADAS = {
    "criar_exercicio": (820, 370),
    "barra_pesquisa_ex": (180, 415),
    "primeiro_resultado_ex": (180, 675),

    "aba_repeticao": (110, 475),
    "aba_minutos": (220, 475),
    "aba_segundos": (325, 475),

    "abrir_qtd": (650, 500),
    "abrir_peso": (1740, 500),

    "modal_input": (960, 800),
    "modal_confirmar": (960, 880),

    # ==============================
    # 🔥 BOTÕES DE ADICIONAR SÉRIE
    # ==============================
    "adicionar_serie":  (960, 600),
    "adicionar_serie2": (960, 670),
    "adicionar_serie3": (960, 730),
    "adicionar_serie4": (960, 790),
    "adicionar_serie5": (960, 850),
    "adicionar_serie6": (960, 900),

    "salvar_exercicio": (960, 950),

    "salvar_aba": (960, 960),
    "voltar_aba": (960, 950),

    "tres_pontos": (1850, 273),
    "finalizar_planilha": (1850, 350),
    "ativar_planilha": (960, 650),
    
    # Nova coordenada adicionada:
    "botao_verde_ativar_planilha": (960, 850)
}

def _clicar_coordenada(x, y, descricao=""):
    print(f"📍 {descricao}: ({x}, {y})")
    pyautogui.moveTo(x, y, duration=0.6)
    pyautogui.click()
    time.sleep(1)

def _limpar_texto(valor):
    if pd.isna(valor) or str(valor).strip() == "":
        return None
    txt = str(valor).strip()
    if txt.endswith(".0"):
        txt = txt.replace(".0", "")
    return txt

def executar_loop_treino(caminho_excel, qtd_treinos):

    print("\n⚡ INICIANDO AUTOMAÇÃO...\n")

    for treino_index in range(int(qtd_treinos)):
        letra = chr(65 + treino_index)
        nome_aba = f"Treino {letra}"

        try:
            df = pd.read_excel(caminho_excel, sheet_name=nome_aba)
        except:
            print(f"⏭️ Aba {nome_aba} não encontrada.")
            continue

        if treino_index >= 2:
            pyautogui.scroll(-300)
            time.sleep(0.5)

        _clicar_coordenada(*POSICOES_ABAS[treino_index], f"Abrindo {nome_aba}")
        time.sleep(2)

        for _, linha in df.iterrows():

            nome_ex = _limpar_texto(linha.get("Nome do Exercício"))
            tipo_ex = _limpar_texto(linha.get("TIPO"))
            reps = _limpar_texto(linha.get("Repetições"))
            peso = _limpar_texto(linha.get("Peso"))
            series_raw = _limpar_texto(linha.get("Séries"))

            if not nome_ex:
                continue

            try:
                qtd_series = int(series_raw)
            except:
                qtd_series = 1

            tipo_ex = tipo_ex.upper().strip() if tipo_ex else ""

            print(f"\n💪 {nome_ex}")
            print(f"📊 Séries lidas no Excel: {qtd_series}")
            print(f"📌 Tipo detectado: {tipo_ex}")

            pyautogui.scroll(2000)
            time.sleep(0.5)

            _clicar_coordenada(*COORDENADAS["criar_exercicio"], "Criar Exercício")
            time.sleep(2)

            pyautogui.moveTo(*COORDENADAS["barra_pesquisa_ex"], duration=0.8)
            pyautogui.click()
            time.sleep(0.5)

            pyautogui.hotkey("ctrl", "a")
            pyautogui.press("backspace")

            pyperclip.copy(nome_ex)
            pyautogui.hotkey("ctrl", "v")

            pyautogui.press("space")
            pyautogui.press("backspace")

            print("⏳ Aguardando resultados...")
            time.sleep(4)

            _clicar_coordenada(*COORDENADAS["primeiro_resultado_ex"], "Selecionar Primeiro Resultado")
            time.sleep(2)

            # ============================
            # 🔥 REPETIÇÕES / MINUTOS / SEGUNDOS
            # ============================
            if reps:

                if tipo_ex == "MINUTOS":
                    _clicar_coordenada(*COORDENADAS["aba_minutos"], "Aba MINUTOS")

                elif tipo_ex == "SEGUNDOS":
                    _clicar_coordenada(*COORDENADAS["aba_segundos"], "Aba SEGUNDOS")

                else:
                    _clicar_coordenada(*COORDENADAS["aba_repeticao"], "Aba REPETIÇÕES")

                time.sleep(1)
                pyautogui.scroll(-500)
                time.sleep(1)

                _clicar_coordenada(*COORDENADAS["abrir_qtd"], "Abrir QTD")
                _clicar_coordenada(*COORDENADAS["modal_input"], "Input QTD")

                pyautogui.hotkey("ctrl", "a")
                pyautogui.press("backspace")
                pyperclip.copy(reps)
                pyautogui.hotkey("ctrl", "v")

                _clicar_coordenada(*COORDENADAS["modal_confirmar"], "Confirmar QTD")

            if peso:
                _clicar_coordenada(*COORDENADAS["abrir_peso"], "Abrir Peso")
                _clicar_coordenada(*COORDENADAS["modal_input"], "Input Peso")

                pyautogui.hotkey("ctrl", "a")
                pyautogui.press("backspace")
                pyperclip.copy(peso)
                pyautogui.hotkey("ctrl", "v")

                _clicar_coordenada(*COORDENADAS["modal_confirmar"], "Confirmar Peso")

            # ============================
            # 🔥 ADICIONAR SÉRIES (ATÉ 6)
            # ============================
            if qtd_series and qtd_series > 0:

                max_series = min(qtd_series, MAX_SERIES_EXTRA)

                botoes_series = [
                    "adicionar_serie",
                    "adicionar_serie2",
                    "adicionar_serie3",
                    "adicionar_serie4",
                    "adicionar_serie5",
                    "adicionar_serie6"
                ]

                # O loop vai até max_series, então se for 3, ele clica nos índices 0, 1 e 2
                for idx in range(max_series):

                    chave_botao = botoes_series[idx]

                    print(f"➕ Clicando Série {idx+1}")

                    _clicar_coordenada(
                        *COORDENADAS[chave_botao],
                        f"Adicionar Série {idx+1}"
                    )

                    time.sleep(0.8)

            _clicar_coordenada(*COORDENADAS["salvar_exercicio"], "Salvar Exercício")
            time.sleep(2)

        print(f"🏁 Finalizando {nome_aba}")
        pyautogui.scroll(-1000)
        _clicar_coordenada(*COORDENADAS["salvar_aba"], "Salvar Aba")
        _clicar_coordenada(*COORDENADAS["voltar_aba"], "Voltar")
        time.sleep(3)

    print("\n✅ Finalizando Planilha...")
    pyautogui.scroll(2000)
    _clicar_coordenada(*COORDENADAS["tres_pontos"], "3 Pontinhos")
    _clicar_coordenada(*COORDENADAS["finalizar_planilha"], "Finalizar Planilha")
    time.sleep(2)
    _clicar_coordenada(*COORDENADAS["ativar_planilha"], "Ativar Planilha")
    
    # Nova ação de confirmação adicionada:
    time.sleep(1)
    _clicar_coordenada(*COORDENADAS["botao_verde_ativar_planilha"], "Confirmar Botão Verde Ativar Planilha")

    print("\n✅ AUTOMAÇÃO FINALIZADA COM SUCESSO!")
    return True