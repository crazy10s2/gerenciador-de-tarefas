
import json
import os

ARQUIVO = "tarefas.json"


def carregar_tarefas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    return []


def salvar_tarefas():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=4)


tarefas = carregar_tarefas()

while True:
    print("\n===== GERENCIADOR DE TAREFAS =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Excluir tarefa")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome da tarefa: ").strip()

        if nome == "":
            print("O nome da tarefa não pode ficar vazio.")
        else:
            tarefa = {
                "nome": nome,
                "concluida": False
            }

            tarefas.append(tarefa)
            salvar_tarefas()

            print("Tarefa adicionada com sucesso!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")

            for indice, tarefa in enumerate(tarefas):
                status = "Concluída" if tarefa["concluida"] else "Pendente"
                print(f"{indice + 1} - {tarefa['nome']} [{status}]")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")

            for indice, tarefa in enumerate(tarefas):
                print(f"{indice + 1} - {tarefa['nome']}")

            try:
                numero = int(input("Qual tarefa deseja concluir? "))

                if 1 <= numero <= len(tarefas):
                    tarefas[numero - 1]["concluida"] = True
                    salvar_tarefas()
                    print("Tarefa concluída com sucesso!")
                else:
                    print("Número de tarefa inválido!")

            except ValueError:
                print("Digite apenas números.")

    elif opcao == "4":
        if len(tarefas) == 0:
            print("Nenhuma tarefa cadastrada.")
        else:
            print("\nSuas tarefas:")

            for indice, tarefa in enumerate(tarefas):
                print(f"{indice + 1} - {tarefa['nome']}")

            try:
                numero = int(input("Qual tarefa deseja excluir? "))

                if 1 <= numero <= len(tarefas):
                    tarefas.pop(numero - 1)
                    salvar_tarefas()
                    print("Tarefa excluída com sucesso!")
                else:
                    print("Número de tarefa inválido!")

            except ValueError:
                print("Digite apenas números.")

    elif opcao == "5":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida!")