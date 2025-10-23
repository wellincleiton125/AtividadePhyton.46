# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas;

soma = 0
contador = 0
continuar = "sim"
while continuar == "sim":
    notas = float(input("Digite a sua nota: "))
    contador += 1
    soma += notas
    continuar = str(input("Almeja continuar?(sim/não): "))
print(f"Ao todo {contador} notas informadas e a média geral: {soma/contador:.2f}")   