import sqlite3

conn = sqlite3.connect("banco.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

def criar_usuario(nome, email):
    cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()

def listar_usuarios():
    cursor.execute("SELECT * FROM usuarios")
    for usuario in cursor.fetchall():
        print(usuario)

def atualizar_usuario(id, nome, email):
    cursor.execute("UPDATE usuarios SET nome=?, email=? WHERE id=?", (nome, email, id))
    conn.commit()

def deletar_usuario(id):
    cursor.execute("DELETE FROM usuarios WHERE id=?", (id,))
    conn.commit()

while True:
    print("\n1 - Criar | 2 - Listar | 3 - Atualizar | 4 - Deletar | 5 - Sair")
    op = input("Escolha: ")

    if op == "1":
        nome = input("Nome: ")
        email = input("Email: ")
        criar_usuario(nome, email)

    elif op == "2":
        listar_usuarios()

    elif op == "3":
        id = int(input("ID: "))
        nome = input("Novo nome: ")
        email = input("Novo email: ")
        atualizar_usuario(id, nome, email)

    elif op == "4":
        id = int(input("ID: "))
        deletar_usuario(id)

    elif op == "5":
        break

conn.close()
