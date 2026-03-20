import random
from abc import ABC, abstractmethod
import json

class Jogo(ABC):
    @abstractmethod
    def iniciar(self):
        pass

    @abstractmethod
    def jogar(self):
        pass

class JogoAdivinhacao(Jogo):
    def __init__(self):
        self.nome = ""
        self.numero_secreto = 0
        self.tentativas = 0
        self.limite = 0
        self.pontuacao = 0

    def escolher_dificuldade(self):
        print("\nEscolha a dificuldade:")
        print("1 - Fácil")
        print("2 - Médio")
        print("3 - Difícil")

        op = input("Opção: ")
        if op == "1":
            self.limite = 10
            self.numero_secreto = random.randint(1, 50)
        elif op == "2":
            self.limite = 7
            self.numero_secreto = random.randint(1, 100)
        else:
            self.limite = 5
            self.numero_secreto = random.randint(1, 200)

    def iniciar(self):
        print("=== JOGO DA ADIVINHAÇÃO ===")
        self.nome = input("Digite seu nome: ")
        self.escolher_dificuldade()

    def calcular_pontos(self):
        self.pontuacao = (self.limite - self.tentativas) * 10

    def feedback(self, palpite):
        diferenca = abs(palpite - self.numero_secreto)
        if diferenca <= 5:
            print("Muito quente!")
        elif diferenca <= 15:
            print("Tá perto!")
        else:
            print("Muito longe!")

    def jogar(self):
        while self.tentativas < self.limite:
            try:
                palpite = int(input("Digite seu palpite: "))
            except:
                print("Digite apenas números!")
                continue

            self.tentativas += 1
            if palpite == self.numero_secreto:
                print("Você acertou!")
                self.calcular_pontos()
                print("Pontuação:", self.pontuacao)
                self.salvar_ranking()
                return
            elif palpite < self.numero_secreto:
                print("O número é MAIOR")
            else:
                print("O número é MENOR")
            self.feedback(palpite)
        print("Fim de jogo!")
        print("Número secreto:", self.numero_secreto)

    def salvar_ranking(self):
        try:
            with open("ranking.json", "r") as f:
                ranking = json.load(f)
        except:
            ranking = []
        ranking.append({
            "nome": self.nome,
            "pontos": self.pontuacao
        })

        ranking = sorted(ranking, key=lambda x: x["pontos"], reverse=True)
        with open("ranking.json", "w") as f:
            json.dump(ranking, f, indent=4)

    def mostrar_ranking(self):
        try:
            with open("ranking.json", "r") as f:
                ranking = json.load(f)
        except:
            print("Sem ranking ainda.")
            return

        print("\nRANKING:")
        for i, jogador in enumerate(ranking[:5], 1):
            print(f"{i}. {jogador['nome']} - {jogador['pontos']} pts")

def executar():
    while True:
        jogo = JogoAdivinhacao()
        jogo.iniciar()
        jogo.jogar()
        jogo.mostrar_ranking()
        op = input("\nJogar novamente? (s/n): ")
        if op.lower() != "s":
            break

executar()
