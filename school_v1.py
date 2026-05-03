def cadastro_aluno():
    alunos = []

    for i in range(3):
        nome = input("Digite o nome do aluno(a):")
        while len(nome.strip()) < 3:
            print("O nome do aluno(a) deve ter pelo menos 3 caracteres. Por favor, digite um nome válido.")
            nome = input("Digite o nome do aluno(a):")
        alunos.append(nome)

    print("Alunos cadastrados com sucesso")

    return alunos

lista_alunos = cadastro_aluno()
print(lista_alunos)