# Importa a biblioteca tkinter para criar a interface gráfica
import tkinter as tk
from tkinter import messagebox

# --- Funções e Lógica do Sistema ---

def show_main_window(login_window):
    login_window.destroy()  # Fecha (destrói) a janela de login

    # Cria a janela principal
    main_app = tk.Tk()
    main_app.title("Sistema de Controle da Biblioteca")
    main_app.geometry("600x400") # Define o tamanho da janela
    main_app.configure(bg="#ECECEC") # Define uma cor de fundo

    # --- Componentes da Tela Principal ---
    
    header_frame = tk.Frame(main_app, bg="#D0D0D0", height=60)
    header_frame.pack(fill="x", side="top") # Ocupa toda a largura no topo
    header_frame.pack_propagate(False) # Impede que o frame mude de tamanho

    welcome_label = tk.Label(
        header_frame,
        text="Bem-vindo(a) ao Sistema!",
        font=("Arial", 16),
        bg="#D0D0D0"
    )
    welcome_label.pack(side="left", padx=20, pady=10)

    # Botão de Logout
    logout_button = tk.Button(
        header_frame,
        text="Logout",
        font=("Arial", 11, "bold"),
        bg="#E74C3C", # Vermelho
        fg="white",   # Texto branco
        command=lambda: do_logout(main_app) # Ação ao clicar
    )
    logout_button.pack(side="right", padx=20, pady=10)
    
    # Rótulo no corpo da janela
    body_label = tk.Label(
        main_app,
        text="Selecione uma opção para começar.",
        font=("Arial", 14),
        bg="#ECECEC"
    )
    body_label.pack(pady=50)

    # Inicia o loop da janela para que ela fique visível e interativa
    main_app.mainloop()

def do_logout(main_window):
    
    "Função para fazer logout: fecha a janela principal e reabre a de login."
    main_window.destroy()
    show_login_window()

def handle_login(username_entry, password_entry, login_window):

    "Verifica as credenciais de login."
    username = username_entry.get()
    password = password_entry.get()

    # Lógica de login funcional
    if username == "admin" and password == "1234":
        messagebox.showinfo("Login bem-sucedido", "Login realizado com sucesso!")
        # Se o login estiver correto, abre a tela principal
        show_main_window(login_window)
    else:
        # Se estiver errado, mostra uma mensagem de erro
        messagebox.showerror("Erro de Login", "Usuário ou senha inválidos.")

def show_login_window():
    """
    Cria e exibe a janela de login inicial.
    """
    # Cria a janela de login
    login_app = tk.Tk()
    login_app.title("Login - Biblioteca")
    login_app.geometry("400x300")

    # Frame principal para organizar os componentes
    main_frame = tk.Frame(login_app, padx=20, pady=20)
    main_frame.pack(expand=True)
    
    # --- Componentes da Tela de Login ---
    
    tk.Label(main_frame, text="Acesso ao Sistema", font=("Arial", 18, "bold")).pack(pady=(0, 20))

    tk.Label(main_frame, text="Usuário:", font=("Arial", 12)).pack(anchor="w")
    username_entry = tk.Entry(main_frame, font=("Arial", 12), width=30)
    username_entry.pack(pady=(0, 10))

    tk.Label(main_frame, text="Senha:", font=("Arial", 12)).pack(anchor="w")
    password_entry = tk.Entry(main_frame, show="*", font=("Arial", 12), width=30)
    password_entry.pack(pady=(0, 20))

    # Botão para entrar
    login_button = tk.Button(
        main_frame,
        text="Entrar",
        font=("Arial", 12, "bold"),
        bg="#28A745",
        fg="white",
        command=lambda: handle_login(username_entry, password_entry, login_app)
    )
    login_button.pack(fill="x", ipady=5)

    # Inicia o loop da janela
    login_app.mainloop()

# --- Ponto de Entrada do Programa ---
# A execução do script começa aqui
if __name__ == "__main__":
    show_login_window() # Chama a função que cria a tela de login