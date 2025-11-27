import random

opcoes = ["Pedra", "papel", "tesoura"]

escolha_computador = random.choice(opcoes)

escolha_jogador = input("Escolha (pedra, papel ou tesoura): ").lower()
print(f"\nVocê escolheu: {escolha_jogador}")
print(f"O computadoor escolheu: {escolha_computador}\n")

if escolha_jogador == escolha_computador:
    print("Resultado: Empate! 🤝")
    
    
elif (escolha_jogador == "pedra" and escolha_computador == "tesoura") or \
      (escolha_jogador == "papel" and escolha_computador == "pedra") or \
      (escolha_jogador == "tesoura" and escolha_computador == "papel"):
    print("Você venceu! 🎉")

else:
    print("O computador venceu!🤖")
