
#11
'''
contato = {
    'nome': 'Aniger',
    'telefone': '(11) 98765-4321',
    'email': 'aniger.ventura@email.com',
    'cidade': 'São Paulo'
}


print("a) Todos os dados do contato:")
for chave, valor in contato.items():
    print(f"{chave}: {valor}")

contato['instagram'] = '@aniger_ventura_oficial'
print("\nb) Após adicionar Instagram:")
print(contato)

telefone_removido = contato.pop('telefone')  
print("\nc) Após remover telefone:")
print(contato)

if 'email' in contato:
    print(f"\nd) A chave 'email' existe no dicionário com o valor: {contato['email']}")
else:
    print("\nd) A chave 'email' NÃO existe no dicionário")
    '''
#12
'''
from collections import Counter

frase = 'o rato roeu a roupa do rei de roma'
contagem_palavras = Counter(frase.split())
print(dict(contagem_palavras))
'''
#13
'''
turma = {
    'Ana': [8.5, 7.0, 9.0, 8.0],    
    'Carlos': [5.5, 6.0],                 
    'Maria': [9.0, 8.5, 9.5],            
    'João': [4.0, 5.5, 3.5, 6.0, 5.0],    
    'Tiago': [7.5, 8.0]                
}

print("Boletim da Turma:")
print("-" * 40)

for aluno, notas in turma.items():
    
    if notas: 
        media = sum(notas) / len(notas)
        situacao = "Aprovado" if media >= 6.0 else "Reprovado"
        print(f"{aluno:10} – Média: {media:5.1} – {situacao}")
        print(f"           Notas: {notas}")
    else:
        print(f"{aluno:10} – Sem notas cadastradas")
'''
#14
'''
info1 = {'nome': 'Notebook', 'preco': 3500.00}
info2 = {'marca': 'TechBrand', 'estoque': 15}

produto = {}

for chave, valor in info1.items():
    produto[chave] = valor

for chave, valor in info2.items():
    produto[chave] = valor

produto['preco'] = 3200.00
print(produto)
'''
#15
'''
def menu():
    """Exibe o menu de opções"""
    print("\n" + "="*40)
    print("         AGENDA TELEFÔNICA")
    print("="*40)
    print("1 - Adicionar contato")
    print("2 - Buscar contato")
    print("3 - Remover contato")
    print("4 - Listar todos contatos")
    print("5 - Sair")
    print("="*40)

def agenda_interativa():
    agenda = {}
    
    while True:
        menu()
        opcao = input("Escolha uma opção (1-5): ")
        
        if opcao == "1":
            nome = input("Nome do contato: ")
            telefone = input("Telefone: ")
            adicionar_contato(agenda, nome, telefone)
            
        elif opcao == "2":
            nome = input("Nome do contato a buscar: ")
            buscar_contato(agenda, nome)
            
        elif opcao == "3":
            nome = input("Nome do contato a remover: ")
            remover_contato(agenda, nome)
            
        elif opcao == "4":
            listar_contatos(agenda)
            
        elif opcao == "5":
            print("Encerrando a agenda. Até logo!")
            break
            
        else:
            print("Opção inválida! Tente novamente.")
'''
