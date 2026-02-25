import customtkinter as ctk
import pyperclip
import threading
import time
from src.actions.procurar_aluno import buscar_aluno
from src.actions.lancar_treino import iniciar_criacao_planilha 

class PainelControle(ctk.CTk):
    def __init__(self, driver, email, senha):
        super().__init__()
        self.driver = driver 
        self.title("🤖 Robô TecnoFit - Lançador Excel")
        self.geometry("380x600")
        self.attributes("-topmost", True)
        ctk.set_appearance_mode("Dark")
        
        # --- 1. ACESSO ---
        self.frame_login = ctk.CTkFrame(self)
        self.frame_login.pack(pady=10, padx=10, fill="x")
        
        self.btn_copy_email = ctk.CTkButton(self.frame_login, text="Copiar E-mail", height=30,
            command=lambda: self.copiar(email, self.btn_copy_email, "Copiar E-mail"), fg_color="#444")
        self.btn_copy_email.pack(pady=5, padx=10, fill="x")
        
        self.btn_copy_pass = ctk.CTkButton(self.frame_login, text="Copiar Senha", height=30,
            command=lambda: self.copiar(senha, self.btn_copy_pass, "Copiar Senha"), fg_color="#444")
        self.btn_copy_pass.pack(pady=5, padx=10, fill="x")

        # --- 2. EXECUÇÃO ---
        self.frame_exec = ctk.CTkFrame(self)
        self.frame_exec.pack(pady=10, padx=10, fill="both", expand=True)
        
        ctk.CTkLabel(self.frame_exec, text="📄 Lançar Treino (Excel)", font=("Arial", 16, "bold")).pack(pady=10)
        
        # Campo para digitar o nome do aluno (que é o mesmo nome do arquivo Excel)
        ctk.CTkLabel(self.frame_exec, text="Nome do Aluno (Igual ao Excel):", font=("Arial", 12)).pack(anchor="w", padx=15)
        self.entry_aluno = ctk.CTkEntry(self.frame_exec, placeholder_text="Ex: Aline")
        self.entry_aluno.pack(pady=5, padx=15, fill="x")
        
        ctk.CTkLabel(self.frame_exec, text="O robô vai ler 'data/Nome.xlsx'", text_color="gray", font=("Arial", 10)).pack(pady=5)

        self.btn_executar = ctk.CTkButton(self.frame_exec, text="🚀 INICIAR LANÇAMENTO", 
            command=self.iniciar_fluxo_completo, 
            fg_color="#0066FF", height=50, font=("Arial", 14, "bold"))
        self.btn_executar.pack(pady=20, padx=15, fill="x")

        self.lbl_status = ctk.CTkLabel(self, text="Aguardando...", text_color="gray", wraplength=350)
        self.lbl_status.pack(side="bottom", pady=10)

    def copiar(self, texto, botao, original):
        pyperclip.copy(texto)
        botao.configure(text="Copiado! ✅", fg_color="green")
        self.after(2000, lambda: botao.configure(text=original, fg_color="#444"))

    def iniciar_fluxo_completo(self):
        nome_aluno = self.entry_aluno.get()

        if not nome_aluno:
            self.lbl_status.configure(text="❌ Digite o nome do aluno!", text_color="red")
            return

        self.lbl_status.configure(text=f"🔄 Preparando {nome_aluno}...", text_color="orange")
        
        # 👇 MÁGICA AQUI: Minimiza a janela para liberar a tela para o PyAutoGUI
        self.iconify()
        
        threading.Thread(target=self.rodar_tarefa, args=(nome_aluno,)).start()

    def rodar_tarefa(self, aluno):
        # 1. Buscar Aluno no TecnoFit
        self.lbl_status.configure(text=f"🔎 Buscando {aluno}...", text_color="#5DADEC")
        
        # AQUI ELE CHAMA A BUSCA BLINDADA QUE FIZEMOS NO OUTRO ARQUIVO
        if not buscar_aluno(aluno):
            self.lbl_status.configure(text=f"❌ Falha na busca.", text_color="red")
            # 👇 Traz a janela de volta se der erro na busca
            self.deiconify() 
            return

        time.sleep(1.5)

        # 2. Iniciar Processo (Lê Excel -> Preenche Tela Inicial -> Loop de Treinos)
        self.lbl_status.configure(text=f"⚙️ Lançando treinos...", text_color="#5DADEC")
        
        # AQUI ELE CHAMA O PROCESSO DE LANÇAMENTO BLINDADO
        if iniciar_criacao_planilha(self.driver, aluno):
            self.lbl_status.configure(text=f"✅ SUCESSO! {aluno} finalizado.", text_color="#2CC985")
        else:
            self.lbl_status.configure(text="❌ Erro durante o processo.", text_color="red")
            
        # 👇 MÁGICA AQUI: Traz a janela de volta ao normal quando terminar tudo!
        self.deiconify()

def abrir_painel(driver, email, senha):
    app = PainelControle(driver, email, senha)
    app.mainloop()