import sqlite3
from database import criar_tabela_tarefas, adicionar_tarefa, listar_tarefas

def test_adicionar_tarefa_gera_ids(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    conexao = sqlite3.connect(caminho)
    cursor = conexao.execute("SELECT id, titulo, feita FROM tarefas")
    linhas = cursor.fetchall()
    conexao.close()
    assert linhas[0][0] == 1
    assert linhas[1][0] == 2
    assert linhas[0][1] == "Estudar"
    assert linhas[1][1] == "Jantar"
    assert linhas[0][2] == 0
    assert linhas[1][2] == 0

def test_listar_tarefas(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    tarefas = listar_tarefas(caminho)
    assert len(tarefas) == 2
    assert tarefas[0][1] == "Estudar"
    assert tarefas[1][1] == "Jantar"