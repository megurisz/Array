novoArr = []
escolha = int(input("Digite um número: "))

for i in range(1, 1001):
    novoArr.append(i)

encontrado = False

for j in range(len(novoArr)):
    if novoArr[j] == escolha:
        encontrado = True
        break  

if encontrado:
    print(f"Achei seu número {escolha} na posição {j + 1}")  
else:
    print(f"O número {escolha} não está na lista.")
