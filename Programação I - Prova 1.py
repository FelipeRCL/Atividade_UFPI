#Atividade 01
a= float(input("Digite o valor para a variavel A: "))
b= float(input("Digite o valor para a variavel B: "))
print (f"Digite dois valores: A= {a}, B={b} ")
a,b = b,a
print (f"Valores trocados: A{a}, B={b}")


#Atividade 02
F=float(input("Digite a temperatura em Fahrenheit:"))
C = (5/9) * (F - 32)
K = C + 273.15
print ("Temperatura em Celsius:", C)
print ("Temperatura em Kelvin", K)

#atividade 03
qtd= int(input("Digite a quantidade de carros vendidos: "))
total_vendas = float (input ("Digite o valor total das vendas: "))
salario_fixo = float (input ("Digite o salário fixo: "))
comissao_carro = float (input (" Digite o valor ganho por carro vendido: "))

comissao_total = qtd *comissao_carro
bonus_vendas = 0.05 * total_vendas
salario_final = salario_fixo + comissao_total + bonus_vendas
print(f"Salário final do vendedor: R$ {salario_final:.2f}")