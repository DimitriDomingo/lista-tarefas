from tarefas import adicionar_tarefa, listar_tarefas

def test_adicionar_tarefa():
    tarefas = []
    adicionar_tarefa(tarefas, "Estudar")
    assert len(tarefas) == 1
    assert tarefas[0]["titulo"] == "Estudar"
    assert tarefas[0]["feita"] == False
    assert tarefas[0]["id"] == 1
