import sqlite3


def criar_tabela_tarefas(caminho_banco):
    conexao = sqlite3.connect(caminho_banco)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS tarefas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            feita INTEGER DEFAULT 0 CHECK ( feita IN (0, 1))
        )
    """)
    conexao.commit()
    conexao.close()


def adicionar_tarefa(caminho_banco, titulo):
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.execute("INSERT INTO tarefas (titulo) VALUES (?)", (titulo,))
    novo_id = cursor.lastrowid
    conexao.commit()
    conexao.close()
    return novo_id


def listar_tarefas(caminho_banco):
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.execute("SELECT id, titulo, feita FROM tarefas ORDER BY id")
    linhas = cursor.fetchall()
    conexao.close()
    return linhas


def mostrar_tarefas(caminho_banco):
    tarefas = listar_tarefas(caminho_banco)
    if not tarefas:
        print("Não tem tarefas!")
        return

    for id_tarefa, titulo, feita in tarefas:
        if feita:
            marca = "[x]"
        else:
            marca = "[ ]"

        print(f"id: {id_tarefa} titulo: {titulo} concluída: {marca}")


def marcar_feita(caminho_banco, id_tarefa):
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.execute("UPDATE tarefas SET feita = 1 WHERE id = ?", (id_tarefa,))
    linhas = cursor.rowcount
    conexao.commit()
    conexao.close()

    return linhas > 0


def deletar_tarefa(caminho_banco, id_tarefa):
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.execute("DELETE FROM tarefas WHERE id = ?", (id_tarefa,))
    linhas = cursor.rowcount
    conexao.commit()
    conexao.close()

    return linhas > 0
