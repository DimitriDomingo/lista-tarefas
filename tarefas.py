def adicionar_tarefa(tarefas, titulo):
    novo_id = len(tarefas) + 1
    tarefa = {"id": novo_id, "titulo": titulo, "feita": False}
    tarefas.append(tarefa)


def listar_tarefas(tarefas):
    if not tarefas:
        print("Sem tarefas cadastradas")
        return

    for tarefa in tarefas:

        if tarefa["feita"] == True:
            marca = "[x]"
        else:
            marca = "[ ]"
        print(
            f"ID: {tarefa["id"]}\nTitulo: {tarefa["titulo"]}\nTarefa concluída: {marca}"
        )

def buscar_tarefa(tarefas, id_tarefa):
    for tarefa in tarefas:
        if tarefa["id"] == id_tarefa:
            return tarefa

    return None

def marcar_feita(tarefas, id_tarefa):
    tarefa = buscar_tarefa(tarefas, id_tarefa)

    if tarefa is None:
        print("Nenhuma tarefa encontrada com este ID")
        return False

    tarefa["feita"] = True

    return True