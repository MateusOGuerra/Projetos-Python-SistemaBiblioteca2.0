import tkinter as tk
from tkinter import messagebox
import sqlite3


conexao = sqlite3.connect("biblioteca.db")
cursor = conexao.cursor()


def cadastrar_livro():

    nome = entrada_livro.get()

    if nome == "":
        messagebox.showwarning(
            "Aviso",
            "Digite o nome do livro!"
        )
        return

    cursor.execute(
        "INSERT INTO livros(nome, status) VALUES(?, ?)",
        (nome, "Disponível")
    )

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Livro cadastrado!"
    )

    entrada_livro.delete(0, tk.END)


def listar_livros():

    lista.delete(0, tk.END)

    cursor.execute("SELECT * FROM livros")

    livros = cursor.fetchall()

    for livro in livros:

        lista.insert(
            tk.END,
            f"{livro[1]} - {livro[2]}"
        )

def pesquisar_livro():

    nome = entrada_livro.get()

    cursor.execute(
        "SELECT * FROM livros WHERE nome = ?",
        (nome,)
    )

    livro = cursor.fetchone()

    if livro:

        messagebox.showinfo(
            "Pesquisa",
            f"Livro encontrado!\nStatus: {livro[2]}"
        )

    else:

        messagebox.showwarning(
            "Pesquisa",
            "Livro não encontrado."
        )

def remover_livro():

    nome = entrada_livro.get().strip().lower()

    cursor.execute(
        "DELETE FROM livros WHERE Lower(nome) = Lower(?)",
        (nome,)
    )

    conexao.commit()

    if cursor.rowcount > 0:

        messagebox.showinfo(
            "Sucesso",
            "Livro removido!"
        )

        listar_livros()

    else:

        messagebox.showwarning(
            "Erro",
            "Livro não encontrado."
        )

def emprestar_livro():

    nome = entrada_livro.get().strip().lower()

    cursor.execute(
        "SELECT * FROM livros WHERE Lower(nome) = Lower(?)",
        (nome,)
    )

    livro = cursor.fetchone()

    if livro:

        if livro[2] == "Disponível":

            cursor.execute(
                "UPDATE livros SET status = ? WHERE Lower(nome) = Lower(?)",
                ("Emprestado", nome)
            )

            conexao.commit()

            messagebox.showinfo(
                "Sucesso",
                "Livro emprestado!😊"
            )

            listar_livros()

        else:

            messagebox.showwarning(
                "Erro",
                "Livro já está emprestado."
            )

    else:

        messagebox.showwarning(
            "Erro",
            "Livro não encontrado."
        )

def devolver_livro():

    nome = entrada_livro.get().strip().lower()

    cursor.execute(
        "SELECT * FROM livros WHERE Lower(nome) = Lower(?)",
        (nome,)
    )

    livro = cursor.fetchone()

    if livro:

        if livro[2] == "Emprestado":

            cursor.execute(
                "UPDATE livros SET status = ? WHERE Lower(nome) = Lower(?)",
                ("Disponível", nome)
            )

            conexao.commit()

            messagebox.showinfo(
                "Sucesso",
                "Livro devolvido!✅"
            )

            listar_livros()

        else:

            messagebox.showwarning(
                "Erro",
                "Livro já está disponível."
            )

    else:

        messagebox.showwarning(
            "Erro",
            "Livro não encontrado."
        )
janela = tk.Tk()

janela.configure(bg="#f5f5f5")

janela.title("Sistema de Biblioteca📚")

janela.geometry("800x800")


titulo = tk.Label(
    janela,
    text="📚 Sistema de Biblioteca",
    font=("Segoe UI", 22, "bold"),
    bg="#f5f5f5",
    fg="#2c3e50"
)

titulo.pack(pady=10)


entrada_livro = tk.Entry(
    janela,
    width=40,
    font=("Segoe UI", 12)
)

entrada_livro.pack(pady=10)

fonte_botao = ("Segoe UI", 10, "bold")

frame_botoes = tk.Frame(janela)

frame_botoes.pack(pady=10)

botao_cadastrar = tk.Button(
    frame_botoes,
    text="Cadastrar Livro📝",
    command=cadastrar_livro,
    font=fonte_botao,
    width=20,
    height=2
)

botao_cadastrar.grid(
    row=0,
    column=0,
    padx=5,
    pady=5
)

botao_listar = tk.Button(
    frame_botoes,
    text="Listar Livros📋",
    command=listar_livros,
    font=fonte_botao,
    width=20,
    height=2
)

botao_listar.grid(
    row=0, 
    column=1,
    padx=5,
    pady=5
)


lista = tk.Listbox(
    janela,
    width=50,
    height=10,
    font=("Consolas", 11)
)

lista.pack(pady=20)

botao_pesquisar = tk.Button(
    frame_botoes,
    text="Pesquisar Livro🔎",
    command=pesquisar_livro,
    font=fonte_botao,
    width=20
)

botao_pesquisar.grid(row=1, column=0, padx=5, pady=5)


botao_remover = tk.Button(
    frame_botoes,
    text="Remover Livro 🗑️",
    command=remover_livro,
    font=fonte_botao,
    width=20
)

botao_remover.grid(row=1, column=1, padx=5, pady=5)

botao_emprestar = tk.Button(
    frame_botoes,
    text="Emprestar Livro 📚",
    command=emprestar_livro,
    font=fonte_botao,
    width=20
)

botao_emprestar.grid(row=2, column=0, padx=5, pady=5)

botao_devolver = tk.Button(
    frame_botoes,
    text="Devolver Livro 🔁",
    command=devolver_livro,
    font=fonte_botao,
    width=20
)

botao_devolver.grid(row=2, column=1, padx=5, pady=5)

entrada_livro.delete(0, tk.END)

listar_livros()

janela.mainloop()