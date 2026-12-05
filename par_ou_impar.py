"""Verifica se um número inteiro é par ou ímpar."""

while True:
    entrada = input("Digite um número inteiro: ")
    try:
        numero = int(entrada)
        break
    except ValueError:
        print("Digite um número inteiro, como 0, 7 ou -4.")

if numero % 2 == 0:
    print(f"{numero} é par.")
else:
    print(f"{numero} é ímpar.")
