def notas():
    with open("resultado.txt", "a", encoding='utf-8') as arq:
        while True:
            nome = str(input("Digite o nome do aluno (ou 'sair' para encerrar): "))
            if nome.lower() == 'sair':
                break
            nota = float(input("Digite a nota do aluno: "))
            
            if nota >= 7.0:
                arq.write(f"{nome} aprovado com {nota}\n")
            elif nota >= 5.0:
                arq.write(f"{nome} em recuperação com {nota}\n")
            else:
                arq.write(f"{nome} reprovado com {nota}\n")
                
    print("Arquivo criado com sucesso!")
    
notas()

#--------------------------------------------------------#

alunos = [("Carlos", 9.0), ("Maria", 6.5), ("João", 4.0)]   

def turma():
    with open("turma.txt", "w", encoding='utf-8') as arq:
        for nome, nota in alunos:
            arq.write(f"{nome} - {nota}\n")
            linha = f'{nome} - {nota}\n'
            arq.write(linha)
    print("Arquivo criado com sucesso!")
    
turma()

#--------------------------------------------------------#

def ler_arquivo():
    with open("resultado.txt", "r", encoding='utf-8') as arq:
        for linha in arq:
            print(linha.strip())
            if "reprovado" in linha:
                with open("reprovados.txt", "a", encoding='utf-8') as arq_reprovados:
                    arq_reprovados.write(linha)
            elif "recuperação" in linha:
                with open("recuperacao.txt", "a", encoding='utf-8') as arq_recuperacao:
                    arq_recuperacao.write(linha)
            else:
                with open("aprovados.txt", "a", encoding='utf-8') as arq_aprovados:
                    arq_aprovados.write(linha)
        print("Arquivo lido com sucesso!")
        
ler_arquivo()

#--------------------------------------------------------#