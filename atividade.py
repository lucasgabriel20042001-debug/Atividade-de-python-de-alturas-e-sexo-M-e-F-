maior = 0
menor = 10
soma_masculino = 0
quantidade_masculino = 0
quantidade_feminino = 0

for i in range(15):
    altura = float(input("Digite a altura: ").replace(",", "."))
    genero = input("Digite o gênero (Masculino/Feminino): ")

    if altura > maior:
        maior = altura

    if altura < menor:
        menor = altura

    if genero == "Masculino":
        soma_masculino = soma_masculino + altura
        quantidade_masculino = quantidade_masculino + 1

    if genero == "Feminino":
        quantidade_feminino = quantidade_feminino + 1

if quantidade_masculino > 0:
    media_masculino = soma_masculino / quantidade_masculino
else:
    media_masculino = 0

print()
print("Maior altura:", maior)
print("Menor altura:", menor)
print("Média de altura dos homens:", media_masculino)
print("Número de mulheres:", quantidade_feminino)