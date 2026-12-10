def calcular_soma(num1, num2):
    resultado = num1 + num2
    return resultado

#criação de lista para salvar as somas
resultados = []

#repetição FOR para fazer as chamadas da função
for i in range (1, 4): 
 
 #chamada da função passando seus parametros(valores)
 resultado = calcular_soma(int(input("Digite o primeiro valor: ")), int(input("Digite o segundo valor: ")))

#cada resultado é salvo na lista
 resultados.append(resultado)

#repetição For para printar cada resultado utilizando a LISTA
for i in range(3):
 print(f"A soma dos {i+1} par é : {resultados[i]}")
