import pytesseract
from PIL import ImageGrab
import time
import os

# --- CONFIGURAÇÃO DO TESSERACT ---
# Se o seu Windows não achar o tesseract sozinho, descomente a linha abaixo e aponte o caminho:
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def ler_texto_da_tela(x, y, largura, altura):
    """
    Tira um print de uma região específica (bbox) e usa OCR para ler o texto.
    x, y: Coordenadas do canto superior esquerdo da região.
    largura, altura: Tamanho da área a ser lida.
    """
    try:
        # 1. Tira o print da área (bbox = left, top, right, bottom)
        bbox = (x, y, x + largura, y + altura)
        imagem = ImageGrab.grab(bbox=bbox)
        
        # Opcional: Salvar a imagem para você ver se ele printou o lugar certo (debug)
        if not os.path.exists("logs"): os.makedirs("logs")
        imagem.save("logs/debug_ocr.png")
        
        # 2. Converte imagem para texto
        # lang='por' ajuda a ler acentos
        texto = pytesseract.image_to_string(imagem, lang='por')
        
        return texto.strip()
    
    except Exception as e:
        print(f"❌ Erro no OCR: {e}")
        return ""

def testar_leitura_mouse():
    """
    Função auxiliar para você descobrir as coordenadas X, Y.
    Rode isso, coloque o mouse em cima do nome do aluno e veja o print no terminal.
    """
    import pyautogui
    print("Posicione o mouse no canto superior esquerdo do nome do aluno em 3 segundos...")
    time.sleep(3)
    x, y = pyautogui.position()
    print(f"📍 Coordenadas capturadas: X={x}, Y={y}")
    print("Agora estime a largura e altura (ex: 200x30).")
    return x, y