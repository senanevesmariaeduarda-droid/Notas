nomes = []
medias = []

while True:
    print("\nMenu")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Remover aluno")
    print("4 - Relatório final")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

   
    if opcao == "1":
        nome = input("Nome do aluno: ")

        if nome in nomes:
            print("Aluno já cadastrado!")
        else:
            notas = []

            for i in range(3):
                while True:
                    try:
                        nota = float(input(f"Digite a {i+1}ª nota: "))
                        if 0 <= nota <= 10:
                            notas.append(nota)
                            break
                        else:
                            print("Nota deve estar entre 0 e 10.")
                    except:
                        print("Digite um número válido.")

            media = (notas[0] + notas[1] + notas[2]) / 3
            nomes.append(nome)
            medias.append(media)

            print(f"Aluno {nome} cadastrado com média {media:.2f}")

    
    elif opcao == "2":
        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\nLista")
            for i in range(len(nomes)):
                situacao = "Aprovado" if medias[i] >= 6 else "Reprovado"
                print(f"{nomes[i]} - Média: {medias[i]:.2f} - {situacao}")

  
    elif opcao == "3":
        nome = input("Nome do aluno para remover: ")

        if nome in nomes:
            i = nomes.index(nome)
            nomes.pop(i)
            medias.pop(i)
            print("Aluno removido com sucesso!")
        else:
            print("Aluno não encontrado.")

    
    elif opcao == "4":
        print("\nRelatório Final")

        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            total = len(nomes)
            aprovados = 0
            reprovados = 0

            for m in medias:
                if m >= 6:
                    aprovados += 1
                else:
                    reprovados += 1

            media_geral = sum(medias) / total

            maior_media = max(medias)
            menor_media = min(medias)

            aluno_maior = nomes[medias.index(maior_media)]
            aluno_menor = nomes[medias.index(menor_media)]

            print(f"Total de alunos: {total}")
            print(f"Aprovados: {aprovados}")
            print(f"Reprovados: {reprovados}")
            print(f"Média geral da turma: {media_geral:.2f}")
            print(f"Maior média: {aluno_maior} ({maior_media:.2f})")
            print(f"Menor média: {aluno_menor} ({menor_media:.2f})")

    
    elif opcao == "5":
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida!")