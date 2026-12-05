import sqlite3
from database import (
    criar_tabela_tarefas,
    adicionar_tarefa,
    listar_tarefas,
    mostrar_tarefas,
    marcar_feita,
    deletar_tarefa,
)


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


def test_mostrar_tarefas_vazio(tmp_path, capsys):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    mostrar_tarefas(caminho)
    saida = capsys.readouterr().out
    assert "Não tem tarefas!" in saida


def test_mostrar_tarefas(tmp_path, capsys):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    mostrar_tarefas(caminho)
    saida = capsys.readouterr().out
    assert "Estudar" in saida
    assert "Jantar" in saida


def test_marcar_feita_existente(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    resultado = marcar_feita(caminho, 1)
    tarefas = listar_tarefas(caminho)
    assert tarefas[0][2] == 1
    assert tarefas[1][2] == 0
    assert resultado == True


def test_marcar_feita_inexistente(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    resultado = marcar_feita(caminho, 3)
    tarefas = listar_tarefas(caminho)
    assert tarefas[0][2] == 0
    assert tarefas[1][2] == 0
    assert resultado == False


def test_deletar_tarefa_existente(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    resultado = deletar_tarefa(caminho, 2)
    tarefas = listar_tarefas(caminho)
    assert len(tarefas) == 1
    assert resultado == True
    assert tarefas[0][1] == "Estudar"


def test_deletar_tarefa_inexistente(tmp_path):
    caminho = tmp_path / "teste.db"
    criar_tabela_tarefas(caminho)
    adicionar_tarefa(caminho, "Estudar")
    adicionar_tarefa(caminho, "Jantar")
    resultado = deletar_tarefa(caminho, 3)
    tarefas = listar_tarefas(caminho)
    assert len(tarefas) == 2
    assert resultado == False
