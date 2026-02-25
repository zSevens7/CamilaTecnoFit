import pyautogui
import time

print("--- 🎯 CALIBRADOR DE MIRA TECNOFIT ---")
print("\nPASSO 1: Coloque o mouse EXATAMENTE no meio da barra de pesquisa (onde o robô digita).")
print("⏳ Esperando 5 segundos...")
time.sleep(5)
x1, y1 = pyautogui.position()
print(f"✅ Ponto A (Barra) gravado: {y1}")

print("\nPASSO 2: Agora, SEM CLICAR, coloque o mouse em cima do PRIMEIRO NOME DA LISTA (Aline).")
print("⏳ Esperando 5 segundos...")
time.sleep(5)
x2, y2 = pyautogui.position()
print(f"✅ Ponto B (Resultado) gravado: {y2}")

distancia = y2 - y1
print(f"\n" + "="*40)
print(f"📏 A DISTÂNCIA QUE VOCÊ PRECISA É: {distancia}")
print(f"="*40)
print(f"👉 Vá no arquivo 'src/actions/procurar_aluno.py' e mude para:")
print(f"    pyautogui.move(0, {distancia})")