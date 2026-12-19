import customtkinter as ctk
import sqlite3
from tkinter import ttk
from index import cadastrar_aluno as salvar_aluno
from index import (
    listar_alunos,
    consultar_aluno as buscar_aluno,
    sugerir_nomes_alunos,
)

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.geometry("500x400")
app.title("sistema da academia")

def limpar_tela():

    for widget in app.winfo_children(): 
        widget.destroy()


def abrir_modo_administrador():
    janela = ctk.CTkToplevel(app)
    janela.title("Modo administrador")
    janela.geometry("220x100")
    janela.resizable(False, False)
    janela.transient(app)

    ctk.CTkLabel(
        janela,
        text="Em desenvolvimento",
        text_color="#3B8ED0"
    ).pack(expand=True)


def adicionar_botao_administrador():
    ctk.CTkButton(
        app,
        text="Administrador",
        command=abrir_modo_administrador
    ).place(relx=0.98, rely=0.98, anchor="se")


def menu():
    #menu label
    ctk.CTkLabel(app, text="Bem-vindo ao sistema da academia!", font=("Arial", 16)).pack(pady=20)
    #menu buttons
    ctk.CTkButton(app, text="Cadastrar Aluno", command=lambda: cadastrar_aluno()).pack(pady=10)

    ctk.CTkButton(app, text="Lista de Alunos", command=lambda: lista_alunos()).pack(pady=10)

    ctk.CTkButton(app, text="Consultar Aluno", command=lambda: consultar_aluno()).pack(pady=10)

    ctk.CTkButton(app, text="Sair", command=app.quit).pack(pady=10)
    adicionar_botao_administrador()


def cadastrar_aluno():
    limpar_tela()

    # cadastrar aluno label
    ctk.CTkLabel(app, text="Cadastrar Aluno", font=("Arial", 16)).pack(pady=20)

    # cadastrar aluno inputs
    campo_nome = ctk.CTkEntry(app, placeholder_text="Nome")
    campo_nome.pack(pady=10)
    campo_nome.bind("<Return>", lambda event: campo_telefone.focus())

    campo_telefone = ctk.CTkEntry(app, placeholder_text="Telefone (opcional)")
    campo_telefone.pack(pady=10)
    campo_telefone.bind("<Return>", lambda event: campo_idade.focus())

    campo_idade = ctk.CTkEntry(app, placeholder_text="Idade")
    campo_idade.pack(pady=10)
    campo_idade.bind("<Return>", lambda event: campo_peso.focus())

    campo_peso = ctk.CTkEntry(app, placeholder_text="Peso")
    campo_peso.pack(pady=10)
    campo_peso.bind("<Return>", lambda event: campo_altura.focus())

    campo_altura = ctk.CTkEntry(app, placeholder_text="Altura em cm")
    campo_altura.pack(pady=10)
    campo_altura.bind("<Return>", lambda event: enviar_cadastro())

    # função para enviar os dados
    def enviar_cadastro():
        try:
            nome = campo_nome.get().strip()
            try:
                idade = int(campo_idade.get().strip())
            except ValueError:
                raise ValueError("Informe uma idade valida.")

            try:
                peso = float(campo_peso.get().strip().replace(",", "."))
            except ValueError:
                raise ValueError("Informe um peso valido.")

            try:
                altura_cm = float(campo_altura.get().strip().replace(",", "."))
            except ValueError:
                raise ValueError("Informe uma altura valida.")

            altura = altura_cm / 100

            telefone = campo_telefone.get().strip() or None
            salvar_aluno(nome, idade, peso, altura, telefone)

            mensagem_status.configure(
                text="Aluno cadastrado com sucesso!",
                text_color=("green", "lightgreen")
            )
            campo_nome.delete(0, "end")
            campo_telefone.delete(0, "end")
            campo_idade.delete(0, "end")
            campo_peso.delete(0, "end")
            campo_altura.delete(0, "end")
            campo_nome.focus()
        except ValueError as erro:
            mensagem_status.configure(
                text=str(erro),
                text_color=("red", "lightcoral")
            )
        except sqlite3.Error:
            mensagem_status.configure(
                text="Não foi possível salvar o aluno no banco de dados.",
                text_color=("red", "lightcoral")
            )

    # cadastrar aluno button
    ctk.CTkButton(app, text="Cadastrar", command=enviar_cadastro).pack(pady=10)

    mensagem_status = ctk.CTkLabel(app, text="")
    mensagem_status.pack(pady=10)

    ctk.CTkButton(app, text="Voltar", command=lambda: limpar_tela() or menu()).pack(pady=10)
    adicionar_botao_administrador()



def lista_alunos():
    limpar_tela()

    # Título
    ctk.CTkLabel(
        app,
        text="Lista de Alunos",
        font=("Arial", 20, "bold")
    ).pack(pady=15)

    # Buscar alunos no banco
    alunos = listar_alunos()

    # Quantidade de alunos
    ctk.CTkLabel(
        app,
        text=f"Total de alunos: {len(alunos)}"
    ).pack(pady=5)

    # Criar área da tabela
    frame_tabela = ctk.CTkFrame(app)
    frame_tabela.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=10
    )

    # Criar tabela
    colunas = ("id", "nome", "telefone", "idade", "peso", "altura", "imc")

    tabela = ttk.Treeview(
        frame_tabela,
        columns=colunas,
        show="headings"
    )

    # Cabeçalhos
    tabela.heading("id", text="ID")
    tabela.heading("nome", text="Nome")
    tabela.heading("telefone", text="Telefone")
    tabela.heading("idade", text="Idade")
    tabela.heading("peso", text="Peso")
    tabela.heading("altura", text="Altura")
    tabela.heading("imc", text="IMC")

    # Largura das colunas
    tabela.column("id", width=40, anchor="center")
    tabela.column("nome", width=110)
    tabela.column("telefone", width=100)
    tabela.column("idade", width=50, anchor="center")
    tabela.column("peso", width=55, anchor="center")
    tabela.column("altura", width=55, anchor="center")
    tabela.column("imc", width=85, anchor="center")

    # Barra de rolagem
    scrollbar = ttk.Scrollbar(
        frame_tabela,
        orient="vertical",
        command=tabela.yview
    )
    scrollbar_horizontal = ttk.Scrollbar(
        frame_tabela,
        orient="horizontal",
        command=tabela.xview
    )

    tabela.configure(
        yscrollcommand=scrollbar.set,
        xscrollcommand=scrollbar_horizontal.set
    )

    scrollbar.pack(side="right", fill="y")
    scrollbar_horizontal.pack(side="bottom", fill="x")
    tabela.pack(fill="both", expand=True)

    # Inserir alunos na tabela
    for aluno in alunos:
        tabela.insert("", "end", values=aluno)

    # Botão voltar
    ctk.CTkButton(
        app,
        text="Voltar",
        command=lambda: limpar_tela() or menu()
    ).pack(pady=10)
    adicionar_botao_administrador()


def consultar_aluno():
    limpar_tela()

    # consultar aluno label
    ctk.CTkLabel(app, text="Consultar Aluno", font=("Arial", 16)).pack(pady=20)

    # consultar aluno inputs
    campo_nome = ctk.CTkEntry(app, placeholder_text="Nome")
    campo_nome.pack(pady=10)

    sugestoes = ctk.CTkFrame(app)

    # área dos resultados
    resultados = ctk.CTkFrame(app)
    resultados.pack(pady=10, fill="both", expand=True)

    def pesquisar(nome_exato=False):
        sugestoes.pack_forget()
        for widget in sugestoes.winfo_children():
            widget.destroy()
        for widget in resultados.winfo_children():
            widget.destroy()

        nome = campo_nome.get().strip()

        alunos = buscar_aluno(nome, exato=nome_exato)

        if not alunos:
            ctk.CTkLabel(
                resultados,
                text="Nenhum aluno encontrado."
            ).pack(pady=10)
            return

        for aluno in alunos:

            id, nome, telefone, idade, peso, altura, imc = aluno

            ctk.CTkLabel(
                resultados,
                text=f"ID: {id} | {nome} | {idade} anos\n"
                     f"Telefone: {telefone or 'Não informado'}\n"
                     f"Peso: {peso} kg | Altura: {altura} m | IMC: {imc}"
            ).pack(pady=5)

    def atualizar_sugestoes(event):
        for widget in resultados.winfo_children():
            widget.destroy()
        for widget in sugestoes.winfo_children():
            widget.destroy()

        nome = event.widget.get().strip()
        nomes = sugerir_nomes_alunos(nome)
        if not nomes:
            sugestoes.pack_forget()
            return

        if not sugestoes.winfo_manager():
            sugestoes.pack(
                fill="x",
                padx=10,
                pady=(0, 5),
                before=resultados
            )

        for nome_sugerido in nomes:
            ctk.CTkButton(
                sugestoes,
                text=nome_sugerido,
                anchor="w",
                command=lambda nome=nome_sugerido: selecionar_sugestao(nome)
            ).pack(fill="x", padx=5, pady=2)

    def selecionar_sugestao(nome):
        campo_nome.delete(0, "end")
        campo_nome.insert(0, nome)
        pesquisar(nome_exato=True)

    campo_nome.bind("<KeyRelease>", atualizar_sugestoes)

    # consultar aluno button
    ctk.CTkButton(app, text="Consultar", command=pesquisar).pack(pady=10)

    ctk.CTkButton(app, text="Voltar", command=lambda: limpar_tela() or menu()).pack(pady=10)
    adicionar_botao_administrador()

menu()

app.mainloop()