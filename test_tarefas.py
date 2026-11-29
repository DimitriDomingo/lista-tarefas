from tarefas import adicionar_tarefa, marcar_feita

def test_adicionar_tarefa():
    tarefas = []
    adicionar_tarefa(tarefas, "Estudar")
    assert len(tarefas) == 1
    assert tarefas[0]["titulo"] == "Estudar"
    assert tarefas[0]["feita"] == False
    assert tarefas[0]["id"] == 1

def test_marcar_feita_existente():
    tarefas = []
    adicionar_tarefa(tarefas, "Estudar")
    adicionar_tarefa(tarefas, "Jantar")
    adicionar_tarefa(tarefas, "Dormir")
    resultado = marcar_feita(tarefas, 2)
    assert resultado == True
    assert tarefas[1]["feita"] == True
    assert tarefas[0]["feita"] == False

def test_marcar_feita_inexistente():
    tarefas = []
    adicionar_tarefa(tarefas, "Estudar")
    resultado = marcar_feita(tarefas, 2)
    assert resultado == False