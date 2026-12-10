soma = 0
while True:
 def calcular_multa(kilos):
    valor = (kilos - 100) * 4
    return valor
 kilos = int(input("Digite o peso total dos peixes pescados no dia: "))
 soma += kilos
 soma = soma + kilos
 if kilos <= 100:
     print("Tudo certo! Nenhuma multa a pagar. ")
 else:
     sobra = kilos - 100
     print(f"Multa de R${calcular_multa(kilos):.2f}")
 if kilos == 0:
   break