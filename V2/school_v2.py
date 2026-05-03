import json

ARQUIVO = "alunos.json"


def carregar_dados():
    try:
        with open(ARQUIVO, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def salvar_dados(alunos):
    with open(ARQUIVO, "w") as file:
        json.dump(alunos, file)
        
def sistema ():
    alunos = carregar_dados()

    while True:
        print("Seja bem vindo ao menu do sistema de alunos")
        print("Selecione alguma dessas opções abaixo: ")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Remover aluno")
        print("4 - Sair do sistema")


        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            nome = input("Digite o nome do aluno: ")
            alunos.append(nome)
            print("Aluno cadastrado com sucesso!")
        elif opcao == "2":
            if len(alunos) == 0:
                print("Nenhum aluno cadastrado.")
            else:
                print(f"Lista de alunos: {alunos}")
        elif opcao == "3":
            nome = input("Digite o nome do aluno a ser removido: ")
            if nome in alunos:
                alunos.remove(nome)
                print("Aluno removido com sucesso!")
            else:
                print("Aluno não encontrado.")
        elif opcao == "4":
            print("Saindo do sistema. Até mais!")
            break

sistema()