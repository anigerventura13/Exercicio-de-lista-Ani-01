#1
'''
notas=[7.5, 8.0, 6.0, 9.5,6.5, 8.5]
notas.sort(reverse=True)
print(notas)
print("Maior nota:", max(notas))
print("Menor nota:", min(notas))
'''

#2
'''
colegas = ["Ana", "Bruna", "Carlos", "Gabriel", "Tiago"]

print("Lista de alunos:")
for i, nome in enumerate(colegas):
  print(f"Aluno {i+1}: {nome}")
    i=1
    nome='Ana'
'''

#3
'''
numeros = [3, 17, 8, 42, 5, 100, 23, 66, 11, 99]

print("Lista original:", numeros)
print()
print("a) Números pares:")
for num in numeros:
    if num % 2 == 0:
        print(num, end=" ")
print("\n")

maiores_que_20 = []
for num in numeros:
    if num > 20:
        maiores_que_20.append(num)

print("b) Números maiores que 20:")
print(maiores_que_20)
print()

soma_total = sum(numeros)
print("c) Soma de todos os números:", soma_total)
'''

#4

'''
numeros = list(range(1, 11))
print("Lista original:", numeros)
print()
print("a) Primeiros 4 elementos:")
print(numeros[:4])

print()
print("b) Últimos 3 elementos:")
print(numeros[-3:])
print()

print("c) Elementos nas posições pares (índices 0, 2, 4, ...):")
print(numeros[::2])
'''
#5
'''
turma = [['Ana', 8.5], ['Bernardo', 7.0], ['Carlos', 9.2], ['Heitor', 6.8]]

print("Notas dos alunos:")
for aluno in turma:
    print(f"{aluno[0]} tirou {aluno[1]}")
'''
#6
'''
def limpar_reprovados(lista_notas):
    return [nota for nota in lista_notas if nota >= 6.0]
notas_originais = [5.0, 7.0, 4.5, 9.0, 6.0, 3.0, 8.5]
print("Notas >= 6.0:", limpar_reprovados(notas_originais))
'''