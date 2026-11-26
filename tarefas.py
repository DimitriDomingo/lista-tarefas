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
