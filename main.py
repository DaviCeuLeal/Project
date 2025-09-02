class Produto:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    def exibir(self):
        return f"Nome: {self.nome} Idade: {self.idade}"
p1 = Produto("Davi", "18")
p2 = Produto("Danilo", "18")

print(p1.exibir())
print(p2.exibir())
print(f"A idade de {p1.nome} é {p1.idade} anos.")
print(f"A idade de {p2.nome} é {p2.idade} anos.")