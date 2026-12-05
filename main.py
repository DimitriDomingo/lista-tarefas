from database import (
    criar_tabela_tarefas,
    adicionar_tarefa,
    mostrar_tarefas,
    marcar_feita,
    deletar_tarefa,
)

CAMINHO_BANCO = "tarefas.db"


def main():
    criar_tabela_tarefas(caminho_banco=CAMINHO_BANCO)

    while True:
        print(
            "=== LISTA DE TAREFAS ===\n1 - Adicionar tarefa\n2 - Ver tarefas\n3 - Marcar como feita\n4 - Apagar tarefa\n0 - Sair"
        )

        try:
            escolha = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números")
            continue

        if escolha == 1:
            titulo = input("Titulo da tarefa: ").strip()
            if not titulo:
                print("Insira um valor válido!")
                continue
            adicionar_tarefa(CAMINHO_BANCO, titulo=titulo)
            print("Tarefa adicionada!")

        elif escolha == 2:
            print("=== LISTA DE TAREFAS ===")
            mostrar_tarefas(CAMINHO_BANCO)

        elif escolha == 3:
            try:
                id_tarefa = int(input("Digite o ID da tarefa: "))
            except ValueError:
                print("Digite apenas números")
                continue
            resultado = marcar_feita(CAMINHO_BANCO, id_tarefa=id_tarefa)
            if resultado:
                print("Tarefa marcada como feita!")
            else:
                print("Tarefa não encontrada!")

        elif escolha == 4:
            try:
                id_tarefa = int(input("Digite o ID da tarefa: "))
            except ValueError:
                print("Digite apenas números")
                continue
            resultado = deletar_tarefa(CAMINHO_BANCO, id_tarefa=id_tarefa)
            if resultado:
                print("Tarefa deletada!")
            else:
                print("Tarefa não encontrada!")

        elif escolha == 0:
            print("Encerrando...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
