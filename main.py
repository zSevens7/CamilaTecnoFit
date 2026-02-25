import os
import time
from dotenv import load_dotenv
from src.config import iniciar_driver
# Note que mudamos o import para pegar a nova função 'abrir_painel'
# Certifique-se de que no arquivo src/actions/login_action.py a função abrir_painel existe!
from src.actions.login_action import abrir_painel 

# Carregar credenciais
load_dotenv()
EMAIL = os.getenv("TECNOFIT_EMAIL")
SENHA = os.getenv("TECNOFIT_PASSWORD")

def main():
    # 1. Abre o Chrome
    print("🚀 Iniciando navegador...")
    driver = iniciar_driver()

    # --- CORREÇÃO AQUI ---
    print("🌍 Acessando TecnoFit...")
    driver.get("https://personal.tecnofit.com.br/") 
    # ---------------------

    try:
        # 2. Abre o Controle Remoto (E o código fica aqui até você fechar a janela)
        print("🎮 Abrindo Painel de Controle...")
        
        # Dica: Se quiser que ele espere a página carregar antes de mostrar o painel:
        time.sleep(5) 
        
        abrir_painel(driver, EMAIL, SENHA)
        
    except Exception as e:
        print(f"Erro: {e}")
    finally:
        # Só fecha o navegador quando você fechar a janelinha preta
        if driver:
            driver.quit()
        print("👋 Encerrado.")

if __name__ == "__main__":
    main()