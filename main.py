Arquivo = 'cardeno.txt'

while True:
    print("1 - Adicionar nota")
    print("2 - Ler notas")
    print("3 - Contar notas")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == '1':
        nome = input("Digite o nome: ")
        nota = input("Digite a nota: ")
        with open(Arquivo, "a", encoding='utf-8') as arq:
            arq.write(f"{nome} - {nota}\n")
        print("Nota adicionada com sucesso!")
    
    elif opcao == '2':
        with open(Arquivo, "r", encoding='utf-8') as arq:
            for linha in arq:
                print(linha.strip())
    
    elif opcao == '3':
        with open(Arquivo, "r", encoding='utf-8') as arq:
            notas = [linha.strip() for linha in arq]
            print(f"Total de notas: {len(notas)}")
    elif opcao == '0':
        print("Encerrando o programa.")
        break
    